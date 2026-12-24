# Sinbo Laser Cutting Skill

> Agent Skill · laser cutting (fiber / CO2) design-for-manufacturability review
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) for reviewing laser-cut sheet metal parts
before cutting: material/thickness limits, kerf, minimum hole/slot, cutting speed,
assist gas, edge quality, dross, heat-affected zone, nesting and when laser cutting
beats stamping / waterjet / plasma.

It gives the agent a **10-point quick screen**, a **12-rule DFM rule book** (LC-01 …
LC-12), **material / speed / gas tables**, and a **zero-dependency calculator** for
hole, slot, speed and gas checks.

## What it covers

| Area | What the skill knows |
|---|---|
| Material | SPCC/CRS, galvanized, 304/316 stainless, aluminium 5052/6061, brass, copper, titanium; fiber 0.5–12 mm |
| Kerf | 0.2–0.5 mm; account for tight fits |
| Holes | min hole ≥ 1 mm / 1×T |
| Slots | min slot ≥ 1.5×T (min 1 mm) |
| Speed | per material/thickness table (m/min) |
| Gas | O2 mild, N2 stainless/aluminium |
| Edge | dross, taper, HAZ, deburr |
| Nesting | ≥ 70 %, bridges |
| Quantity | 1–100,000 pcs (no tooling) |

## What's in the box

```
sinbo-laser-cutting-skill/
├── SKILL.md                          # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md                  # LC-01 … LC-12 rule book
│   ├── materials.md                  # materials, speed / gas tables
│   └── rfq-checklist.md             # what to send for a laser quote
├── scripts/
│   └── sinbo_lasercutting_dfm.py     # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_lasercutting_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_lasercutting_dfm.py hole   --thickness 2 --dia 1.0
# Ø1 in T2 → TOO SMALL (min 2 mm)

python3 scripts/sinbo_lasercutting_dfm.py slot   --thickness 2 --width 1.0
# slot 1 mm in T2 → TOO NARROW (min 3 mm)

python3 scripts/sinbo_lasercutting_dfm.py speed   --material steel --thickness 2
# steel · T2 → cutting speed ~5 m/min

python3 scripts/sinbo_lasercutting_dfm.py gas     --material ss
# ss → assist gas: N2 (high pressure) — clean edge
```

Commands: `hole` · `slot` · `speed` · `gas` · `checklist` · `list`.
Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review this laser-cut part for cuttability: SPCC 2.0 mm, hole Ø1.0 mm, slot 1.0 mm
> wide, 500 pcs."

The agent runs the calculator and answers in the `BLOCKER / WARNING / NOTE` format
citing LC rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a manufacturing supplier in Dongguan, China offering laser cutting, sheet metal,
stamping, CNC machining and finishing. This skill packages the everyday laser-cutting
DFM checks used before a cut.

> **Note:** values are general shop defaults for common fiber / CO2 lasers. Machine
> power, optics and gas change the limits — confirm with the laser shop. This is a
> design review aid, not a formal inspection report.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ﾷ
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) ﾷ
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
