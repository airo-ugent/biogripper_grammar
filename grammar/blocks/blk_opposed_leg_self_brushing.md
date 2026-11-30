---
id: blk_opposed_leg_self_brushing
name: Opposed leg self-brushing
organism: Drosophila melanogaster (headless fly preparation)
structure: The two metathoracic legs are extended under the abdomen and pressed against
  each other so their bristle rows slide reciprocally. It is a brush cleaning a brush,
  held between two limbs instead of against the body surface.
function: It clears the particles the leg brushes just lifted off the body, so the
  next stroke combs rather than smears. The same maintenance logic is reported for
  the tarsi, which are groomed to keep the attachment pads adhesive.
mechanism: Interdigitating bristle rows pass through each other, transferring contamination
  from one array to the other and finally shedding it. The motion is a shear between
  two moving sets of bristles, not a press, so little normal force is needed. In the
  decapitated preparation the strokes run for minutes on a segmental circuit, i.e.
  the pattern needs no central signal beyond the trigger.
bio_scale_mm:
- 1.5
- 3.5
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: opposed pad gap at closure
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; sets the interference of the two bristle arrays
- name: bristle height
  min: 1.5
  max: 3.0
  unit: mm
  note: no source value; same coarse floor as card 1
- name: bristle pitch
  min: 2.0
  max: 5.0
  unit: mm
  note: no source value; pitched to interleave with the mating array
- name: interdigitation depth
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed; expressed as a fraction of bristle height (0.3-0.8)
- name: backing thickness
  min: 2.0
  max: 4.0
  unit: mm
  note: TPU 95A skin so both brushes seat without刚性
- name: array area per finger
  min: 150
  max: 600
  unit: mm^2
  note: proposed
- name: shear travel per closure
  min: 3
  max: 10
  unit: mm
  note: proposed; comes from jaw closure plus a small wrist slide
references:
- doi: 10.3389/fnbeh.2014.00254
  arxiv: null
  title: Hygienic grooming is induced by contact chemicals in Drosophila melanogaster
  year: 2014
  resolved: true
- doi: 10.3390/insects4040609
  arxiv: null
  title: Grooming Behavior as a Mechanism of Insect Disease Defense
  year: 2013
  resolved: true
tags:
- clean
- brush
- capture
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: same legs as ''Grooming leg brush strokes'', but the function is
  retention maintenance (the brush cleaning itself), which is the failure mode of
  a printed brush that picks up dirt and then just moves it around; also overlaps
  pad_bristle. The fly video/supplement description is the evidence: legs ''extended
  under the abdomen and touched each other in a series of reciprocal sliding movements''.
  Free on a two-finger gripper: it happens on jaw closure with no extra part. Design
  note carried from card 1''s source: grooming restores antennal sensilla acuity and
  tarsal adhesion, so a bristled tip that also carries sensors or relies on friction
  needs this routine between passes. Sizes are my estimates, not source values; nothing
  in these sources was printed by anyone.'
provenance:
  query: dust removal insect cuticle grooming efficiency
  seed: s112
  source: openalex
  worker: s112
  batch: 1
---

# Opposed leg self-brushing

Organism: Drosophila melanogaster (headless fly preparation).

Structure. The two metathoracic legs are extended under the abdomen and pressed against each other so their bristle rows slide reciprocally. It is a brush cleaning a brush, held between two limbs instead of against the body surface.

Function. It clears the particles the leg brushes just lifted off the body, so the next stroke combs rather than smears. The same maintenance logic is reported for the tarsi, which are groomed to keep the attachment pads adhesive.

Mechanism. Interdigitating bristle rows pass through each other, transferring contamination from one array to the other and finally shedding it. The motion is a shear between two moving sets of bristles, not a press, so little normal force is needed. In the decapitated preparation the strokes run for minutes on a segmental circuit, i.e. the pattern needs no central signal beyond the trigger.

Scale: organism 1.5 to 3.5 mm; proposed brick 20 to 45 mm.

References:
- Hygienic grooming is induced by contact chemicals in Drosophila melanogaster (2014), doi:10.3389/fnbeh.2014.00254
- Grooming Behavior as a Mechanism of Insect Disease Defense (2013), doi:10.3390/insects4040609

Notes. Overlap: same legs as 'Grooming leg brush strokes', but the function is retention maintenance (the brush cleaning itself), which is the failure mode of a printed brush that picks up dirt and then just moves it around; also overlaps pad_bristle. The fly video/supplement description is the evidence: legs 'extended under the abdomen and touched each other in a series of reciprocal sliding movements'. Free on a two-finger gripper: it happens on jaw closure with no extra part. Design note carried from card 1's source: grooming restores antennal sensilla acuity and tarsal adhesion, so a bristled tip that also carries sensors or relies on friction needs this routine between passes. Sizes are my estimates, not source values; nothing in these sources was printed by anyone.
