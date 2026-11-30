---
id: blk_contact_area_limited_skin_friction
name: Contact-area-limited skin friction
organism: Homo sapiens and other Primates (fingertip pads sliding on dry acrylic sheet)
structure: A rubbery pad - skin over compliant pulp - whose surface is either flat
  or carries the ridge-and-furrow pattern; the pattern removes about a third of the
  area that would otherwise touch a smooth sheet.
function: 'It sets which pad face to print: a broad unconstrained soft face wins on
  smooth hard targets, and ridges only pay for themselves where they interlock with
  a rough target or where their furrows must carry water away.'
mechanism: Fingertip friction did not scale with normal load as a hard solid would;
  it scaled with the simultaneously measured contact area, so the coefficient of friction
  FELL at higher normal forces and was HIGHER when the finger lay flatter against
  a wider sheet. Rising shear stress with pressure points to an interfacial biofilm
  rather than pure adhesion, and ridges cost a factor of about three in contact area
  against flat skin.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: contact-area fraction of a patterned face
  min: 0.33
  max: 1.0
  unit: fraction
  note: 'source: ridges reduce contact area by a factor of one third against flat
    skin; 1.0 is a flat face'
- name: normal load
  min: 0.5
  max: 20
  unit: N
  note: source swept from a gentle touch to a load that squashed the whole pad
- name: pad conformity (finger angle to sheet)
  min: 0
  max: 90
  unit: deg
  note: 'source: friction rose as the finger was held flatter against a wider sheet,
    i.e. larger contact area'
- name: counterface width
  min: 10
  max: 60
  unit: mm
  note: source varied acrylic sheet width to separate force from contact area; wider
    contact gave higher friction
- name: sliding speed
  min: 1
  max: 10
  unit: mm/s
  note: 1 mm/s is the in-vivo reciprocating test speed; upper value proposed for wipe
    strokes
- name: achieved coefficient of friction
  min: 0.3
  max: 1.1
  unit: '-'
  note: 'source: measured range along finger phalanges, varying with age, gender and
    skin structure'
- name: friction gradient along the finger
  min: 0
  max: 1
  unit: '-'
  note: 'source: distal phalanges of index and middle gave the highest COF, so place
    the high-friction face on the distal segment'
references:
- doi: 10.1242/jeb.028977
  arxiv: null
  title: Fingerprints are unlikely to increase the friction of primate fingerpads
  year: 2009
  resolved: true
- doi: 10.1242/jeb.033977
  arxiv: null
  title: FINGERPRINTS DON'T INCREASE FRICTION
  year: 2009
  resolved: true
- doi: 10.1088/1757-899x/997/1/012007
  arxiv: null
  title: Evaluation of friction behaviour on human finger skin considering precision
    grip task
  year: 2020
  resolved: true
tags:
- adhere
- grasp
- conform
- wipe
- clean
confidence: 0.85
status: verified
restricted: false
notes: 'CONSTRAINT CARD, and it cuts against the first card: the same ridges that
  drain water trade away real contact area, so a printed wet-grip pad should keep
  one continuous unbroken soft land across the middle of the face and put the channels
  near the edges (which is also where the Park group found the siphoning furrows sit).
  This is the design rule that resolves the apparent contradiction between the PNAS
  moisture story and the Ennos negative result, and it belongs with blk_primate_fingertip_rubber_contact_pad,
  blk_infill_graded_tpu_friction_face and blk_auxetic_rib_conforming_contact_liner
  rather than being a new tip brick by itself. The 10.1242/jeb.033977 entry is a news
  write-up of the same experiment by Knight, not a primary study - included because
  its abstract was in the hits and it records the load-dependence observation; the
  Warman and Ennos paper is the one to cite in the promoted brick. Cârlescu adds the
  only gripper-scale numbers in the whole seed (COF 0.3 to 1.1 at 1 and 2 N, 1 mm/s
  reciprocating steel contact) plus the result that the distal phalanx dominates grip
  force, which supports putting the patterned face on the fingertip segment rather
  than along the finger. No print evidence in any of the three sources.'
provenance:
  query: fingerprint ridges friction wet grip
  seed: g023
  source: openalex
  worker: g023
  batch: 3
---

# Contact-area-limited skin friction

Organism: Homo sapiens and other Primates (fingertip pads sliding on dry acrylic sheet).

Structure. A rubbery pad - skin over compliant pulp - whose surface is either flat or carries the ridge-and-furrow pattern; the pattern removes about a third of the area that would otherwise touch a smooth sheet.

Function. It sets which pad face to print: a broad unconstrained soft face wins on smooth hard targets, and ridges only pay for themselves where they interlock with a rough target or where their furrows must carry water away.

Mechanism. Fingertip friction did not scale with normal load as a hard solid would; it scaled with the simultaneously measured contact area, so the coefficient of friction FELL at higher normal forces and was HIGHER when the finger lay flatter against a wider sheet. Rising shear stress with pressure points to an interfacial biofilm rather than pure adhesion, and ridges cost a factor of about three in contact area against flat skin.

Scale: organism 10 to 25 mm; proposed brick 20 to 45 mm.

References:
- Fingerprints are unlikely to increase the friction of primate fingerpads (2009), doi:10.1242/jeb.028977
- FINGERPRINTS DON'T INCREASE FRICTION (2009), doi:10.1242/jeb.033977
- Evaluation of friction behaviour on human finger skin considering precision grip task (2020), doi:10.1088/1757-899x/997/1/012007

Notes. CONSTRAINT CARD, and it cuts against the first card: the same ridges that drain water trade away real contact area, so a printed wet-grip pad should keep one continuous unbroken soft land across the middle of the face and put the channels near the edges (which is also where the Park group found the siphoning furrows sit). This is the design rule that resolves the apparent contradiction between the PNAS moisture story and the Ennos negative result, and it belongs with blk_primate_fingertip_rubber_contact_pad, blk_infill_graded_tpu_friction_face and blk_auxetic_rib_conforming_contact_liner rather than being a new tip brick by itself. The 10.1242/jeb.033977 entry is a news write-up of the same experiment by Knight, not a primary study - included because its abstract was in the hits and it records the load-dependence observation; the Warman and Ennos paper is the one to cite in the promoted brick. Cârlescu adds the only gripper-scale numbers in the whole seed (COF 0.3 to 1.1 at 1 and 2 N, 1 mm/s reciprocating steel contact) plus the result that the distal phalanx dominates grip force, which supports putting the patterned face on the fingertip segment rather than along the finger. No print evidence in any of the three sources.
