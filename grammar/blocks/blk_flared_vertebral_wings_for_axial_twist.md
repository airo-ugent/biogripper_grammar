---
id: blk_flared_vertebral_wings_for_axial_twist
name: Flared vertebral wings for axial twist
organism: 'Prehensile-tailed New World monkeys (Atelidae: Ateles, Alouatta, Lagothrix;
  and Cebus)'
structure: Each caudal vertebra is measured at two stations, the midbone and the proximal
  end, and in the tail-using species the proximal end is the wider of the two because
  the transverse processes flare sideways from it. Those paired bony wings are the
  attachment ground for the lateral caudal muscle.
function: The tail works as a fifth limb that must turn as well as bend while it coils
  a branch or reaches round an object. German reads the extra proximal width as a
  longer lever for M. caudalis lateralis and therefore as the greater rotational ability
  of prehensile tails.
mechanism: A wing that protrudes sideways moves the tendon's line of action away from
  the vertebral axis, so the same tendon force yields more torque about that axis.
  Because the flare sits at the proximal end of a short bone, the torque is delivered
  straight across the joint just distal to it, while the separately widened midbone
  carries the bending moment. Stacking such wings along a chain distributes roll and
  yaw over many joints, so the tip can be twisted to present a grip or pad face without
  any dedicated rotary joint.
bio_scale_mm:
- 3.0
- 40.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: wing_protrusion_over_shaft_radius
  min: 0.6
  max: 2.0
  unit: ratio
  note: how far the flange reaches past the shaft; German reports only that prehensile
    forms are wider at the proximal end, so the value is proposed
- name: proximal_width_to_midbone_width
  min: 0.8
  max: 1.6
  unit: ratio
  note: German's two discriminant stations; both separate prehensile from non-prehensile
    tails, their ratio is not reported
- name: segment_length_mm
  min: 10
  max: 40
  unit: mm
  note: printed link carrying one wing pair
- name: shaft_diameter_mm
  min: 6
  max: 26
  unit: mm
  note: printed; keeps a winged link inside a fingertip envelope
- name: wing_pairs_per_segment
  min: 1
  max: 2
  unit: count
  note: one pair biases roll, a second dorsal/ventral pair adds yaw steering
- name: wing_angular_pitch_deg
  min: 0
  max: 120
  unit: deg
  note: proposed; sets how a single tendon split between roll torque and lateral-bend
    torque
- name: roll_range_per_joint_deg
  min: 15
  max: 60
  unit: deg
  note: proposed; the biological claim is only greater rotational ability, no angle
    is measured
- name: tendon_anchor_bore_diameter_mm
  min: 1.6
  max: 4.0
  unit: mm
  note: proposed for 1-3 mm cord or a printed eyelet on a 0.4 mm nozzle
references:
- doi: 10.1002/ajpa.1330580414
  arxiv: null
  title: The functional morphology of caudal vertebrae in new world monkeys
  year: 1982
  resolved: true
- doi: 10.1002/jmor.1052240308
  arxiv: null
  title: Comparative and functional myology of the prehensile tail in new world monkeys
  year: 1995
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'German 1982 is the paper Francis suggested; the Crossref title search returned
  it as hit 1 and this seed carried no text_file, so I had the abstract only and every
  quantity here is relative (wider midbone, wider proximal end), never a millimetre
  value. bio_scale_mm [3, 40] is my estimate for one caudal vertebra including its
  processes across the study''s taxa, from marmoset-size platyrrhines up to spider
  and howler monkeys; it is not a source measurement. Lemelin 1995 is added because
  its abstract names the lateral and flexor caudal muscle masses that pull on these
  wings. print_scale_mm 12-45 mm = one winged link, chosen so a 2-4 link group fits
  a fingertip or wrist brick. Both evidence lists are empty because no source printed
  or robotised this; the plain print argument is a rigid PETG or PLA link with its
  wing pair in the same part and a thin TPU hinge web between links, with wings no
  thinner than 3 mm at the neck so they do not peel off under tendon load. OVERLAP:
  the pending batch-01 card blk_caudal_transverse_process_lever_tuning (seed s001,
  from Luger 2021 and Organ 2017) is the same anatomy argued from a multibody muscle-force
  model; this card contributes the German discriminant, which no batch-01 card cites
  yet. Also overlaps the pending blk_graded_prehensile_tail_vertebral_chain (s005)
  and the existing bricks route (tendon anchors) and vertebra; the curator may merge
  these into one winged-segment family. Doubt: rotational ability is German''s inference
  from lever geometry, not a measured range of motion, so the roll degree of freedom
  is a hypothesis for a coupon test. No instruction appeared in any fetched text.'
provenance:
  query: The functional morphology of caudal vertebrae in New World monkeys
  seed: h01
  source: crossref
  worker: h01
  batch: 1
---

# Flared vertebral wings for axial twist

Organism: Prehensile-tailed New World monkeys (Atelidae: Ateles, Alouatta, Lagothrix; and Cebus).

Structure. Each caudal vertebra is measured at two stations, the midbone and the proximal end, and in the tail-using species the proximal end is the wider of the two because the transverse processes flare sideways from it. Those paired bony wings are the attachment ground for the lateral caudal muscle.

Function. The tail works as a fifth limb that must turn as well as bend while it coils a branch or reaches round an object. German reads the extra proximal width as a longer lever for M. caudalis lateralis and therefore as the greater rotational ability of prehensile tails.

Mechanism. A wing that protrudes sideways moves the tendon's line of action away from the vertebral axis, so the same tendon force yields more torque about that axis. Because the flare sits at the proximal end of a short bone, the torque is delivered straight across the joint just distal to it, while the separately widened midbone carries the bending moment. Stacking such wings along a chain distributes roll and yaw over many joints, so the tip can be twisted to present a grip or pad face without any dedicated rotary joint.

Scale: organism 3 to 40 mm; proposed brick 12 to 45 mm.

References:
- The functional morphology of caudal vertebrae in new world monkeys (1982), doi:10.1002/ajpa.1330580414
- Comparative and functional myology of the prehensile tail in new world monkeys (1995), doi:10.1002/jmor.1052240308

Notes. German 1982 is the paper Francis suggested; the Crossref title search returned it as hit 1 and this seed carried no text_file, so I had the abstract only and every quantity here is relative (wider midbone, wider proximal end), never a millimetre value. bio_scale_mm [3, 40] is my estimate for one caudal vertebra including its processes across the study's taxa, from marmoset-size platyrrhines up to spider and howler monkeys; it is not a source measurement. Lemelin 1995 is added because its abstract names the lateral and flexor caudal muscle masses that pull on these wings. print_scale_mm 12-45 mm = one winged link, chosen so a 2-4 link group fits a fingertip or wrist brick. Both evidence lists are empty because no source printed or robotised this; the plain print argument is a rigid PETG or PLA link with its wing pair in the same part and a thin TPU hinge web between links, with wings no thinner than 3 mm at the neck so they do not peel off under tendon load. OVERLAP: the pending batch-01 card blk_caudal_transverse_process_lever_tuning (seed s001, from Luger 2021 and Organ 2017) is the same anatomy argued from a multibody muscle-force model; this card contributes the German discriminant, which no batch-01 card cites yet. Also overlaps the pending blk_graded_prehensile_tail_vertebral_chain (s005) and the existing bricks route (tendon anchors) and vertebra; the curator may merge these into one winged-segment family. Doubt: rotational ability is German's inference from lever geometry, not a measured range of motion, so the roll degree of freedom is a hypothesis for a coupon test. No instruction appeared in any fetched text.
