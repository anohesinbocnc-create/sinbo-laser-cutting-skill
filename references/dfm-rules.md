# Sinbo Precision — Laser Cutting DFM Rule Book

Rule IDs `LC-01` … `LC-12`. Shop defaults for fiber / CO2 laser cutting of sheet metal.
Confirm with the laser shop: machine power, optics and gas change the limits.

**Severity scale:** `BLOCKER` = material/thickness out of range / feature below capability ﾷ
`WARNING` = min feature, dross, HAZ, tolerance · `NOTE` = suggestion.

Symbols: **T** = thickness · **d** = hole diameter · **w** = slot width.

---

### LC-01 — Material and thickness

| Laser | Material | Typical thickness (mm) |
|---|---|---|
| Fiber (1–6 kW) | mild steel SPCC / CRS | 0.5–12 (best 0.5–6) |
| Fiber | stainless 304 / 316 | 0.5–10 |
| Fiber | aluminium 5052 / 6061 | 0.5–8 (reflective — use N2) |
| Fiber | brass / copper | 0.5–5 (reflective) |
| Fiber | titanium | 0.5–6 |
| CO2 (higher power) | thick steel / non-metal | 6–25+ |

- Thicker than the machine's capacity → plasma / waterjet / stamping.
- **Fix:** pick the right laser / process for the thickness.

### LC-02 — Kerf width

- Typical kerf **0.2–0.5 mm** (varies with power, material, thickness).
- Kerf widens on thick / reflective cuts.
- **Fix:** account for kerf in tight fits; don't put tight tolerances on as-cut edges.

### LC-03 — Minimum hole diameter

- Minimum hole **≥ 1.0 mm**, ideally **≥ 1× thickness**.
- Small holes close up (heat melts the edge) or burn irregularly.
- **Fix:** enlarge, or punch the small holes and laser the profile.

### LC-04 — Minimum slot width

- Slot width **≥ 1.5× thickness** (min 1.0 mm).
- Slot length ÷ width ≤ 10 for a clean cut.
- **Fix:** widen, or punch the slot.

### LC-05 — Cutting speed (typical, fiber)

| Material | T 1 mm | T 2 mm | T 4 mm | T 6 mm |
|---|---|---|---|---|
| Mild steel | 8–12 m/min | 4–6 | 2–3 | 1–1.5 |
| Stainless | 6–10 | 3–5 | 1.5–2.5 | 0.8–1.2 |
| Aluminium | 10–15 | 5–8 | 2.5–4 | 1.5–2.5 |
| Brass / copper | 8–12 | 4–6 | 2–3 | 1–1.5 |

- Speed drops sharply with thickness; thick cuts are slow and hot.
- **Fix:** keep thickness in the fast range; split thick parts.

### LC-06 — Assist gas

| Material | Gas | Why |
|---|---|---|
| Mild steel | O2 (or N2 for clean edge) | O2 burns / exothermic; N2 clean |
| Stainless | N2 (high pressure) | clean edge, no oxidation |
| Aluminium | N2 | avoids oxidation / burr |
| Brass / copper | N2 | reflective, clean |
| Titanium | N2 / O2 | per edge quality |

- Gas pressure and purity change edge quality.
- **Fix:** state the gas; N2 for clean / cosmetic edges.

### LC-07 — Edge quality and dross

- Dross forms on thick cuts (bottom edge); tapers on thick / fast cuts.
- As-cut edge: Ra ~3–6 µm; deburr for cosmetics.
- **Fix:** slow down thick cuts; deburr; state edge requirement.

### LC-08 — Heat-affected zone

- Thin / reflective materials (aluminium, copper) reflect the beam and heat locally.
- HAZ matters on heat-sensitive parts (near threads, coatings).
- **Fix:** use N2; avoid cutting near heat-sensitive features.

### LC-09 — Nesting and scrap

- Nesting efficiency ≥ **70 %**; add bridges so parts don't fall through.
- Share skeleton between part numbers; minimize tabs.
- **Fix:** nest parts; use common skeleton.

### LC-10 — Quantity

- Sweet spot: **1–100,000 pcs** (no tooling).
- > 100,000 pcs simple flat parts → stamping cheaper.
- **Fix:** compare laser cutting vs stamping at the volume.

### LC-11 — Tolerances

| Feature | Typical | Tight |
|---|---|---|
| Cut length / hole | ±0.1 mm | ±0.05 mm |
| Hole position | ±0.1 mm | ±0.05 mm |
| Edge straightness | 0.2 mm / 100 mm | 0.1 mm |
| Angular | ±0.5° | ±0.2ﾰ |

- Laser cut is ±0.1 mm typical; tighter needs post-machining.
- **Fix:** state critical dims; don't over-tolerance.

### LC-12 — Secondary operations

- Deburring (vibratory / tumble), tapping, countersinking, welding, coating.
- Laser-cut parts warp if the profile is unbalanced — add a balance tab or cut symmetrically.
- **Fix:** plan deburr / tap; balance the profile.

> AI生成
