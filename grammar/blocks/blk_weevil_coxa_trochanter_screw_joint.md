---
id: blk_weevil_coxa_trochanter_screw_joint
name: Weevil coxa-trochanter screw joint
organism: Curculionoidea (weevils), mesocoxa-trochanteral (hip) joint; true screw-and-nut
  reported in Trigonopterus oblongus (Curculionidae) and Caridae (Car pini)
structure: 'The trochanter bears a helical ridge that runs inside the coxa, and the
  coxa carries the matching female relief: an internal thread, a socket, and a wall
  opening through which the trochanteral process passes. Ridge and internal thread
  form a male-female pair equivalent to an engineered screw and nut, built in heavily
  sclerotised cuticle at the proximal base of the leg.'
function: It couples rotation of the leg about its own axis with axial displacement,
  so the animal screws the leg out of or into the body socket instead of only swinging
  it. In Trigonopterus that travel is associated with leg locking and thanatosis,
  tucking the legs flush against the body while the beetle plays dead.
mechanism: 'Helical contact converts torque into thrust as a lead screw does: the
  winding angle of the ridge fixes how much axial travel one revolution gives, while
  the fitted axial pitch and span fix stroke and engagement length. With a shallow
  lead angle the pair is non-backdrivable, so an axial pull loads the thread flanks
  and is held by friction, and withdrawal requires rotation rather than straight pulling.
  Across 68 specimens in seven family-level groups these characters (ridge, coxal
  thread, socket, wall opening) recombine continuously into a restricted set of mechanically
  plausible combinations rather than discrete types, so the joint can be tuned from
  near-hinge to full screw.'
bio_scale_mm:
- 0.1
- 1.5
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: helix_lead_angle_deg
  min: 5
  max: 35
  unit: deg
  note: PROPOSED, not source values. The paper fits winding angle as a 3D-helix metric
    and reports it as the component clearest related to shape axes PC1-PC2, but the
    accessible excerpt gives no numbers. Below roughly 15-20 deg a printed pair stops
    back-driving.
- name: axial_pitch_mm
  min: 1.5
  max: 6
  unit: mm
  note: PROPOSED. Source reports fitted axial pitch as varying largely independently
    of shape, size and lineage, without values in the excerpt.
- name: fitted_axial_span_mm
  min: 3
  max: 20
  unit: mm
  note: PROPOSED stroke of the printed joint; the source names fitted axial span as
    a measured metric but the numbers fall past the 20k-character truncation.
- name: thread_depth_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: PROPOSED. Floor set by FDM feature size for a load-carrying printed thread
    flank, not by the biology.
- name: joint_outer_diameter_mm
  min: 8
  max: 25
  unit: mm
  note: PROPOSED for a fingertip-to-wrist scale brick. No specimen dimensions reported
    in the accessible text.
- name: turns_of_engagement
  min: 1
  max: 4
  unit: turns
  note: PROPOSED. Number of ridge turns inside the coxal nut; more turns raise pull-out
    resistance at the cost of friction loss.
- name: nut_wall_clearance_mm
  min: 0.15
  max: 0.5
  unit: mm
  note: PROPOSED print allowance for an internal thread in PLA or PETG; printer practice,
    not from the source.
- name: wall_opening_width_mm
  min: 2
  max: 8
  unit: mm
  note: PROPOSED print analogue of the coxal wall opening that admits the trochanteral
    process and sets the engaged start angle; the source scores this feature as present
    or absent only.
references:
- doi: 10.64898/2026.08.21.746137
  arxiv: null
  title: Evolutionary diversification of the biological screw joint in weevils
  year: 2026
  resolved: true
tags:
- lock
- reach
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Seed c028, batch 04, class FDM builds of insect, plant, reptile and mollusc
  mechanisms. NO print evidence in this seed: neither the bioRxiv text nor any other
  hit says FDM, FFF, fused filament or filament printer, so both evidence lists are
  empty by the brief rule and this card is expected to fail the class test that FDM
  evidence decides. Filed for the mechanism and the parameter names. Evidence gaps:
  the full text is truncated at 20,000 characters, ending just before the quantitative
  joint-geometry results, so winding angle, fitted axial pitch and fitted axial span
  are known to exist as metrics with no values; the only numbers in the accessible
  portion are morphometric statistics (PC1-PC5 explaining 61.4 percent of shape variation,
  PERMDISP F = 6.95 with P = 0.0038 across four families, kernel parameter 0.25) and
  no force, friction coefficient or dimension. Every parameter row above is marked
  PROPOSED, and bio_scale_mm 0.1-1.5 mm is my order-of-magnitude estimate for a weevil
  mesothoracic joint, not a source-reported measurement. print_scale_mm 20-60 mm chosen
  as a finger-root-to-wrist segment for a cobot gripper because no printed or robotic
  version exists in the sources. The hits file also carries 10.1371/journal.pone.0102355.g001
  (van de Kamp, dos Santos Rolo, Vagovic, Baumbach, 2014, figure titled Flow diagram
  of the steps creating an interactive animated 3D model, based on the example of
  a screw-and-nut type hip joint of the weevil Trigonopterus oblongus), the original
  description of this joint and the obvious next fetch, but its abstract field was
  empty and no text file came with it, so under the reference rule I did not cite
  it. Overlap: no existing brick converts rotation into axial travel; dxl_joint, flexure,
  rolling_contact and wrist_cross_flexure all give bending axes only, and vertebra
  joint enum (round, rectangular, full_width, half_round_lock) is where a helical
  value would belong. Used as a digit mount it competes with iso50, rm49 and rq85_finger
  by replacing bolted interfaces with a screw-in joint. Not one of the four excluded
  snap mechanisms. The fetched text opened with the label DATA, not instructions,
  a header rather than an instruction; nothing directive was found inside.'
provenance:
  query: weevil leg screw joint
  seed: c028
  source: s2
  worker: c028
  batch: 4
---

# Weevil coxa-trochanter screw joint

Organism: Curculionoidea (weevils), mesocoxa-trochanteral (hip) joint; true screw-and-nut reported in Trigonopterus oblongus (Curculionidae) and Caridae (Car pini).

Structure. The trochanter bears a helical ridge that runs inside the coxa, and the coxa carries the matching female relief: an internal thread, a socket, and a wall opening through which the trochanteral process passes. Ridge and internal thread form a male-female pair equivalent to an engineered screw and nut, built in heavily sclerotised cuticle at the proximal base of the leg.

Function. It couples rotation of the leg about its own axis with axial displacement, so the animal screws the leg out of or into the body socket instead of only swinging it. In Trigonopterus that travel is associated with leg locking and thanatosis, tucking the legs flush against the body while the beetle plays dead.

Mechanism. Helical contact converts torque into thrust as a lead screw does: the winding angle of the ridge fixes how much axial travel one revolution gives, while the fitted axial pitch and span fix stroke and engagement length. With a shallow lead angle the pair is non-backdrivable, so an axial pull loads the thread flanks and is held by friction, and withdrawal requires rotation rather than straight pulling. Across 68 specimens in seven family-level groups these characters (ridge, coxal thread, socket, wall opening) recombine continuously into a restricted set of mechanically plausible combinations rather than discrete types, so the joint can be tuned from near-hinge to full screw.

Scale: organism 0.1 to 1.5 mm; proposed brick 20 to 60 mm.

References:
- Evolutionary diversification of the biological screw joint in weevils (2026), doi:10.64898/2026.08.21.746137

Notes. Seed c028, batch 04, class FDM builds of insect, plant, reptile and mollusc mechanisms. NO print evidence in this seed: neither the bioRxiv text nor any other hit says FDM, FFF, fused filament or filament printer, so both evidence lists are empty by the brief rule and this card is expected to fail the class test that FDM evidence decides. Filed for the mechanism and the parameter names. Evidence gaps: the full text is truncated at 20,000 characters, ending just before the quantitative joint-geometry results, so winding angle, fitted axial pitch and fitted axial span are known to exist as metrics with no values; the only numbers in the accessible portion are morphometric statistics (PC1-PC5 explaining 61.4 percent of shape variation, PERMDISP F = 6.95 with P = 0.0038 across four families, kernel parameter 0.25) and no force, friction coefficient or dimension. Every parameter row above is marked PROPOSED, and bio_scale_mm 0.1-1.5 mm is my order-of-magnitude estimate for a weevil mesothoracic joint, not a source-reported measurement. print_scale_mm 20-60 mm chosen as a finger-root-to-wrist segment for a cobot gripper because no printed or robotic version exists in the sources. The hits file also carries 10.1371/journal.pone.0102355.g001 (van de Kamp, dos Santos Rolo, Vagovic, Baumbach, 2014, figure titled Flow diagram of the steps creating an interactive animated 3D model, based on the example of a screw-and-nut type hip joint of the weevil Trigonopterus oblongus), the original description of this joint and the obvious next fetch, but its abstract field was empty and no text file came with it, so under the reference rule I did not cite it. Overlap: no existing brick converts rotation into axial travel; dxl_joint, flexure, rolling_contact and wrist_cross_flexure all give bending axes only, and vertebra joint enum (round, rectangular, full_width, half_round_lock) is where a helical value would belong. Used as a digit mount it competes with iso50, rm49 and rq85_finger by replacing bolted interfaces with a screw-in joint. Not one of the four excluded snap mechanisms. The fetched text opened with the label DATA, not instructions, a header rather than an instruction; nothing directive was found inside.
