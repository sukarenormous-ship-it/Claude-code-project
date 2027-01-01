"""FlowDiagram: boxes joined by arrows, lit one at a time as a packet reaches them."""
from __future__ import annotations

from ..drawing import diagram_kit, draw, text
from ..drawing.theme import ramp
from ..episode.shape import TEXT, TIME
from .base import Scene, SceneError, Sprite

SETTLE = 8              # frames a box needs to come to rest in the lively look
PACKET_TRAVEL = 0.6   # seconds a packet takes to cross an edge; it arrives as the node lights


class FlowDiagram(Scene):
    """Nodes light up one at a time as a packet reaches them; the others stay dim."""
    PROPS = {"layout": TEXT, "nodes": [{"id!": TEXT, "label": TEXT, "sub": TEXT}], "edges": [[TEXT]],
             "steps": [{"at": TIME, "activate": TEXT, "packet": [TEXT], "badge": {"text!": TEXT, "tone": TEXT, "until": TIME}}]}
    REQUIRED = ("nodes", "edges", "steps")

    @classmethod
    def problems(cls, props, ep_dir):
        ids = [n.get("id") for n in props.get("nodes") or []]
        named = ", ".join(map(str, ids))
        if len(set(ids)) != len(ids):
            yield "props.nodes", "node ids must be unique"
        if props.get("layout", "row") not in ("row", "column", "grid"):
            yield "props.layout", "choose one of: row, column, grid"
        for i, edge in enumerate(props.get("edges") or []):
            unknown = [n for n in edge if n not in ids]
            if len(edge) != 2 or unknown:
                yield f"props.edges[{i}]", f"edge {edge} names unknown node(s) {unknown}; nodes are: {named}"
        for i, step in enumerate(props.get("steps") or []):
            if step.get("activate") not in ids:
                yield f"props.steps[{i}].activate", f"{step.get('activate')!r} is not a node; nodes are: {named}"
            pk = step.get("packet")
            if pk is not None and (len(pk) != 2 or any(n not in ids for n in pk)):
                yield f"props.steps[{i}].packet", f"{pk} must be two node ids from: {named}"

    def layout(self):
        ctx, p = self.ctx, self.p
        x0, y0, x1, y1 = self.area
        portrait = ctx.H > ctx.W
        self.kind = p.get("layout") or ("column" if portrait else "row")
        if self.kind == "column":
            inset = int((x1 - x0) * (0.10 if portrait else 0.30))
            area = (x0 + inset, y0 + ctx.px(40), x1 - inset, y1 - ctx.px(20))
        elif self.kind == "row":
            mid, h = (y0 + y1) // 2, int((y1 - y0) * (0.22 if portrait else 0.42))
            area = (x0, mid - h // 2, x1, mid + h // 2)
        else:
            area = (x0, y0 + ctx.px(60), x1, y1 - ctx.px(40))
        self.nodes = {n["id"]: n for n in p.get("nodes", [])}
        self.rects = diagram_kit.layout_nodes(p.get("nodes", []), self.kind, area)
        self.edges = [diagram_kit.edge_points(self.rects[a], self.rects[b]) for a, b in p.get("edges", [])]
        self.edge_ix = {(a, b): i for i, (a, b) in enumerate(p.get("edges", []))}
        self.steps = sorted(({**s, "_t": self.at(s.get("at"), 0.0)} for s in p.get("steps", [])),
                            key=lambda s: s["_t"])
        self.caps = (None, None)
        fits = [self._guard(n, lambda n=n: diagram_kit.fit_node(
            self.rects[n], self.nodes[n].get("label", n), self.nodes[n].get("sub"), ctx)) for n in self.nodes]
        subs = [f[2] for f in fits if f[2]]     # every node uses the smallest size any node needs
        self.caps = (min(f[0] for f in fits), min(subs) if subs else None)

    def _guard(self, nid: str, fn):
        try:
            return fn()
        except text.TextOverflow as e:
            raise SceneError(f"[{self.id}] props.nodes ({nid}): {e}")

    def _node_sprite(self, nid: str, active: bool) -> Sprite:
        node = self.nodes[nid]
        def paint(lay):
            return self._guard(nid, lambda: diagram_kit.draw_node(
                lay, self.rects[nid], node.get("label", nid), node.get("sub"), self.ctx, 1.0, active,
                box_id=f"node.{nid}", max_label_px=self.caps[0], max_sub_px=self.caps[1]))
        return self.sprite(("node", nid, active), paint)

    def _level(self, nid: str, t: float) -> float:
        """1 while this node is the active step, with the standard ramp in and out."""
        best = 0.0
        for i, s in enumerate(self.steps):
            if s.get("activate") == nid:
                nxt = next((n["_t"] for n in self.steps[i + 1:] if n.get("activate") != nid), None)
                end = None if nxt is None else nxt + 4 / self.ctx.fps
                best = max(best, ramp(t, s["_t"], end, self.ctx.fps))
        return best

    def _lively_node(self, lay, nid: str, t: float, level: float) -> list:
        """The box pops when the voice gets to it, and once told it stays as easy to read as the rest of the page."""
        starts = [s["_t"] for i, s in enumerate(self.steps) if s.get("activate") == nid and s["_t"] <= t
                  and (i == 0 or self.steps[i - 1].get("activate") != nid)]
        settled = bool(starts) and t >= starts[0] + SETTLE / self.ctx.fps
        off = self._node_sprite(nid, False)
        self.place(lay, off, 1.0 if settled else diagram_kit.INACTIVE_ALPHA)
        if level > 0 and t < starts[-1] + SETTLE / self.ctx.fps:
            self.arrive(lay, self._node_sprite(nid, True), t, starts[-1])
        else:
            self.place(lay, self._node_sprite(nid, True), level)
        return list(off.boxes)

    def draw_static(self, img):
        lay = draw.layer(self.ctx)
        for p0, p1 in self.edges:
            draw.arrow(lay, p0, p1, self.col("text2"), self.ctx)
        img.paste(draw.composite(img, draw.fade(lay, 0.45)))
        return []

    def render(self, t, hero=True):
        ctx = self.ctx
        lay, boxes = draw.layer(ctx), []
        for s in self.steps:                        # the path already travelled turns accent
            if s.get("packet") and t >= s["_t"] and tuple(s["packet"]) in self.edge_ix:
                draw.arrow(lay, *self.edges[self.edge_ix[tuple(s["packet"])]], self.col("accent"), ctx)
        for nid in self.nodes:
            a = self._level(nid, t) if hero else 0.0
            off = self._node_sprite(nid, False)
            if self.lively:
                boxes += self._lively_node(lay, nid, t, a)
                continue
            if a < 1.0:
                self.place(lay, off, diagram_kit.INACTIVE_ALPHA + (1 - diagram_kit.INACTIVE_ALPHA) * a)
            if a > 0.0:
                self.place(lay, self._node_sprite(nid, True), a)
            boxes += list(off.boxes)
        if hero:
            for s in self.steps:
                pk = s.get("packet")
                if not pk or tuple(pk) not in self.edge_ix:
                    continue
                t0 = max(0.0, s["_t"] - PACKET_TRAVEL)
                if t0 <= t < s["_t"]:
                    u = (t - t0) / (s["_t"] - t0)
                    u = u * u * (3 - 2 * u)
                    p0, p1 = self.edges[self.edge_ix[tuple(pk)]]
                    diagram_kit.draw_packet(lay, diagram_kit.packet_pos(p0, p1, u), ctx)
        for i, s in enumerate(self.steps):
            b = s.get("badge")
            if not b or s.get("activate") not in self.rects:
                continue
            r = self.rects[s["activate"]]
            until = self.at(b["until"]) if b.get("until") is not None else None
            sp = self.sprite(("badge", i), lambda l, b=b, r=r, i=i: [draw.badge(
                l, (r[2] - ctx.px(16), r[1] - ctx.px(34)), b["text"], ctx, b.get("tone", "accent"),
                anchor="r", box_id=f"badge{i}")])
            boxes += self.arrive(lay, sp, t, s["_t"], until=until, rise=False)
        return lay, boxes

    def roi(self):
        rs = list(self.rects.values())
        return self._pad((min(r[0] for r in rs), min(r[1] for r in rs),
                          max(r[2] for r in rs), max(r[3] for r in rs)), self.ctx.px(60))
