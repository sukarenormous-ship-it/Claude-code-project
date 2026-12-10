"""ตัวเรียก SEC EDGAR: บังคับ User-Agent, จำกัดความถี่, ลองใหม่เมื่อโดนจำกัด, cache ลงดิสก์

กติกาของ SEC (https://www.sec.gov/os/accessing-edgar-data)
  - ต้องส่ง User-Agent ที่มีชื่อและอีเมลติดต่อ  ไม่ใส่หรือใส่ไม่ครบจะโดนบล็อก (403)
  - ไม่เกิน 10 request ต่อวินาที ต่อเครื่อง  ตัวนี้ตั้งไว้ที่ 8 เพื่อเผื่อ

ไฟล์ใต้ /Archives/ ไม่เปลี่ยนหลังยื่นแล้ว จึง cache ถาวร
ไฟล์ดัชนี (submissions JSON, รายชื่อ ticker, หน้ารวมชุดข้อมูล 13F) cache ตาม ttl
"""
from __future__ import annotations

import hashlib
import os
import re
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Callable
from urllib.parse import urlparse

UA_ENV = "SEC_USER_AGENT"
_EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")


class SecError(RuntimeError):
    pass


def check_user_agent(ua: str) -> str:
    ua = (ua or "").strip()
    if not _EMAIL.search(ua) or len(ua.split()) < 2:
        raise SecError("SEC ต้องการ User-Agent รูปแบบ \"ชื่อ อีเมล\" เช่น \"Somchai Research somchai@example.com\" "
                       f"(ส่งผ่าน --user-agent หรือตัวแปร {UA_ENV})")
    return ua


# fetcher(url, headers) -> (status, body)  แยกออกมาให้ทดสอบโดยไม่ต่อเน็ตได้
Fetcher = Callable[[str, dict], tuple[int, bytes]]


def _urllib_fetch(url: str, headers: dict) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read() or b""


class SecClient:
    def __init__(self, user_agent: str | None = None, cache_dir: str | os.PathLike | None = None,
                 max_per_sec: float = 8.0, fetcher: Fetcher | None = None, retries: int = 4):
        self.user_agent = check_user_agent(user_agent or os.environ.get(UA_ENV, ""))
        self.cache_dir = Path(cache_dir) if cache_dir else None
        self._gap = 1.0 / max_per_sec
        self._last = 0.0
        self._lock = threading.Lock()
        self._fetch = fetcher or _urllib_fetch
        self.retries = retries
        self.requests = 0  # นับเฉพาะที่ออกไปจริง (ไม่นับที่มาจาก cache)

    # ---- cache ------------------------------------------------------------
    def _cache_path(self, url: str) -> Path | None:
        if self.cache_dir is None:
            return None
        u = urlparse(url)
        rel = (u.netloc + u.path).strip("/")
        if u.query:
            rel += "_" + hashlib.sha1(u.query.encode()).hexdigest()[:12]
        return self.cache_dir / rel

    def _fresh(self, p: Path | None, ttl: float | None) -> bool:
        if p is None or not p.exists():
            return False
        return ttl is None or (time.time() - p.stat().st_mtime) < ttl

    # ---- network ----------------------------------------------------------
    def _throttle(self) -> None:
        with self._lock:
            wait = self._last + self._gap - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            self._last = time.monotonic()

    def get(self, url: str, ttl: float | None = 0, cache: bool = True) -> bytes:
        """ttl=None: cache ถาวร · ttl=0: ไม่ใช้ cache ที่มีอยู่ (แต่บันทึกทับ) · ttl>0: วินาที"""
        p = self._cache_path(url) if cache else None
        if ttl != 0 and self._fresh(p, ttl):
            return p.read_bytes()
        headers = {"User-Agent": self.user_agent, "Accept-Encoding": "identity"}
        delay = 1.0
        for attempt in range(self.retries + 1):
            self._throttle()
            self.requests += 1
            try:
                status, body = self._fetch(url, headers)
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                status, body = -1, str(e).encode()
            if status == 200:
                if p is not None:
                    p.parent.mkdir(parents=True, exist_ok=True)
                    tmp = p.with_name(p.name + ".part")
                    tmp.write_bytes(body)
                    tmp.replace(p)
                return body
            if status == 404:
                raise SecError(f"ไม่พบ: {url}")
            if status == 403 and b"Undeclared Automated Tool" in body:
                raise SecError("SEC ปฏิเสธ User-Agent นี้ — ใส่ชื่อและอีเมลจริงที่ติดต่อได้")
            if attempt < self.retries and status in (-1, 403, 429, 500, 502, 503, 504):
                time.sleep(delay)  # 403/429 จาก SEC มักหมายถึงเร็วเกิน ให้ถอยแล้วลองใหม่
                delay *= 2
                continue
            raise SecError(f"SEC ตอบ {status} สำหรับ {url}: {body[:200]!r}")
        raise SecError(f"เรียก {url} ไม่สำเร็จ")

    def get_json(self, url: str, ttl: float | None = 0):
        import json
        return json.loads(self.get(url, ttl))

    def download(self, url: str, dest: Path, progress: Callable[[int, int], None] | None = None) -> Path:
        """ดาวน์โหลดไฟล์ใหญ่ทีละส่วนลงดิสก์ (ข้ามถ้ามีไฟล์ครบอยู่แล้ว)"""
        dest = Path(dest)
        if dest.exists() and dest.stat().st_size > 0:
            return dest
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_name(dest.name + ".part")
        self._throttle()
        self.requests += 1
        req = urllib.request.Request(url, headers={"User-Agent": self.user_agent})
        try:
            with urllib.request.urlopen(req, timeout=300) as r, open(tmp, "wb") as f:
                total = int(r.headers.get("Content-Length") or 0)
                done = 0
                while chunk := r.read(1 << 20):
                    f.write(chunk)
                    done += len(chunk)
                    if progress:
                        progress(done, total)
        except urllib.error.HTTPError as e:
            tmp.unlink(missing_ok=True)
            raise SecError(f"SEC ตอบ {e.code} สำหรับ {url}") from e
        tmp.replace(dest)
        return dest
