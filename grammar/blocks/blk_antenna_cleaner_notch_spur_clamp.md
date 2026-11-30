---
id: blk_antenna_cleaner_notch_spur_clamp
name: Antenna cleaner notch-spur clamp
organism: Camponotus rufifemur (carpenter ant)
structure: 'A two-part clamp at the foreleg tibia-tarsus joint: a concave notch on
  the basitarsus carrying bristles, a comb and a brush of flexible setae, facing a
  tibial spur that carries its own comb and brush. The spur joint has no musculature
  and hinges passively as the tibia-tarsus angle changes.'
function: The ant clamps one antenna between notch and spur and pulls it through,
  so the two facing hair arrays scrape dust and secretions off the sensilla-bearing
  flagellum. It then cleans the cleaner itself with the mouthparts, keeping the olfactory
  appendage usable in dusty places.
mechanism: Closing the tibia-tarsus joint presses notch against spur around the antenna,
  so a one-way pull draws the flagellum through a converging slot whose hair gaps
  are narrower than the particles to be stripped. The hair arrays ride oblique to
  the surface and interdigitate between the sensilla, and the comb gaps match the
  sensilla base width. Two simulated strokes at 0.2 mN removed 84% (notch) and 64%
  (spur) of 3.5-4.5 um fluorescent beads (medians), falling to 71% and 12% once bristles,
  comb and brush were ablated.
bio_scale_mm:
- 0.15
- 0.6
print_scale_mm:
- 35.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: clamp_aperture_closed
  min: 0.3
  max: 2.0
  unit: mm
  note: gap between the two facing comb faces when clamped; must sit under the diameter
    of the rod being wiped.
- name: rod_capacity_diameter
  min: 10
  max: 30
  unit: mm
  note: cable, tool shaft or gripper finger the brick strips; set so the ~150 um antenna
    scales up 150-300 times.
- name: comb_gap
  min: 0.3
  max: 0.8
  unit: mm
  note: pitch of the stiff comb teeth, the narrowest of the three zones on the ant
    notch.
- name: brush_gap
  min: 1.0
  max: 3.0
  unit: mm
  note: pitch of the flexible setae, measured intermediate between comb and bristles.
- name: bristle_gap
  min: 3.0
  max: 8.0
  unit: mm
  note: pitch of the thick conical leading bristles, the widest zone, so it sheds
    coarse debris first.
- name: stroke_length
  min: 20
  max: 80
  unit: mm
  note: pull-through travel per pass; the simulated stroke was 3 mm and ants usually
    pulled the antenna through twice.
- name: notch_included_angle
  min: 90
  max: 170
  unit: deg
  note: concavity of the fixed jaw that cradles the rod; wider angles tolerate a range
    of diameters.
references:
- doi: 10.1098/rsos.150129
  arxiv: null
  title: Functional morphology and efficiency of the antenna cleaner in Camponotus
    rufifemur ants
  year: 2015
  resolved: true
tags:
- clean
- grasp
- scrape
- brush
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps library entry pad_bristle (family tip, status template, biology ''insect
  grooming setae and combs'', no sources attached): this card adds the device-level
  geometry (two facing hair-bearing jaws straddling a rod, one closed passively by
  joint angle) and the first quantified removal numbers for that template. No source
  in this seed printed or robotically built any version, so both evidence lists are
  empty. print_scale_mm chosen by scaling the straddled antenna 150-300 times to a
  real cable or finger diameter, which puts comb gaps at 0.3-0.8 mm, i.e. at FDM resolution
  in TPU. bio_scale_mm inferred from the reported SEM scale bars (150 um clamped cleaner,
  100 um notch, 50 um spur); the paper gives no explicit length for the cleaner. Residual
  doubt: ablation of the notch only dropped removal from 84% to 71%, so the clamp
  geometry itself carries part of the work there, while on the spur the drop (64%
  to 12%) is almost all in the hairs.'
provenance:
  query: insect antenna cleaning comb mechanics
  seed: s081
  source: s2
  worker: s081
  batch: 1
---

# Antenna cleaner notch-spur clamp

Organism: Camponotus rufifemur (carpenter ant).

Structure. A two-part clamp at the foreleg tibia-tarsus joint: a concave notch on the basitarsus carrying bristles, a comb and a brush of flexible setae, facing a tibial spur that carries its own comb and brush. The spur joint has no musculature and hinges passively as the tibia-tarsus angle changes.

Function. The ant clamps one antenna between notch and spur and pulls it through, so the two facing hair arrays scrape dust and secretions off the sensilla-bearing flagellum. It then cleans the cleaner itself with the mouthparts, keeping the olfactory appendage usable in dusty places.

Mechanism. Closing the tibia-tarsus joint presses notch against spur around the antenna, so a one-way pull draws the flagellum through a converging slot whose hair gaps are narrower than the particles to be stripped. The hair arrays ride oblique to the surface and interdigitate between the sensilla, and the comb gaps match the sensilla base width. Two simulated strokes at 0.2 mN removed 84% (notch) and 64% (spur) of 3.5-4.5 um fluorescent beads (medians), falling to 71% and 12% once bristles, comb and brush were ablated.

Scale: organism 0.15 to 0.6 mm; proposed brick 35 to 80 mm.

References:
- Functional morphology and efficiency of the antenna cleaner in Camponotus rufifemur ants (2015), doi:10.1098/rsos.150129

Notes. Overlaps library entry pad_bristle (family tip, status template, biology 'insect grooming setae and combs', no sources attached): this card adds the device-level geometry (two facing hair-bearing jaws straddling a rod, one closed passively by joint angle) and the first quantified removal numbers for that template. No source in this seed printed or robotically built any version, so both evidence lists are empty. print_scale_mm chosen by scaling the straddled antenna 150-300 times to a real cable or finger diameter, which puts comb gaps at 0.3-0.8 mm, i.e. at FDM resolution in TPU. bio_scale_mm inferred from the reported SEM scale bars (150 um clamped cleaner, 100 um notch, 50 um spur); the paper gives no explicit length for the cleaner. Residual doubt: ablation of the notch only dropped removal from 84% to 71%, so the clamp geometry itself carries part of the work there, while on the spur the drop (64% to 12%) is almost all in the hairs.
