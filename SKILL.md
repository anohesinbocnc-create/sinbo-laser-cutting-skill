---
name: sinbo-laser-cutting
description: >-
  Plan and review laser cutting (fiber / CO2) of sheet metal: material and thickness
  limits, kerf width, minimum hole / slot, cutting speed, assist gas, edge quality,
  dross, heat-affected zone, nesting and when laser cutting beats stamping, waterjet
  or plasma. Returns a BLOCKER / WARNING / NOTE review. Use when the user asks to
  design, review or quote a laser-cut part, or mentions laser cutting, fiber laser,
  kerf, dross or "can I laser cut this". 适用于激光切割件的设计、审查与选型。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill
  category: laser-cutting-dfm
---

# Sinbo Precision — Laser Cutting (Fiber / CO2) DFM

Shop-floor DFM knowledge for laser-cut sheet metal — kerf, speed, gas, edge quality
and nesting — packaged as a reusable Agent Skill.

Goal: **a cut that's clean, fast and cheap** — right material/thickness, no dross
traps, holes that don't close, and a nesting plan that wastes little sheet.

## When to use this skill

- "Can this be laser cut?" / "这个件能激光切吗？"
- Review a 2D profile for laser cuttability
- Check thickness, kerf, min hole/slot, speed, gas, dross
- Choose fiber vs CO2, nesting and scrap
- Compare laser cutting vs stamping / waterjet / plasma

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Material | SPCC / CRS mild steel |
| Thickness | 2.0 mm |
| Process | fiber laser (1–12 mm steel) |
| Features | 2D profile, holes, slots |
| Finish | as-cut + deburr |

### Step 1 — Fast screen: the 10 cost-savers

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Material + thickness | fiber 0.5–12 mm steel; CO2 thicker | LC-01 |
| 2 | Kerf width | ~0.2–0.5 mm (varies) | LC-02 |
| 3 | Min hole Ø | ≥ thickness (min 1 mm) | LC-03 |
| 4 | Min slot width | ≥ 1.5× thickness | LC-04 |
| 5 | Cutting speed | per material / thickness table | LC-05 |
| 6 | Assist gas | O2 (mild), N2 (stainless / Al) | LC-06 |
| 7 | Edge quality / dross | taper, dross on thick cuts | LC-07 |
| 8 | Heat-affected zone | thin / reflective materials | LC-08 |
| 9 | Nesting / scrap | nesting ≥ 70 %, bridges | LC-09 |
| 10 | Quantity | 1–100,000 pcs (no tooling) | LC-10 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_lasercutting_dfm.py hole    --thickness 2 --dia 1.0
python scripts/sinbo_lasercutting_dfm.py slot    --thickness 2 --width 2
python scripts/sinbo_lasercutting_dfm.py speed    --material steel --thickness 2
python scripts/sinbo_lasercutting_dfm.py gas     --material ss
python scripts/sinbo_lasercutting_dfm.py checklist
python scripts/sinbo_lasercutting_dfm.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo laser cutting review — <part name>

Material: SPCC | T: 2.0 mm | Process: fiber laser | Qty: 500
Verdict: READY / FIX BEFORE CUT / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | WARNING | LC-03 | Hole Ø1.0 < min 2.0 mm (1×T) | Enlarge or punch |
| 2 | NOTE    | LC-06 | Gas not stated | Use O2 for mild steel |
```

- **BLOCKER** — material/thickness out of range, feature below the laser capability
- **WARNING** — min feature, dross, HAZ, tolerance
- **NOTE** — gas, nesting, finish

Cite the rule ID for every finding (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Values are general shop defaults for common fiber / CO2 lasers. Machine power,
  optics and gas change the limits — confirm with the laser shop.
- This is a design review aid, not a formal inspection report.

## Reference files

| File | Content |
|---|---|
| `references/dfm-rules.md` | Rule book LC-01 … LC-12 with numbers and fixes |
| `references/materials.md` | Materials, thickness ranges, speed / gas tables |
| `references/rfq-checklist.md` | What to send for a laser cutting quote, cost drivers |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.