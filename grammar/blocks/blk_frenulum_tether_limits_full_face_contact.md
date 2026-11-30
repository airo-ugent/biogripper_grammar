---
id: blk_frenulum_tether_limits_full_face_contact
name: Frenulum tether limits full-face contact
organism: Homo sapiens (infants and children with ankyloglossia; tongue-tie release
  cohorts n = 3182 awake and n = 355 under general anaesthesia)
structure: A mucosal tether, the lingual frenulum, binds the underside of the tongue
  to the floor of the mouth, shortening one face of an otherwise free hydrostat with
  no internal skeleton.
function: Before release, none of the awake cohort showed full-length palatal contact
  (0.0 percent); after the tether was divided, 99.5 percent did, and under anaesthesia
  100 percent of patients showed full-length palatal contact regardless of age or
  palatal morphology.
mechanism: 'The organ is an incompressible body, so a tether on one face pins it locally
  and the rest of the body cannot spread onto the opposing curved surface; release
  the tether and hydrostatic equilibrium puts the whole length against the palate
  with no muscular effort and across a range of counter-surface shapes. The design
  reading is an internal shortening strap: a printed wipe pad whose inner face carries
  a strand shorter than its outer skin is held flat, and once the strand is cut or
  paid out the pad springs into a curved, full-contact surface. A second, cheaper
  reading is a conforming pad whose mounting strap is deliberately the shortest line,
  so the pad''s contact arc is set by where that strap is clipped.'
bio_scale_mm:
- 15.0
- 70.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
- other
parameters:
- name: contact fraction after release
  min: 99.5
  max: 100
  unit: percent
  note: 'source: full-length palatal contact after release, 99.5 percent of the awake
    cohort and 100 percent of the anaesthetised cohort'
- name: contact fraction before release
  min: 0
  max: 0
  unit: percent
  note: 'source: no patient showed full-length palatal contact while tethered'
- name: strap prestrain (outer skin minus inner strand)
  min: 1
  max: 6
  unit: mm per 60 mm pad
  note: proposal; this is what sets the radius the pad curls to once released
- name: released contact radius
  min: 15
  max: 60
  unit: mm
  note: proposal covering concave cleaning targets (pipe bores, bowls, domed panels);
    the source measures contact presence, not curvature
- name: tether tabs per pad
  min: 1
  max: 3
  unit: count
  note: proposal; more tabs give a shorter flat run between contacts
references:
- doi: 10.3390/ijom52010009
  arxiv: null
  title: 'Changes in Tongue Resting Posture Following Pediatric Lingual Frenotomy:
    Evidence for the Tongue as a Muscular Hydrostat'
  year: 2026
  resolved: true
- doi: 10.3390/ijom52020011
  arxiv: null
  title: 'Correction: Sigal, A. Changes in Tongue Resting Posture Following Pediatric
    Lingual Frenotomy: Evidence for the Tongue as a Muscular Hydrostat'
  year: 2026
  resolved: true
tags:
- conform
- wipe
- clean
confidence: 0.5
status: parked
restricted: false
notes: 'Weakest evidence of the five cards and it is flagged as such: a single-centre
  retrospective chart review whose outcome is a binary clinical observation (''full-length
  palatal contact'', standardized observational technique), with no measured force,
  curvature, dimension or stiffness. Its real content for us is the principle, stated
  by the author as evidence for muscular-hydrostat behaviour: an unrestrained incompressible
  body finds full contact with the opposing curved surface by itself, and a short
  tether on one face is enough to prevent it. A published correction (doi:10.3390/ijom52020011,
  read in full here) replaces one unlocatable reference and fixes several reference-list
  errors; the author states the scientific conclusions are unaffected, and I found
  no change to the numbers quoted above. OVERLAP: blk_cat_paw_pad_tendon_tethered_compartments
  and blk_volar_plate_tethered_glide_stop both use a tether as a stop; blk_ratcheting_tether_cleat_for_pretension
  adjusts a tether instead of removing it; blk_tongue_hydrostat_imprint_pad and blk_origami_endoskeleton_backed_conforming_pad
  are the conforming-pad neighbours. This card''s distinct contribution is the one-shot
  release (a pad shipped or mounted flat that conforms when its strap is cut), which
  no existing brick carries. Scale honesty: no dimensions in either source, so bio_scale_mm
  [15, 70] is my estimate for the organ and print_scale_mm [40, 90] is a fingertip-pad
  footprint chosen to sit with the pad_* family; ''other'' in actuation means the
  one-shot cut or pay-out release. Nothing was printed by any source here, so both
  evidence lists are empty and this needs its own coupon test - print a pad with an
  embedded shorter PETG strand, release it on a mandrel, and photograph the contact
  arc.'
provenance:
  query: muscular hydrostat tongue shape change
  seed: z016
  source: s2
  worker: z016
  batch: 2
---

# Frenulum tether limits full-face contact

Organism: Homo sapiens (infants and children with ankyloglossia; tongue-tie release cohorts n = 3182 awake and n = 355 under general anaesthesia).

Structure. A mucosal tether, the lingual frenulum, binds the underside of the tongue to the floor of the mouth, shortening one face of an otherwise free hydrostat with no internal skeleton.

Function. Before release, none of the awake cohort showed full-length palatal contact (0.0 percent); after the tether was divided, 99.5 percent did, and under anaesthesia 100 percent of patients showed full-length palatal contact regardless of age or palatal morphology.

Mechanism. The organ is an incompressible body, so a tether on one face pins it locally and the rest of the body cannot spread onto the opposing curved surface; release the tether and hydrostatic equilibrium puts the whole length against the palate with no muscular effort and across a range of counter-surface shapes. The design reading is an internal shortening strap: a printed wipe pad whose inner face carries a strand shorter than its outer skin is held flat, and once the strand is cut or paid out the pad springs into a curved, full-contact surface. A second, cheaper reading is a conforming pad whose mounting strap is deliberately the shortest line, so the pad's contact arc is set by where that strap is clipped.

Scale: organism 15 to 70 mm; proposed brick 40 to 90 mm.

References:
- Changes in Tongue Resting Posture Following Pediatric Lingual Frenotomy: Evidence for the Tongue as a Muscular Hydrostat (2026), doi:10.3390/ijom52010009
- Correction: Sigal, A. Changes in Tongue Resting Posture Following Pediatric Lingual Frenotomy: Evidence for the Tongue as a Muscular Hydrostat (2026), doi:10.3390/ijom52020011

Notes. Weakest evidence of the five cards and it is flagged as such: a single-centre retrospective chart review whose outcome is a binary clinical observation ('full-length palatal contact', standardized observational technique), with no measured force, curvature, dimension or stiffness. Its real content for us is the principle, stated by the author as evidence for muscular-hydrostat behaviour: an unrestrained incompressible body finds full contact with the opposing curved surface by itself, and a short tether on one face is enough to prevent it. A published correction (doi:10.3390/ijom52020011, read in full here) replaces one unlocatable reference and fixes several reference-list errors; the author states the scientific conclusions are unaffected, and I found no change to the numbers quoted above. OVERLAP: blk_cat_paw_pad_tendon_tethered_compartments and blk_volar_plate_tethered_glide_stop both use a tether as a stop; blk_ratcheting_tether_cleat_for_pretension adjusts a tether instead of removing it; blk_tongue_hydrostat_imprint_pad and blk_origami_endoskeleton_backed_conforming_pad are the conforming-pad neighbours. This card's distinct contribution is the one-shot release (a pad shipped or mounted flat that conforms when its strap is cut), which no existing brick carries. Scale honesty: no dimensions in either source, so bio_scale_mm [15, 70] is my estimate for the organ and print_scale_mm [40, 90] is a fingertip-pad footprint chosen to sit with the pad_* family; 'other' in actuation means the one-shot cut or pay-out release. Nothing was printed by any source here, so both evidence lists are empty and this needs its own coupon test - print a pad with an embedded shorter PETG strand, release it on a mandrel, and photograph the contact arc.
