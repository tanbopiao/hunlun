"""浑沦整体封装 —— 道统算子谱（hunlun）
道统出处：浑沦（未分化之元气，万物相混而未相离）
工程映射：整体优先的原态封装与无损拆装
生长纪律：本地生长自由，推送远端需治理决议发令。
"""
import hashlib
import json


class TamperError(ValueError):
    """重组结果与整体指纹不符——篡改现形。"""


class Whole:
    """浑沦：任意可 JSON 化的值封装为未分化整体。

    封装后对外只暴露整体指纹（whole_id）与确定性切片，
    内部结构不外泄；拆装全程无损，篡改必现形。
    """

    def __init__(self, value):
        # 规范化序列化：键排序＋紧凑分隔符，键序不同的同值对象同指纹
        self._canonical = json.dumps(value, ensure_ascii=False,
                                     sort_keys=True, separators=(",", ":"))
        self._whole_id = hashlib.sha256(
            self._canonical.encode("utf-8")).hexdigest()

    @property
    def whole_id(self) -> str:
        """整体指纹：整体唯一锚定，拆装与验篡均以此为准。"""
        return self._whole_id

    @property
    def canonical(self) -> str:
        """规范化形态（调试用；对外传输走 split 切片）。"""
        return self._canonical

    def unwrap(self):
        """整体直接还原。"""
        return json.loads(self._canonical)

    def split(self, n: int):
        """清浊两分推广：确定性切成 n 份未分化片段。

        片段仅位置有意义、不含独立语义；n 超长时尾部为空片；
        同一整体同一 n 永远切出同一结果。
        """
        if n < 1:
            raise ValueError("n 须 ≥ 1")
        data = self._canonical.encode("utf-8")
        size = -(-len(data) // n)  # 向上取整
        return [data[i * size:(i + 1) * size] for i in range(n)]

    @staticmethod
    def reassemble(parts, whole_id: str):
        """按序拼回片段并验指纹：一致则无损还原原值，不符则篡改现形。"""
        data = b"".join(
            p.encode("utf-8") if isinstance(p, str) else bytes(p)
            for p in parts)
        if hashlib.sha256(data).hexdigest() != whole_id:
            raise TamperError("浑沦错形：重组结果与整体指纹不符（篡改现形）")
        return json.loads(data.decode("utf-8"))

    def verify(self, parts) -> bool:
        """试装校验：片段能否无损还原为本整体（不抛错版）。"""
        try:
            self.reassemble(parts, self._whole_id)
            return True
        except Exception:
            return False

    def describe(self) -> dict:
        return {"name": "hunlun", "role": "整体优先的原态封装与无损拆装",
                "stage": "m1", "whole_id": self._whole_id[:12]}
