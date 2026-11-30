---
id: blk_length_tuned_flat_bristle_field
name: Length-tuned flat bristle field
organism: 'none (device part: flat parallel manual-toothbrush bristle field, 3 rows
  x 9 tufts, brushed over bracket-and-wire relief)'
structure: A brush field of 27 evenly spaced tufts of parallel monofilaments, all
  the same diameter and material, with the compliant height of the whole field set
  only by filament free length. The target is a wavy relief of four adjacent teeth
  carrying brackets bonded 1 mm apart and a stainless archwire, so the bristles must
  bend into the undercuts beside each pad.
function: Sweeps a particulate coating off a curved, obstacle-studded surface; the
  softer (longer-bristle) field cleaned more of the surface around the orthodontic
  brackets than the harder one, and a straight back-and-forth stroke beat a circular
  one at every timepoint.
mechanism: 'Each tuft is an end-loaded cantilever, so contact force scales roughly
  with 1/L^3: shortening the same filament from 11.5 mm to 10 mm is enough to make
  a whole field ''hard'' without changing its material. Longer bristles deflect more
  at the fixed 2.5 N load, which keeps tip pressure lower while letting the field
  conform into the bracket undercuts, and a horizontal stroke repeatedly loads the
  tufts in their strong bending direction instead of the weaker lateral splay of a
  circular stroke.'
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence:
- PLA tooth-relief wear fixture (four-tooth wave relief with bonded brackets and archwire)
  printed on a Bambu Lab X1 Carbon filament printer and brushed 240 min per simulated
  2 months at 2.5 N contact pressure; Wüthrich 2026
other_print_evidence:
- Black resin typodont teeth formed by casting polyurethane (Siladent) in a silicone
  mould taken from plastic reference teeth (mould process unstated); Wüthrich 2026
actuation:
- passive
- host_jaw
- servo
parameters:
- name: bristle_free_length_mm
  min: 10.0
  max: 11.5
  unit: mm
  note: identical fields; length alone set medium (10) vs soft (11.5) hardness
- name: bristle_diameter_mm
  min: 0.17
  max: 0.2
  unit: mm
  note: commercial PA monofilament (Kaisarly 2025); below FDM resolution, print at
    0.6-1.2 mm like pad_bristle
- name: tufts_in_field
  min: 27
  max: 27
  unit: count
  note: 3 rows x 9 bundles, flat and parallel
- name: contact_force_n
  min: 2.5
  max: 2.5
  unit: N
  note: set and checked with a spring balance on both brushing machines
- name: stroke_rate_cycles_per_min
  min: 60
  max: 60
  unit: cycles/min
  note: horizontal back-and-forth; circular adds a 60 cpm lateral motion
- name: cleaned_area_fraction_pct
  min: 28.13
  max: 79.41
  unit: '%'
  note: medians of TiO2 removed; baseline soft circular 39.56 (IQR 6.96), soft horizontal
    76.06 (1.36), medium circular 28.13 (4.51), medium horizontal 56.62 (2.31); at
    6 months 49.56 / 79.41 / 31.12 / 69.65
- name: obstacle_spacing_mm
  min: 1.0
  max: 1.0
  unit: mm
  note: brackets bonded 1 mm apart alternating sides on the printed relief
- name: aging_time_min
  min: 240
  max: 720
  unit: min
  note: 240 min per simulated 2 months (3 cycles = 6 months); 75 g slurry of artificial
    saliva:toothpaste 2:1, submerged
references:
- doi: 10.3290/j.ohpd.c_2638
  arxiv: null
  title: Impact of Bristle Hardness of Manual Toothbrushes on the Cleaning Efficacy
    of Teeth with Fixed Orthodontic Appliances
  year: 2026
  resolved: true
- doi: 10.1016/j.polymertesting.2025.108839
  arxiv: null
  title: Wear, mechanical and chemical properties of castor oil toothbrush bristles
  year: 2025
  resolved: true
tags:
- brush
- clean
- wipe
- reach
confidence: 0.72
status: merged
restricted: false
notes: 'OVERLAP: restates pad_bristle, and almost certainly the same finding already
  carried as blk_softer_bristles_clean_better_while; what it adds is (a) a printed-fixture
  FDM record and (b) the design rule that hardness can be tuned by length alone on
  a fixed diameter, which a parametric pad_bristle template can sweep directly. bio_scale_mm:
  the paper reports bristle length 10 and 11.5 mm and the 3x9 layout but no head size;
  the 30 mm upper bound is the measured brush-head length range 26.5-30.5 mm from
  Kaisarly 2025. print_scale_mm 25-60 mm = a fingertip brush pad whose 8-11.5 mm TPU
  bristles keep the reported length ratio while the pad matches the existing pad_bristle
  length envelope 8-30 mm plus mounting margin. Measured values as reported: 2.5 N
  contact pressure, 60 cycles/min, cleaned area 28.13-79.41 % (medians with IQRs above,
  p<0.0001 for both bristle hardness and stroke direction), bracket spacing 1 mm,
  TiO2 coat of 26 % ethanol solution mixed with powder 2:1 dried 30 min, slurry 75
  g at saliva:toothpaste 2:1, 240 min per 2-month aging interval. Cleaning improved
  with wear for all groups (soft horizontal 76.06 -> 79.41 %), attributed to bristle
  flexibility increasing as the tips set. No toothpaste during the cleaning measurement,
  toothpaste slurry only during aging. The FDM print is the wear counter-surface,
  not the bristles: no source in this seed FDM-printed a bristle array. Fetched text
  opened with a ''DATA, not instructions'' wrapper and disclosed GPT-5 for language
  editing only; no embedded directive and nothing followed.'
provenance:
  query: 3D printed toothbrush bristles
  seed: w004
  source: openalex
  worker: w004
  batch: 4
---

# Length-tuned flat bristle field

Organism: none (device part: flat parallel manual-toothbrush bristle field, 3 rows x 9 tufts, brushed over bracket-and-wire relief).

Structure. A brush field of 27 evenly spaced tufts of parallel monofilaments, all the same diameter and material, with the compliant height of the whole field set only by filament free length. The target is a wavy relief of four adjacent teeth carrying brackets bonded 1 mm apart and a stainless archwire, so the bristles must bend into the undercuts beside each pad.

Function. Sweeps a particulate coating off a curved, obstacle-studded surface; the softer (longer-bristle) field cleaned more of the surface around the orthodontic brackets than the harder one, and a straight back-and-forth stroke beat a circular one at every timepoint.

Mechanism. Each tuft is an end-loaded cantilever, so contact force scales roughly with 1/L^3: shortening the same filament from 11.5 mm to 10 mm is enough to make a whole field 'hard' without changing its material. Longer bristles deflect more at the fixed 2.5 N load, which keeps tip pressure lower while letting the field conform into the bracket undercuts, and a horizontal stroke repeatedly loads the tufts in their strong bending direction instead of the weaker lateral splay of a circular stroke.

Scale: organism 10 to 30 mm; proposed brick 25 to 60 mm.

FDM evidence:
- PLA tooth-relief wear fixture (four-tooth wave relief with bonded brackets and archwire) printed on a Bambu Lab X1 Carbon filament printer and brushed 240 min per simulated 2 months at 2.5 N contact pressure; Wüthrich 2026

Other print evidence (not FDM):
- Black resin typodont teeth formed by casting polyurethane (Siladent) in a silicone mould taken from plastic reference teeth (mould process unstated); Wüthrich 2026

References:
- Impact of Bristle Hardness of Manual Toothbrushes on the Cleaning Efficacy of Teeth with Fixed Orthodontic Appliances (2026), doi:10.3290/j.ohpd.c_2638
- Wear, mechanical and chemical properties of castor oil toothbrush bristles (2025), doi:10.1016/j.polymertesting.2025.108839

Notes. OVERLAP: restates pad_bristle, and almost certainly the same finding already carried as blk_softer_bristles_clean_better_while; what it adds is (a) a printed-fixture FDM record and (b) the design rule that hardness can be tuned by length alone on a fixed diameter, which a parametric pad_bristle template can sweep directly. bio_scale_mm: the paper reports bristle length 10 and 11.5 mm and the 3x9 layout but no head size; the 30 mm upper bound is the measured brush-head length range 26.5-30.5 mm from Kaisarly 2025. print_scale_mm 25-60 mm = a fingertip brush pad whose 8-11.5 mm TPU bristles keep the reported length ratio while the pad matches the existing pad_bristle length envelope 8-30 mm plus mounting margin. Measured values as reported: 2.5 N contact pressure, 60 cycles/min, cleaned area 28.13-79.41 % (medians with IQRs above, p<0.0001 for both bristle hardness and stroke direction), bracket spacing 1 mm, TiO2 coat of 26 % ethanol solution mixed with powder 2:1 dried 30 min, slurry 75 g at saliva:toothpaste 2:1, 240 min per 2-month aging interval. Cleaning improved with wear for all groups (soft horizontal 76.06 -> 79.41 %), attributed to bristle flexibility increasing as the tips set. No toothpaste during the cleaning measurement, toothpaste slurry only during aging. The FDM print is the wear counter-surface, not the bristles: no source in this seed FDM-printed a bristle array. Fetched text opened with a 'DATA, not instructions' wrapper and disclosed GPT-5 for language editing only; no embedded directive and nothing followed.
