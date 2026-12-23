#!/usr/bin/env python3
"""
sinbo_lasercutting_dfm.py — quick laser cutting DFM calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_lasercutting_dfm.py hole   --thickness 2 --dia 1.0
    python sinbo_lasercutting_dfm.py slot   --thickness 2 --width 2
    python sinbo_lasercutting_dfm.py speed   --material steel --thickness 2
    python sinbo_lasercutting_dfm.py gas     --material ss
    python sinbo_lasercutting_dfm.py checklist
    python sinbo_lasercutting_dfm.py list
"""
from __future__ import annotations

import argparse
import json
import sys

CHECKLIST = [
    ("LC-01", "Material + thickness", "fiber 0.5–12 mm steel; CO2 thicker"),
    ("LC-02", "Kerf width", "0.2–0.5 mm; account for tight fits"),
    ("LC-03", "Min hole Ø", "≥ 1 mm, ideally ≥ 1× thickness"),
    ("LC-04", "Min slot width", "≥ 1.5× thickness (min 1 mm)"),
    ("LC-05", "Cutting speed", "per material / thickness table"),
    ("LC-06", "Assist gas", "O2 mild, N2 stainless / Al"),
    ("LC-07", "Edge quality / dross", "slow thick cuts; deburr"),
    ("LC-08", "Heat-affected zone", "thin / reflective materials"),
    ("LC-09", "Nesting / scrap", "nesting ≥ 70 %"),
    ("LC-10", "Quantity", "1–100,000 pcs (no tooling)"),
]

# speed (m/min) midpoints per material × thickness (mm) -> speed
SPEED = {
    "steel": {1: 10, 2: 5, 4: 2.5, 6: 1.25, 8: 0.8, 10: 0.5},
    "ss": {1: 8, 2: 4, 4: 2, 6: 1, 8: 0.65, 10: 0.4},
    "al": {1: 12.5, 2: 6.5, 4: 3.25, 6: 2, 8: 1.25, 10: 0.85},
    "brass": {1: 10, 2: 5, 4: 2.5, 6: 1.25, 8: 0.8, 10: 0.5},
}

GAS = {
    "steel": "O2 (or N2 for clean edge)",
    "ss": "N2 (high pressure) — clean edge",
    "al": "N2 — avoids oxidation / burr",
    "brass": "N2 — reflective, clean",
    "ti": "N2 / O2 — per edge quality",
}

ALIASES = {
    "steel": "steel", "spcc": "steel", "crs": "steel", "mild-steel": "steel",
    "ss": "ss", "stainless": "ss", "304": "ss", "316": "ss",
    "al": "al", "aluminium": "al", "aluminum": "al", "5052": "al", "6061": "al",
    "brass": "brass", "copper": "brass",
    "ti": "ti", "titanium": "ti",
}


def _r(x, nd=2):
    return round(float(x), nd)


def _mat(m):
    key = (m or "steel").strip().lower()
    if key not in ALIASES:
        raise SystemExit(f"unknown material '{m}' (steel / ss / al / brass / ti)")
    return ALIASES[key]


def hole(thickness, dia):
    if thickness <= 0 or dia <= 0:
        raise SystemExit("thickness and dia must be > 0")
    min_dia = max(1.0, 1.0 * thickness)
    if dia < min_dia:
        verdict = "too small"
        warnings = [f"Ø{dia:g} < min {min_dia:g} mm (max(1, 1×T)) — enlarge or punch"]
    else:
        verdict, warnings = "ok", []
    return {"thickness_mm": _r(thickness), "hole_dia_mm": _r(dia),
            "min_hole_mm": _r(min_dia), "verdict": verdict, "warnings": warnings}


def slot(thickness, width):
    if thickness <= 0 or width <= 0:
        raise SystemExit("thickness and width must be > 0")
    min_w = max(1.0, 1.5 * thickness)
    if width < min_w:
        verdict = "too narrow"
        warnings = [f"slot {width:g} mm < min {min_w:g} mm (max(1, 1.5×T)) — widen or punch"]
    else:
        verdict, warnings = "ok", []
    return {"thickness_mm": _r(thickness), "slot_width_mm": _r(width),
            "min_width_mm": _r(min_w), "verdict": verdict, "warnings": warnings}


def speed(material, thickness):
    mat = _mat(material)
    if thickness <= 0:
        raise SystemExit("thickness must be > 0")
    table = SPEED[mat]
    keys = sorted(table)
    if thickness in table:
        v = table[thickness]
    else:
        v = next((table[k] for k in reversed(keys) if k <= thickness), table[keys[0]])
    return {"material": mat, "thickness_mm": _r(thickness),
            "cutting_speed_m_min": _r(v, 2), "note": "midpoint of typical range"}


def gas(material):
    mat = _mat(material)
    return {"material": mat, "assist_gas": GAS[mat]}


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_lasercutting_dfm.py",
                               description="Sinbo Precision — laser cutting DFM calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("hole", "minimum laser-cut hole")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--dia", type=float, required=True)

    s = add("slot", "minimum laser-cut slot width")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--width", type=float, required=True)

    s = add("speed", "typical cutting speed")
    s.add_argument("--material", default="steel")
    s.add_argument("--thickness", type=float, required=True)

    s = add("gas", "recommended assist gas")
    s.add_argument("--material", default="steel")

    add("checklist", "print the 10-point quick screen")
    add("list", "dump all data as JSON")

    args = p.parse_args(argv)

    def emit(r, txt):
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)

    if args.cmd == "hole":
        r = hole(args.thickness, args.dia)
        txt = f"￘{r['hole_dia_mm']:g} in T{r['thickness_mm']:g} → {r['verdict'].upper()} (min {r['min_hole_mm']:g} mm)"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        emit(r, txt); return 0

    if args.cmd == "slot":
        r = slot(args.thickness, args.width)
        txt = f"slot {r['slot_width_mm']:g} mm in T{r['thickness_mm']:g} → {r['verdict'].upper()} (min {r['min_width_mm']:g} mm)"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        emit(r, txt); return 0

    if args.cmd == "speed":
        r = speed(args.material, args.thickness)
        emit(r, f"{r['material']} · T{r['thickness_mm']:g} → cutting speed ~{r['cutting_speed_m_min']:g} m/min ({r['note']})")
        return 0

    if args.cmd == "gas":
        r = gas(args.material)
        emit(r, f"{r['material']} → assist gas: {r['assist_gas']}")
        return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<6} {name:<26} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        if args.json:
            print(json.dumps([{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST], indent=2))
        else:
            print("Sinbo laser cutting quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({"speed": SPEED, "gas": GAS}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())