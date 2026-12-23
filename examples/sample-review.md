# Example — Sinbo laser cutting review

**Input prompt:** "Review this laser-cut part for cuttability: SPCC 2.0 mm, hole Ø1.0 mm,
slot 1.0 mm wide, 500 pcs."

**Calculator runs**

```text
$ python3 scripts/sinbo_lasercutting_dfm.py hole --thickness 2 --dia 1.0
￘1 in T2 → TOO SMALL (min 2 mm)
WARNING: Ø1 < min 2 mm (max(1, 1×T)) — enlarge or punch

$ python3 scripts/sinbo_lasercutting_dfm.py slot --thickness 2 --width 1.0
slot 1 mm in T2 → TOO NARROW (min 3 mm)
WARNING: slot 1 mm < min 3 mm (max(1, 1.5×T)) — widen or punch

$ python3 scripts/sinbo_lasercutting_dfm.py speed --material steel --thickness 2
steel · T2 → cutting speed ~5 m/min (midpoint of typical range)

$ python3 scripts/sinbo_lasercutting_dfm.py gas --material steel
steel → assist gas: O2 (or N2 for clean edge)
```

**Output**

## Sinbo laser cutting review — part

Material: SPCC | T: 2.0 mm | Process: fiber laser | Qty: 500
Verdict: **FIX BEFORE CUT**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | LC-03 | Hole Ø1.0 < min 2.0 mm (1×T) | Enlarge to ≥ 2 mm, or punch |
| 2 | BLOCKER | LC-04 | Slot 1.0 mm < min 3.0 mm (1.5×T) | Widen to ≥ 3 mm, or punch |
| 3 | NOTE | LC-06 | Gas not stated | Use O2 for mild steel |
| 4 | NOTE | LC-09 | Nesting not planned | Nest ≥ 70 %; add bridges |

**Cost hints:** enlarging the hole/slot avoids a rejected cut; punching the small
features and laser-cutting the profile is a common hybrid.

> General shop defaults — confirm with the laser shop.

> AI生成
