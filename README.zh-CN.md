# Sinbo 激光切割 Skill（中文说明）

> Agent Skill · 激光切割（光纤 / CO2）可制造性设计审查
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：在切割之前，把激光切割件
的可制造性问题先查出来——材料/板厚、割缝、最小孔/槽、切速、辅助气、边缘质量、毛刺、
热影响区、排样与何时激光切割比冲压 / 水刀 / 等离子更划算。

技能里包含：**10 项快速筛查**、**12 条 DFM 规则**（LC-01 … LC-12）、**材料 / 切速 / 气体表**，
以及一个**零依赖 Python 计算器**：孔径、槽宽、切速与气体检查。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 材料 | SPCC/CRS、镀锌、304/316 不锈钢、铝 5052/6061、黄铜、铜、钛；光纤 0.5–12 mm |
| 割缝 | 0.2–0.5 mm；紧配合要算进去 |
| 孔 | 最小孔 ≥ 1 mm / 1×T |
| 槽 | 最小槽宽 ≥ 1.5×T（最小 1 mm） |
| 切速 | 按材料/板厚的切速表（m/min） |
| 气体 | 碳钢 O2、不锈钢/铝 N2 |
| 边缘 | 毛刺、锥度、热影响区、去毛刺 |
| 排样 | ≥ 70%、工艺桥 |
| 数量 | 1–10 万件（无模具） |

## 目录结构

```
sinbo-laser-cutting-skill/
├── SKILL.md
├── references/
│   ├── dfm-rules.md                  # LC-01 … LC-12 规则库
│   ├── materials.md                  # 材料、切速 / 气体表
│   └── rfq-checklist.md              # 激光切割询价清单
├── scripts/
│   └── sinbo_lasercutting_dfm.py
├── tests/
│   └── test_sinbo_lasercutting_dfm.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_lasercutting_dfm.py hole   --thickness 2 --dia 1.0
# Ø1 in T2 → TOO SMALL（最小 2 mm）

python3 scripts/sinbo_lasercutting_dfm.py slot   --thickness 2 --width 1.0
# 槽 1 mm in T2 → TOO NARROW（最小 3 mm）

python3 scripts/sinbo_lasercutting_dfm.py gas     --material ss
# ss → 辅助气：N2（高压）——干净边缘
```

命令：`hole` · `slot` · `speed` · `gas` · `checklist` · `list`。任何命令加 `--json`
得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审一下这个激光切割件：SPCC 2.0 mm，Ø1 孔，1 mm 宽槽，500 件。"

AI 跑完计算器后按 LC 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的制造供应商，提供激光切割、钣金、冲压、CNC 加工与表面处理等服务。
本技能把切割前常用的激光切割 DFM 检查打包成了 AI 可直接调用的格式。

> **注意：** 数值是常见光纤/CO2 激光的通用经验值，机器功率、光学和气体会改变结论，
> 请与激光厂确认。本技能是设计审查辅助工具，不是正式检验报告。

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ﾷ
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ﾷ
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ﾷ
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) ·
[sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ·
[sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) ·
[sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) ﾷ
[sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ  · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
