#!/usr/bin/env python3
"""浑沦示例：wrap → split → reassemble → 篡改现形。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hunlun import Whole, TamperError  # noqa: E402


def main():
    print("== 浑沦 · 整体封装与无损拆装 示例 ==")
    w = Whole({"快照": "体系状态", "代": 7, "层": ["天", "地", "人"]})
    print(f"整体指纹: {w.whole_id[:16]}…")

    parts = w.split(4)
    print(f"四分切片: {[p[:6] for p in parts]}")

    back = Whole.reassemble(parts, w.whole_id)
    print(f"拼回还原: {back}")
    assert back == {"快照": "体系状态", "代": 7, "层": ["天", "地", "人"]}

    bad = parts.copy()
    bad[0] = b"x" + bad[0][1:]
    try:
        Whole.reassemble(bad, w.whole_id)
        print("篡改未察觉（不应发生）")
    except TamperError:
        print("篡改现形：指纹不符，拒绝还原")
    print("== 未分化而未相离：拆开是片，拼回是整 ==")


if __name__ == "__main__":
    main()
