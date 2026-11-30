#!/usr/bin/env python3
"""浑沦 CLI —— 自检 + 演示。

self : 六断言自检（往返一致、同值同指纹、清浊两分、键序无关、篡改现形、超长切片确定性）
demo : 演示 wrap → split → reassemble → 篡改现形 完整流程
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hunlun import Whole, TamperError  # noqa: E402


def run_self():
    """六断言自检；断言目标先跑实际终态再落断言。"""
    checks = []

    # ① wrap → unwrap 往返一致
    w1 = Whole({"节点": "甲", "计数": 3})
    c1 = w1.unwrap()
    checks.append(("往返一致", c1 == {"节点": "甲", "计数": 3}, f"unwrap={c1}"))

    # ② 同值同指纹
    id_a = Whole({"谱": "浑沦"}).whole_id
    id_b = Whole({"谱": "浑沦"}).whole_id
    checks.append(("同值同指纹", id_a == id_b, f"{id_a[:12]}… vs {id_b[:12]}…"))

    # ③ 清浊两分（n=2）再装回无损
    w3 = Whole({"维": [1, 2, 3], "谱": "浑沦"})
    a, b = w3.split(2)
    back = Whole.reassemble([a, b], w3.whole_id)
    checks.append(("清浊两分无损", back == {"维": [1, 2, 3], "谱": "浑沦"}, f"重组={back}"))

    # ④ 键序无关：键序不同的同值对象同指纹
    id_c = Whole({"a": 1, "b": 2}).whole_id
    id_d = Whole({"b": 2, "a": 1}).whole_id
    checks.append(("键序无关", id_c == id_d, f"{id_c[:12]}… vs {id_d[:12]}…"))

    # ⑤ 篡改现形：改任一片段，重组即报错
    w5 = Whole({"机密": "未分化"})
    parts = w5.split(3)
    tampered = parts.copy()
    tampered[1] = b"X" + tampered[1][1:]
    try:
        Whole.reassemble(tampered, w5.whole_id)
        ok5, detail = False, "未报错（期望 TamperError）"
    except TamperError as e:
        ok5, detail = True, str(e)
    checks.append(("篡改现形", ok5, detail))

    # ⑥ n 超长切片：尾部空片确定性，重组仍一致
    w6 = Whole("ab")
    p6 = w6.split(5)
    lens = [len(p) for p in p6]
    back6 = Whole.reassemble(p6, w6.whole_id)
    checks.append(("超长切片确定", lens == [1, 1, 1, 1, 0] and back6 == "ab",
                   f"片长={lens}，重组={back6!r}"))

    failed = [c for c in checks if not c[1]]
    for name, ok, detail in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    print(f"self: {len(checks) - len(failed)}/{len(checks)} passed")
    return 0 if not failed else 1


def run_demo():
    """演示 wrap → split → reassemble → 篡改现形。"""
    print("== 浑沦 · 整体封装与无损拆装 演示 ==")
    w = Whole({"状态": "未判之整", "层": ["清气", "浊气"], "数": 1080})
    print(f"describe: {w.describe()}")
    print(f"整体指纹: {w.whole_id}")

    parts = w.split(3)
    print(f"三分切片（未分化，仅位置有意义）: {[p[:8] for p in parts]}")

    back = Whole.reassemble(parts, w.whole_id)
    print(f"按序拼回 → {back}")

    tampered = parts.copy()
    tampered[2] = b"Z" + tampered[2][1:]
    print("改一片段再拼 →", end=" ")
    try:
        Whole.reassemble(tampered, w.whole_id)
        print("未察觉（不应发生）")
    except TamperError as e:
        print(f"现形：{e}")
    print("== 演示结束：拆装无损，篡改现形 ==")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "self"
    if cmd == "self":
        sys.exit(run_self())
    elif cmd == "demo":
        run_demo()
    else:
        print(__doc__)
        sys.exit(2)
