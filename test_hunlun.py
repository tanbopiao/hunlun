import unittest
from hunlun import Whole, TamperError


class T(unittest.TestCase):
    def test_wrap_unwrap_roundtrip(self):
        w = Whole({"节点": "甲", "计数": 3})
        self.assertEqual(w.unwrap(), {"节点": "甲", "计数": 3})

    def test_whole_id_deterministic(self):
        self.assertEqual(Whole({"a": 1}).whole_id, Whole({"a": 1}).whole_id)

    def test_key_order_insensitive(self):
        """规范化序列化：键序不同的同值对象同指纹。"""
        self.assertEqual(Whole({"a": 1, "b": 2}).whole_id,
                         Whole({"b": 2, "a": 1}).whole_id)

    def test_split_two_reassemble(self):
        """清浊两分：n=2 切片按序拼回无损还原。"""
        w = Whole({"谱": "浑沦", "维": [1, 2, 3]})
        a, b = w.split(2)
        self.assertEqual(Whole.reassemble([a, b], w.whole_id),
                         {"谱": "浑沦", "维": [1, 2, 3]})

    def test_split_n_parts_lengths(self):
        w = Whole("0123456789")
        parts = w.split(4)
        self.assertEqual(len(parts), 4)
        self.assertEqual([len(p) for p in parts], [3, 3, 3, 3])  # canonical含引号len=12, ceil(12/4)=3
        self.assertEqual(sum(len(p) for p in parts), 12)  # canonical含引号共12字节

    def test_split_deterministic(self):
        w = Whole({"k": "值"})
        self.assertEqual(w.split(3), w.split(3))

    def test_split_n_exceeds_length(self):
        """n 超长：尾部空片，重组仍一致。"""
        w = Whole("ab")
        parts = w.split(5)
        self.assertEqual([len(p) for p in parts], [1, 1, 1, 1, 0])  # canonical='"ab"' len=4
        self.assertEqual(Whole.reassemble(parts, w.whole_id), "ab")

    def test_reassemble_nested_unicode(self):
        value = {"深": {"层": ["列", {"混": "浑"}]}, "空": "", "数": 0}
        w = Whole(value)
        self.assertEqual(Whole.reassemble(w.split(7), w.whole_id), value)

    def test_tamper_detected(self):
        """任一片段被改，重组即篡改现形。"""
        w = Whole({"机密": "未分化"})
        parts = w.split(3)
        tampered = parts.copy()
        tampered[1] = b"X" + tampered[1][1:]
        with self.assertRaises(TamperError):
            Whole.reassemble(tampered, w.whole_id)

    def test_verify_true_and_false(self):
        w = Whole([1, 2, 3])
        good = w.split(2)
        self.assertTrue(w.verify(good))
        bad = [b"junk"]
        self.assertFalse(w.verify(bad))

    def test_empty_string_value(self):
        w = Whole("")
        self.assertEqual(Whole.reassemble(w.split(3), w.whole_id), "")

    def test_invalid_n(self):
        with self.assertRaises(ValueError):
            Whole({"a": 1}).split(0)


if __name__ == "__main__":
    unittest.main()
