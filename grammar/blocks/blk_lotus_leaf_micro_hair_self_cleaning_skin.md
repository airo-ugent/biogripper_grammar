---
id: blk_lotus_leaf_micro_hair_self_cleaning_skin
name: Lotus-leaf micro-hair self-cleaning skin
organism: Nelumbo nucifera (sacred lotus)
structure: The upper cuticle carries a dense network of fine hairs/papillae, so a
  water drop rests on the tips of the field with air held underneath rather than spreading
  over the solid. The review describes it as a dense network of hairs producing a
  large contact angle, i.e. deliberately reduced wettability.
function: 'Keeps the leaf dry and clean: water beads and rolls, picking up particulate
  and biofilm rather than letting it wet in and adhere, which in the review''s application
  is the route to appliances that resist plaque build-up on adhesive margins.'
mechanism: 'The roughness multiplies the intrinsic hydrophobicity of the surface chemistry
  (a composite solid-air contact), so wetting costs energy and droplets stay mobile.
  For a tool it is the inverse of the adhesion bricks: a face that will not develop
  a wetted contact cannot pick up slurry or hold a cleaning medium, so debris releases
  on the next stroke instead of glazing the pad.'
bio_scale_mm:
- 100.0
- 300.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: hair_field_pitch
  min: 0.4
  max: 1.5
  unit: mm
  note: proposed FDM floor; the real lotus papillae field is two to three orders finer
    and is not printable on filament
- name: hair_height
  min: 0.3
  max: 1.2
  unit: mm
  note: proposed; needs to exceed one or two layer heights to trap air
- name: tip_diameter
  min: 0.25
  max: 0.8
  unit: mm
  note: proposed; below the nozzle width the features merge into a wall
- name: apparent_contact_angle
  min: null
  max: null
  unit: deg
  note: the source reports only 'a large contact angle' and shows a high meniscus
    in its figure; no numeric value, so the template should measure it
- name: skin_footprint
  min: 30
  max: 90
  unit: mm
  note: 'proposed: an over-moulded band on the pad flank where slurry builds'
references:
- doi: 10.1016/j.jdsr.2023.10.005
  arxiv: null
  title: 'From biomimetics to smart materials and 3D technology: Applications in orthodontic
    bonding, debonding, and appliance design or fabrication'
  year: 2023
  resolved: true
tags:
- clean
- capture
- conform
confidence: 0.2
status: verified
restricted: false
notes: 'Included as the anti-adhesion member of the adhesion class: the useful engineering
  content for a cleaning gripper is a face that releases wet debris instead of holding
  it. Sources are thin: I read 09.txt in full to the 20,000-character cut and the
  lotus passage is two sentences in the self-cleaning section (dense hair network,
  high contact angle, reduced wetting, proposed for brackets and elastomers), with
  its figure described but not visible to me. No print of a lotus surface appears
  in the seed hits, so both evidence lists are empty and every dimension is a proposal.
  Confidence 0.2 is honest: FDM layer steps of 0.1-0.3 mm and 0.4 mm walls can make
  a coarse re-entrant field that sheds slurry somewhat, but they cannot reach the
  superhydrophobic regime, and real performance would come from a cast or coated skin
  made in a printed mould. Overlap: none in the library (no anti-fouling brick exists);
  it is the negative space of the gecko cast-skin card and shares its mould-making
  route.'
provenance:
  query: gecko adhesive 3D printed mould
  seed: s118
  source: s2
  worker: s118
  batch: 1
---

# Lotus-leaf micro-hair self-cleaning skin

Organism: Nelumbo nucifera (sacred lotus).

Structure. The upper cuticle carries a dense network of fine hairs/papillae, so a water drop rests on the tips of the field with air held underneath rather than spreading over the solid. The review describes it as a dense network of hairs producing a large contact angle, i.e. deliberately reduced wettability.

Function. Keeps the leaf dry and clean: water beads and rolls, picking up particulate and biofilm rather than letting it wet in and adhere, which in the review's application is the route to appliances that resist plaque build-up on adhesive margins.

Mechanism. The roughness multiplies the intrinsic hydrophobicity of the surface chemistry (a composite solid-air contact), so wetting costs energy and droplets stay mobile. For a tool it is the inverse of the adhesion bricks: a face that will not develop a wetted contact cannot pick up slurry or hold a cleaning medium, so debris releases on the next stroke instead of glazing the pad.

Scale: organism 100 to 300 mm; proposed brick 30 to 90 mm.

References:
- From biomimetics to smart materials and 3D technology: Applications in orthodontic bonding, debonding, and appliance design or fabrication (2023), doi:10.1016/j.jdsr.2023.10.005

Notes. Included as the anti-adhesion member of the adhesion class: the useful engineering content for a cleaning gripper is a face that releases wet debris instead of holding it. Sources are thin: I read 09.txt in full to the 20,000-character cut and the lotus passage is two sentences in the self-cleaning section (dense hair network, high contact angle, reduced wetting, proposed for brackets and elastomers), with its figure described but not visible to me. No print of a lotus surface appears in the seed hits, so both evidence lists are empty and every dimension is a proposal. Confidence 0.2 is honest: FDM layer steps of 0.1-0.3 mm and 0.4 mm walls can make a coarse re-entrant field that sheds slurry somewhat, but they cannot reach the superhydrophobic regime, and real performance would come from a cast or coated skin made in a printed mould. Overlap: none in the library (no anti-fouling brick exists); it is the negative space of the gecko cast-skin card and shares its mould-making route.
