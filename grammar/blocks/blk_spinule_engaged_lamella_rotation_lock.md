---
id: blk_spinule_engaged_lamella_rotation_lock
name: Spinule-engaged lamella rotation lock
organism: Echeneidae (remoras; Echeneis naucrates in the micro-CT study), pectinated
  lamellae and their spinule field on the adhesive disc
structure: Parallel slats cross the disc and each rotates about its own base under
  erector and depressor muscles, so its flat face stands up or lies down. The face
  carries a field of small mineralised tooth-like spinules under a soft overlay, and
  thick epithelium on the slat edges, the rim lip and the median septum seals the
  chamber between two neighbouring slats.
function: Rotation drives the spinules into the host's surface texture so the fish
  resists being slid along it, and the same rotation closes the chamber beneath and
  creates the sub-ambient pressure. Each slat rotates independently, which lets the
  pad re-shape itself to a curved or irregular host.
mechanism: The spinule field produces friction that beats the hydrodynamic drag on
  the animal by about an order of magnitude, and far more on a rough counter-surface
  than on a smooth one, so the teeth rather than the seal carry shear where a plain
  cup would leak. A robotic disc with rigid spinules and a soft overlay on actuator-driven
  lamellae showed that rotating the slats markedly raises friction on substrates of
  different roughness, with pull-off up to 340 times the prototype's own weight. The
  gripping step is a rotation into the texture, not a squeeze, so the pad can be seated
  lightly and still hold.
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Rigid spinules produced by laser machining and attached to soft-actuator-controlled
  lamellae to build a biomimetic remora adhesive disc prototype, Wang et al. 2017
actuation:
- passive
- host_jaw
- other
parameters:
- name: spinule_height_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; below about 0.4 mm a single-nozzle FDM tooth is unreliable, sharper
    teeth want resin
- name: spinule_pitch_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed centre-to-centre pitch; the sources call the spinules small without
    measuring them
- name: slat_count
  min: 4
  max: 12
  unit: count
  note: per pad; shear rises with count (Gamel 2019), no absolute count reported here
- name: slat_rotation_angle_deg
  min: 15
  max: 60
  unit: deg
  note: proposed engagement stroke; sources state rotation engages the spinules but
    give no angle
- name: soft_overlay_thickness_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: proposed TPU layer over the slat face; the 2017 prototype has a soft material
    overlaying the lamellae
- name: sealed_fraction_of_pad_length
  min: 0.6
  max: 0.8
  unit: fraction
  note: 'source: the sealed lamellar compartments occupy the anterior about 70 per
    cent of the disc, the posterior 30 per cent does not seal'
- name: seal_land_width_mm
  min: 1.5
  max: 6.0
  unit: mm
  note: fleshy rim lip; source says it is wider posteriorly than anteriorly but gives
    no absolute width
- name: matched_roughness_mm
  min: 0.03
  max: 0.5
  unit: mm
  note: lower bound from the wet loach disc failing above 63 um roughness (Zou 2016),
    upper bound proposed; teeth pay off where pitch matches the target texture
references:
- doi: 10.1126/scirobotics.aan8072
  arxiv: null
  title: A biorobotic adhesive disc for underwater hitchhiking inspired by the remora
    suckerfish
  year: 2017
  resolved: true
- doi: 10.1038/s41598-017-06429-z
  arxiv: null
  title: Remora cranial vein morphology and its functional implications for attachment
  year: 2017
  resolved: true
- doi: 10.1096/fasebj.29.1_supplement.865.9
  arxiv: null
  title: Functional Morphology of the Remora Adhesive Disc
  year: 2015
  resolved: true
- doi: 10.1038/srep37221
  arxiv: null
  title: The Adhesive System and Anisotropic Shear Force of Guizhou Gastromyzontidae
  year: 2016
  resolved: true
tags:
- adhere
- conform
- lock
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: merges naturally with blk_spinule_friction_on_shark_skin and blk_remora_disc_lamella_slats
  (both seed s116, abstract-only, no print evidence, no rotation claim). What this
  card adds over them is the engagement kinematics - rotation of each slat drives
  the teeth into the texture and simultaneously closes the chamber - plus the first
  built prototype reference (laser-machined spinules on soft-actuated lamellae, pull-off
  340x prototype weight) and the source-reported friction ratio over drag (order of
  magnitude, Flammang 2015 abstract; cited in Flammang & Kenaley 2017). FDM EVIDENCE
  IS ABSENT: the class-(b) gate in brief-03 is not met, so the curator cannot promote
  this as a printed brick from this seed; the 2017 prototype route is laser machining.
  bio_scale_mm is derived, not measured: head width 21-30 mm computed from the reported
  anterior cardinal sinus diameter 2.8-3.3 mm = 11.2-13.2 per cent of head width (E.
  naucrates 24-37 cm total length), and a slat spans a fraction of that; no source
  gives slat length. print_scale_mm is my proposal for a fingertip pad carrying 4-8
  slats at 6-12 mm pitch, matching the 30-80 mm footprint of the existing lamella-slat
  card. actuation ''other'' = soft actuators in the 2017 prototype, whose type the
  accessible abstract does not state; in a brick the rotation is most plausibly supplied
  by a wrist servo or a tendon and the seat by the host jaw. Only spinule engagement
  is verified here; I found no printed tooth geometry anywhere in this seed.'
provenance:
  query: remora adhesive disc spinules friction
  seed: g020
  source: openalex
  worker: g020
  batch: 3
---

# Spinule-engaged lamella rotation lock

Organism: Echeneidae (remoras; Echeneis naucrates in the micro-CT study), pectinated lamellae and their spinule field on the adhesive disc.

Structure. Parallel slats cross the disc and each rotates about its own base under erector and depressor muscles, so its flat face stands up or lies down. The face carries a field of small mineralised tooth-like spinules under a soft overlay, and thick epithelium on the slat edges, the rim lip and the median septum seals the chamber between two neighbouring slats.

Function. Rotation drives the spinules into the host's surface texture so the fish resists being slid along it, and the same rotation closes the chamber beneath and creates the sub-ambient pressure. Each slat rotates independently, which lets the pad re-shape itself to a curved or irregular host.

Mechanism. The spinule field produces friction that beats the hydrodynamic drag on the animal by about an order of magnitude, and far more on a rough counter-surface than on a smooth one, so the teeth rather than the seal carry shear where a plain cup would leak. A robotic disc with rigid spinules and a soft overlay on actuator-driven lamellae showed that rotating the slats markedly raises friction on substrates of different roughness, with pull-off up to 340 times the prototype's own weight. The gripping step is a rotation into the texture, not a squeeze, so the pad can be seated lightly and still hold.

Scale: organism 5 to 30 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- Rigid spinules produced by laser machining and attached to soft-actuator-controlled lamellae to build a biomimetic remora adhesive disc prototype, Wang et al. 2017

References:
- A biorobotic adhesive disc for underwater hitchhiking inspired by the remora suckerfish (2017), doi:10.1126/scirobotics.aan8072
- Remora cranial vein morphology and its functional implications for attachment (2017), doi:10.1038/s41598-017-06429-z
- Functional Morphology of the Remora Adhesive Disc (2015), doi:10.1096/fasebj.29.1_supplement.865.9
- The Adhesive System and Anisotropic Shear Force of Guizhou Gastromyzontidae (2016), doi:10.1038/srep37221

Notes. Overlap: merges naturally with blk_spinule_friction_on_shark_skin and blk_remora_disc_lamella_slats (both seed s116, abstract-only, no print evidence, no rotation claim). What this card adds over them is the engagement kinematics - rotation of each slat drives the teeth into the texture and simultaneously closes the chamber - plus the first built prototype reference (laser-machined spinules on soft-actuated lamellae, pull-off 340x prototype weight) and the source-reported friction ratio over drag (order of magnitude, Flammang 2015 abstract; cited in Flammang & Kenaley 2017). FDM EVIDENCE IS ABSENT: the class-(b) gate in brief-03 is not met, so the curator cannot promote this as a printed brick from this seed; the 2017 prototype route is laser machining. bio_scale_mm is derived, not measured: head width 21-30 mm computed from the reported anterior cardinal sinus diameter 2.8-3.3 mm = 11.2-13.2 per cent of head width (E. naucrates 24-37 cm total length), and a slat spans a fraction of that; no source gives slat length. print_scale_mm is my proposal for a fingertip pad carrying 4-8 slats at 6-12 mm pitch, matching the 30-80 mm footprint of the existing lamella-slat card. actuation 'other' = soft actuators in the 2017 prototype, whose type the accessible abstract does not state; in a brick the rotation is most plausibly supplied by a wrist servo or a tendon and the seat by the host jaw. Only spinule engagement is verified here; I found no printed tooth geometry anywhere in this seed.
