# 浑沦 · 整体封装与无损拆装（hunlun）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
[Taixuan Sequence] Hunlun - Undifferentiated Primordial Qi, pre-cosmic wholeness | Ω0 sub infinity sub Omega

道统算子谱单算子仓：`hunlun` 及其全量用例。总谱（17 枚算子 + 总控进化 + MCP 门面）见 [daotong-ops 总仓](https://github.com/tanbopiao/daotong-ops)。

## 定名语义与工程映射

| 道统语义 | 工程语义 |
| --- | --- |
| 浑沦（未分化之元气，万物相混而未相离） | 整体优先的原态封装与无损拆装 |
| 视之不见其形 | 封装后只暴露整体指纹，内部结构不外泄 |
| 清浊两分 | split 确定性切片，片段仅位置有意义 |
| 复归于浑沦 | reassemble 按序拼回，无损还原原值 |
| 错形现形 | 指纹不符即篡改现形，拒绝还原 |

- 道统出处：浑沦
- 工程映射：整体优先的原态封装与无损拆装

## 快速开始

```bash
# 全量测试（12 测）
python3 -m unittest discover -s . -p "test_*.py"

# CLI 自检（六断言）
python3 hunlun_cli.py self

# 流程演示
python3 hunlun_cli.py demo
python3 examples/demo.py
```

## 六件套

| 件 | 文件 | 说明 |
| --- | --- | --- |
| 核心 | `hunlun.py` | Whole：封装未分化整体、split 确定性切片、reassemble 验指纹无损还原 |
| 测试 | `test_hunlun.py` | 12 测：往返一致、指纹确定性、键序无关、切片确定性、篡改现形、超长切片 |
| CLI | `hunlun_cli.py` | self 六断言自检 + demo 流程演示 |
| 示例 | `examples/demo.py` | wrap → split → reassemble → 篡改现形 路径自举演示 |
| 回归锚 | `tests/regression.md` | R1 拆装无损 / R2 指纹确定性 / R3 篡改现形 |
| 文档 | `README.md` | 定名语义、工程映射、快速开始 |

## 保存价值与利用方案

体系内任意结构化状态（班次快照、台账分片、跨节点传输载荷）都可封装为未分化整体：对外只见指纹与不透明切片，内部结构不外泄；切片按位置确定性切分，可分片存储、分批传输，按序拼回即无损还原；指纹校验让任何一片被篡改都当场现形。利用方案：跨节点同步与分片归档统一走浑沦式封装，指纹即完整性凭证，事后可审计。

生长纪律：本地生长自由，推送远端需治理决议发令。

MIT Licensed

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is hunlun?**
浑沦 · 整体封装与无损拆装（hunlun） (hunlun) — bash. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 -m unittest discover -s . -p "test_*.py"
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
