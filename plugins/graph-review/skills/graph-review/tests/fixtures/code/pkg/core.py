"""ฝังไว้: import วนกับ helpers (C1) · โค้ดตาย 3 แบบ (C2) · ซับซ้อนเกิน (C3) · สำเนาของ helpers.twin_b (C4)"""
from pkg import helpers


def used():
    return helpers.twin_b([1, 2, 3])


def dead_alone():
    return 1


def dead_head():
    return dead_tail()


def dead_tail():
    return 2


def by_name():
    return 3


def dispatch(name):
    return globals()[name]()


class Widget:
    def __init__(self):
        self.size = 1

    def render(self):
        return self.size

    def forgotten(self):
        return 0


def shadow():
    dead_alone = 5  # ตัวแปรท้องถิ่นชื่อชนกับฟังก์ชันระดับโมดูล — ต้องไม่ทำให้ dead_alone "ถูกใช้"
    return dead_alone


def tested_only():
    return 4


def tangled(x):
    if x == 0:
        return 0
    if x == 1:
        return 1
    if x == 2:
        return 2
    if x == 3:
        return 3
    if x == 4:
        return 4
    if x == 5:
        return 5
    if x == 6:
        return 6
    if x == 7:
        return 7
    if x == 8:
        return 8
    if x == 9:
        return 9
    if x == 10:
        return 10
    if x == 11:
        return 11
    if x == 12:
        return 12
    if x == 13:
        return 13
    if x == 14:
        return 14
    if x == 15:
        return 15
    if x == 16:
        return 16
    if x == 17:
        return 17
    if x == 18:
        return 18
    if x == 19:
        return 19
    return -1


def twin_a(values):
    total = 0
    for v in values:
        if v > 0:
            total += v * 2
        else:
            total -= v
    return total


if __name__ == "__main__":
    w = Widget()
    print(used(), w.render(), dispatch("by_name"), tangled(1), twin_a([1]), shadow())
