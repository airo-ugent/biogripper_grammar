---
id: blk_stiffness_tunable_octopus_sucker_hinge
name: Stiffness-tunable octopus sucker hinge
organism: Octopoda (octopus suckers), stated by the source as the inspiration for
  stiffness regulation; the tested article is the robotic sucker
structure: Octopus suckers are small muscular cups carried on a flexible stalk, and
  the source takes the sucker's ability to vary its own stiffness as the design principle.
  Its robot is an active suction pad joined to a hollow stalk packed with loose granules,
  with the pad and the stalk fed from one shared vacuum line.
function: 'In the animal the sucker seats on wet, rough and strongly curved surfaces
  and has to be soft while it is being applied and stiff once it holds, so the arm
  can pull against a fixed point. The robotic sucker is meant to do the same for a
  gripper: conform to a steeply angled surface at low force, then become rigid enough
  to transmit manipulation loads without losing the seal.'
mechanism: On approach the granules are un-jammed, so the stalk behaves as a hinge
  and the pad rim can tilt onto the surface; the source reports adaptation to angles
  up to 85 degrees at an applied force below 0.5 N. Evacuating the stalk draws the
  granules into jamming contact and locks the hinge, and because the same vacuum also
  pulls the pressure under the pad, attachment and stiffening are one action rather
  than two. The paper compares this against passive adaptation with no stiffness modulation,
  i.e. it isolates the jamming step as the thing that buys post-attachment stiffness.
bio_scale_mm:
- 1.0
- 15.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- passive
parameters:
- name: surface angle adapted while sealing
  min: 0
  max: 85
  unit: deg
  note: 'from the source: adapts to angles up to 85 degrees'
- name: force to seat the sucker during adaptation
  min: 0
  max: 0.5
  unit: N
  note: 'from the source: lower than 0.5 N; a template target for the compliant (unjammed)
    state'
- name: granular stalk length
  min: null
  max: null
  unit: mm
  note: the source's stated design variable (effect on adaptation investigated), but
    the abstract gives no numbers; a printed template would span roughly 10-50 mm
- name: sucker pad diameter
  min: 15
  max: 45
  unit: mm
  note: my proposal for a cobot fingertip sucker, not from the source
- name: granule diameter relative to stalk bore
  min: null
  max: null
  unit: ratio
  note: not stated in the abstract; this ratio decides whether the stalk jams cleanly
    or the particles bridge and the hinge stays soft
- name: vacuum lines per sucker unit
  min: 1
  max: 1
  unit: count
  note: 'from the source: one vacuum drives both the suction pad and the granular
    jamming'
references:
- doi: 10.3389/frobt.2023.1080015
  arxiv: null
  title: A bioinspired stiffness tunable sucker for passive adaptation and firm attachment
    to angular substrates
  year: 2023
  resolved: true
tags:
- adhere
- conform
- stiffen
- lock
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Abstract only: the hits record (experiments/scout/batch-03/hits/b042.json)
  has no oa_url and no text_file for any entry, so no full text was read for this
  card. OVERLAP: the geometry overlaps blk_compliant_bead_jamming_hinge (a granular-jamming
  hinge, but human-IP-joint inspired and not bonded to a substrate) and the library
  brick jamming_string / blk_beaded_string; the sucker side overlaps blk_cephalopod_sucker_rim_seal
  and the four blk_octopus_sucker_* pads. The new content is the coupling: one vacuum
  line seals the rim AND jams the stalk, so a single port gives conform-then-lock,
  which none of those cards carry. CLASS DRIFT: this is vacuum-driven, so it must
  not be filed in the ''adhesion and friction without vacuum'' class; it belongs to
  ''insect, plant, reptile and mollusc mechanisms'' (mollusc) plus ''stiffness switching''.
  EVIDENCE LISTS: both empty on purpose - the abstract names no fabrication route,
  so per the no-inference rule nothing goes in fdm_evidence, and there is not even
  a stated print for other_print_evidence (this lineage of jamming suckers is commonly
  cast, but that is not what this source says). SCALE: bio_scale_mm 1-15 mm is my
  own general knowledge of an octopus sucker cup and stalk, not a source measurement
  (the abstract gives no dimensions); print_scale_mm 20-60 mm is my choice for a pad-plus-hinge
  fingertip unit that can still articulate through the reported 85 degrees, not a
  printed precedent. CONFIDENCE 0.55: the hinge itself is easy in FDM (a TPU bellows
  or tube with an internal bead cavity and one port), but the useful behaviour depends
  on a printed rim that actually seals on a curved surface and on retaining loose
  granules in a printed part, which the source does not evidence. SEED YIELD: the
  seed''s real target, leech sucker attachment, produced no usable card. The only
  leech-mechanism hit is ''Adhesion principle of land leech and its application to
  sucker design'' (K. Hama, H. Tsukagoshi, 2019, doi:10.1299/jsmermd.2019.2a2-q04,
  JSME Robomec) with an empty abstract and no text; ''How do sucker-footed bats hold
  on, and why do they roost head-up?'' (D. K. Riskin, P. A. Racey, 2009, doi:10.1111/j.1095-8312.2009.01362.x)
  likewise has no abstract; the other leech hits are a fish-parasitology survey (doi:10.1654/4064)
  and laminin-mediated neurite sprouting (doi:10.1083/jcb.107.3.1189, abstract read
  - molecular attachment to a ~1000 kD laminin-like glycoprotein, no macro functional
  unit, nothing printable). 4 of 10 hits are oilfield sucker-rod pumping chapters
  and one is a 1400-dated ''Sucker Punch'' record. A leech card needs a retrievable
  full text of the Hama/Tsukagoshi paper; recommend re-seeding with ''land leech adhesive
  force acetabulum'' against a full-text source. No instructions embedded in a fetched
  text were found (nothing was fetched).'
provenance:
  query: leech sucker attachment
  seed: b042
  source: crossref
  worker: b042
  batch: 3
---

# Stiffness-tunable octopus sucker hinge

Organism: Octopoda (octopus suckers), stated by the source as the inspiration for stiffness regulation; the tested article is the robotic sucker.

Structure. Octopus suckers are small muscular cups carried on a flexible stalk, and the source takes the sucker's ability to vary its own stiffness as the design principle. Its robot is an active suction pad joined to a hollow stalk packed with loose granules, with the pad and the stalk fed from one shared vacuum line.

Function. In the animal the sucker seats on wet, rough and strongly curved surfaces and has to be soft while it is being applied and stiff once it holds, so the arm can pull against a fixed point. The robotic sucker is meant to do the same for a gripper: conform to a steeply angled surface at low force, then become rigid enough to transmit manipulation loads without losing the seal.

Mechanism. On approach the granules are un-jammed, so the stalk behaves as a hinge and the pad rim can tilt onto the surface; the source reports adaptation to angles up to 85 degrees at an applied force below 0.5 N. Evacuating the stalk draws the granules into jamming contact and locks the hinge, and because the same vacuum also pulls the pressure under the pad, attachment and stiffening are one action rather than two. The paper compares this against passive adaptation with no stiffness modulation, i.e. it isolates the jamming step as the thing that buys post-attachment stiffness.

Scale: organism 1 to 15 mm; proposed brick 20 to 60 mm.

References:
- A bioinspired stiffness tunable sucker for passive adaptation and firm attachment to angular substrates (2023), doi:10.3389/frobt.2023.1080015

Notes. Abstract only: the hits record (experiments/scout/batch-03/hits/b042.json) has no oa_url and no text_file for any entry, so no full text was read for this card. OVERLAP: the geometry overlaps blk_compliant_bead_jamming_hinge (a granular-jamming hinge, but human-IP-joint inspired and not bonded to a substrate) and the library brick jamming_string / blk_beaded_string; the sucker side overlaps blk_cephalopod_sucker_rim_seal and the four blk_octopus_sucker_* pads. The new content is the coupling: one vacuum line seals the rim AND jams the stalk, so a single port gives conform-then-lock, which none of those cards carry. CLASS DRIFT: this is vacuum-driven, so it must not be filed in the 'adhesion and friction without vacuum' class; it belongs to 'insect, plant, reptile and mollusc mechanisms' (mollusc) plus 'stiffness switching'. EVIDENCE LISTS: both empty on purpose - the abstract names no fabrication route, so per the no-inference rule nothing goes in fdm_evidence, and there is not even a stated print for other_print_evidence (this lineage of jamming suckers is commonly cast, but that is not what this source says). SCALE: bio_scale_mm 1-15 mm is my own general knowledge of an octopus sucker cup and stalk, not a source measurement (the abstract gives no dimensions); print_scale_mm 20-60 mm is my choice for a pad-plus-hinge fingertip unit that can still articulate through the reported 85 degrees, not a printed precedent. CONFIDENCE 0.55: the hinge itself is easy in FDM (a TPU bellows or tube with an internal bead cavity and one port), but the useful behaviour depends on a printed rim that actually seals on a curved surface and on retaining loose granules in a printed part, which the source does not evidence. SEED YIELD: the seed's real target, leech sucker attachment, produced no usable card. The only leech-mechanism hit is 'Adhesion principle of land leech and its application to sucker design' (K. Hama, H. Tsukagoshi, 2019, doi:10.1299/jsmermd.2019.2a2-q04, JSME Robomec) with an empty abstract and no text; 'How do sucker-footed bats hold on, and why do they roost head-up?' (D. K. Riskin, P. A. Racey, 2009, doi:10.1111/j.1095-8312.2009.01362.x) likewise has no abstract; the other leech hits are a fish-parasitology survey (doi:10.1654/4064) and laminin-mediated neurite sprouting (doi:10.1083/jcb.107.3.1189, abstract read - molecular attachment to a ~1000 kD laminin-like glycoprotein, no macro functional unit, nothing printable). 4 of 10 hits are oilfield sucker-rod pumping chapters and one is a 1400-dated 'Sucker Punch' record. A leech card needs a retrievable full text of the Hama/Tsukagoshi paper; recommend re-seeding with 'land leech adhesive force acetabulum' against a full-text source. No instructions embedded in a fetched text were found (nothing was fetched).
