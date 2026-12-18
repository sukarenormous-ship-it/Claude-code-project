from pkg import core


def twin_b(items):
    """สำเนาของ core.twin_a ที่เปลี่ยนแค่ชื่อตัวแปร"""
    acc = 0
    for it in items:
        if it > 0:
            acc += it * 2
        else:
            acc -= it
    return acc


HOOK = core.used
