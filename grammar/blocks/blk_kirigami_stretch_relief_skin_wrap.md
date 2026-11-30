---
id: blk_kirigami_stretch_relief_skin_wrap
name: Kirigami stretch-relief skin wrap
organism: none (laser-cut strain-relief pattern; the analogue is a conformal cutaneous
  layer)
structure: 'A 50 um metallised PET film patterned in one UV-laser setup: sensor pads
  ablated into the aluminium, joined by serpentine kirigami interconnects cut through
  the plastic, tiled as 10 x 10 mm pads alternating with 10 x 10 mm cut regions. The
  unexpanded sheet is embedded in silicone and stretched over a commercial soft gripper''s
  fingers, held on 1 mm thick tape over the ridges where contact happens.'
function: It lets wiring and sensing live on a surface that curves and stretches through
  a grip without the reading drifting, so the hand senses proximity to and temperature
  of the object it is closing on, and the whole skin is replaced cheaply between jobs.
  The pattern is what makes a brittle functional film behave like skin.
mechanism: All the strain is taken up by the cut ligaments unwinding and straightening,
  so the pads themselves see at most 3 percent strain while the sheet expands up to
  roughly 70 times its flat extent. The force stays low and nearly flat (about 0.1
  N over 0.4 m of extension) until the pattern goes taut, after which stiffness rises
  sharply, which gives a wide free stroke with a hard end stop. Rounded corners from
  the circular laser kerf spread the stress at each bend, and narrower ligaments stretch
  further before taut while wider ones survive fewer cycles.
bio_scale_mm:
- 30.0
- 50.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence:
- UV-laser ablation and cutting of a kirigami sensor network on 50 um aluminised PET
  (50 nm aluminium), patterned and cut in a single setup, expanded and embedded in
  a silicone skin wrapped around a commercial soft robotic hand (Ham 2022, DOI 10.1038/s41528-022-00225-0)
- Kirigami-patterned stretchable sensor skin integrated on a multi-fingered soft gripper
  with independently actuated joints (Park 2024, DOI 10.1089/soro.2023.0099); process
  not stated in the abstract
actuation:
- passive
- host_jaw
parameters:
- name: unit_cell_pitch
  min: 5
  max: 25
  unit: mm
  note: source tiles 10 x 10 mm pads with 10 x 10 mm interconnect regions
- name: ligament_width
  min: 0.3
  max: 3
  unit: mm
  note: source strips are 350 um wide with 50 um gaps; scaled up to FDM, width trades
    stroke against resistance
- name: slot_gap
  min: 0.3
  max: 2
  unit: mm
  note: source minimum cut removal width is 50 um
- name: sheet_thickness
  min: 0.2
  max: 0.8
  unit: mm
  note: printed TPU wall equivalent of the 50 um film
- name: expansion_ratio
  min: 2
  max: 70
  unit: ratio
  note: source measures interconnects stretched 30x and 70x with under 1 percent resistance
    change
- name: strain_before_taut
  min: 1400
  max: 3500
  unit: percent
  note: 450 um and 50 um wide patterns respectively; thin ligaments stretch furthest
- name: pad_footprint
  min: 5
  max: 30
  unit: mm
  note: source sensors are 5 x 10 mm on a 30 x 50 mm finger region, locally non-stretchable
- name: wrap_prestrain
  min: 3
  max: 20
  unit: percent
  note: source sees 4.3 percent surface strain at contact, 71 percent of its maximum
references:
- doi: 10.1038/s41528-022-00225-0
  arxiv: null
  title: UV-laser-machined stretchable multi-modal sensor network for soft robot interaction
  year: 2022
  resolved: true
- doi: 10.1089/soro.2023.0099
  arxiv: null
  title: A Sensorized Soft Robotic Hand with Adhesive Fingertips for Multimode Grasping
    and Manipulation
  year: 2024
  resolved: true
tags:
- conform
- grasp
- clean
confidence: 0.62
status: verified
restricted: false
notes: 'The electronics are not the brick; the cut pattern that converts stretch into
  a near-zero-stiffness unfolding stroke is. Two project uses: a stretchable retainer
  sleeve that holds a microfibre cloth over a pad through the whole wrist range (the
  library''s `pad_plain`, `pad_bristle` and `pad_scales` have no retention story),
  and a compliant overwrap that keeps a pad flush on a concave bowl. OVERLAP: `flexure`
  is the same monolithic-compliant family but resists deflection, while this pattern
  is designed to unfold and then hard-stop at taut - the two are complementary, not
  duplicate. DOUBT: the real device is 50 um film made by a UV laser at 30 um trace
  resolution, which FDM cannot reach; the ranges above are my scaled reading, and
  the only hard numbers in this seed''s full texts, which is why I kept the card.
  bio_scale_mm is the source''s own functional unit (a 50 x 50 mm network fitted to
  a 30 x 50 mm finger region), not an animal. Park 2024 also reports mushroom-microstructure
  adhesive fingertips at 4.18 N per fingertip and 28.29 N for three fingers, but the
  abstract names no organism and adhesion is another class (seeds s127, s118, s055),
  so I wrote no card for it; here it is referenced only for its kirigami-patterned
  stretchable sensor.'
provenance:
  query: kirigami gripper grasp
  seed: s194
  source: s2
  worker: s194
  batch: 1
---

# Kirigami stretch-relief skin wrap

Organism: none (laser-cut strain-relief pattern; the analogue is a conformal cutaneous layer).

Structure. A 50 um metallised PET film patterned in one UV-laser setup: sensor pads ablated into the aluminium, joined by serpentine kirigami interconnects cut through the plastic, tiled as 10 x 10 mm pads alternating with 10 x 10 mm cut regions. The unexpanded sheet is embedded in silicone and stretched over a commercial soft gripper's fingers, held on 1 mm thick tape over the ridges where contact happens.

Function. It lets wiring and sensing live on a surface that curves and stretches through a grip without the reading drifting, so the hand senses proximity to and temperature of the object it is closing on, and the whole skin is replaced cheaply between jobs. The pattern is what makes a brittle functional film behave like skin.

Mechanism. All the strain is taken up by the cut ligaments unwinding and straightening, so the pads themselves see at most 3 percent strain while the sheet expands up to roughly 70 times its flat extent. The force stays low and nearly flat (about 0.1 N over 0.4 m of extension) until the pattern goes taut, after which stiffness rises sharply, which gives a wide free stroke with a hard end stop. Rounded corners from the circular laser kerf spread the stress at each bend, and narrower ligaments stretch further before taut while wider ones survive fewer cycles.

Scale: organism 30 to 50 mm; proposed brick 50 to 120 mm.

Other print evidence (not FDM):
- UV-laser ablation and cutting of a kirigami sensor network on 50 um aluminised PET (50 nm aluminium), patterned and cut in a single setup, expanded and embedded in a silicone skin wrapped around a commercial soft robotic hand (Ham 2022, DOI 10.1038/s41528-022-00225-0)
- Kirigami-patterned stretchable sensor skin integrated on a multi-fingered soft gripper with independently actuated joints (Park 2024, DOI 10.1089/soro.2023.0099); process not stated in the abstract

References:
- UV-laser-machined stretchable multi-modal sensor network for soft robot interaction (2022), doi:10.1038/s41528-022-00225-0
- A Sensorized Soft Robotic Hand with Adhesive Fingertips for Multimode Grasping and Manipulation (2024), doi:10.1089/soro.2023.0099

Notes. The electronics are not the brick; the cut pattern that converts stretch into a near-zero-stiffness unfolding stroke is. Two project uses: a stretchable retainer sleeve that holds a microfibre cloth over a pad through the whole wrist range (the library's `pad_plain`, `pad_bristle` and `pad_scales` have no retention story), and a compliant overwrap that keeps a pad flush on a concave bowl. OVERLAP: `flexure` is the same monolithic-compliant family but resists deflection, while this pattern is designed to unfold and then hard-stop at taut - the two are complementary, not duplicate. DOUBT: the real device is 50 um film made by a UV laser at 30 um trace resolution, which FDM cannot reach; the ranges above are my scaled reading, and the only hard numbers in this seed's full texts, which is why I kept the card. bio_scale_mm is the source's own functional unit (a 50 x 50 mm network fitted to a 30 x 50 mm finger region), not an animal. Park 2024 also reports mushroom-microstructure adhesive fingertips at 4.18 N per fingertip and 28.29 N for three fingers, but the abstract names no organism and adhesion is another class (seeds s127, s118, s055), so I wrote no card for it; here it is referenced only for its kirigami-patterned stretchable sensor.
