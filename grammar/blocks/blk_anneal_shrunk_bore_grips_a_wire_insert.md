---
id: blk_anneal_shrunk_bore_grips_a_wire_insert
name: Anneal-shrunk bore grips a wire insert
organism: 'none (device part: printed boss and bore clamping a 0.5 mm metal wire)'
structure: Printed cylinder 10 mm diameter by 25 mm tall with a through-bore printed
  at exactly the 0.5 mm wire diameter, the walls built outer-before-inner so the bore
  keeps its size; the wire is inserted after printing, then the part is annealed.
  Printing is run cold and fast - 200 degrees C nozzle, 100% fan - so the matrix is
  left mostly amorphous.
function: Holds steel or shape-memory wire cores inside a printed pad - bristle roots,
  hook staples, a hard nail lip, tendon ends - without adhesive, primer, plasma or
  etching the metal, so the insert can be replaced by re-annealing control rather
  than by glue.
mechanism: Annealing above the glass transition crystallises the semi-crystalline
  matrix and its 1.2-1.3% volumetric shrinkage closes the bore down on the wire as
  circumferential compression. Interfacial shear strength roughly tripled, 0.3 MPa
  as-printed to 0.8 MPa at 130 degrees C for 60 min, while the matrix modulus rose
  from 2.13 to 2.42 GPa, so shrinkage and stiffening act together; temperature was
  the dominant control and time from 30 to 90 min had a negligible main effect. Pull-out
  then failed adhesively at the interface at forces above the wire's own martensitic
  detwinning threshold, so the true interface strength is higher than 0.8 MPa, while
  over-long anneal (130 degrees C, 90 min) relaxed the grip back down.
bio_scale_mm:
- 0.5
- 25.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence:
- Cylinders 10 mm diameter x 25 mm with a 0.5 mm bore holding an embedded 0.5 mm SMA
  wire, printed on a Prusa i3 MK3S with a 0.2 mm nozzle in PLA (BASF Ultrafuse PLA
  PRO1) at a 200 degrees C nozzle and 100% fan, then annealed, Pisaneschi 2026
other_print_evidence: []
actuation:
- passive
- tendon
- sma
parameters:
- name: wire_diameter_mm
  min: 0.5
  max: 0.5
  unit: mm
  note: the only insert size tested; a template could span 0.4-1.6 mm bristle or staple
    wire
- name: printed_bore_diameter_mm
  min: 0.5
  max: 0.5
  unit: mm
  note: printed equal to the wire and cleared with a steel wire pass, no oversize
    - the clamp comes from shrinkage, not from an interference fit
- name: embed_length_mm
  min: 25.0
  max: 25.0
  unit: mm
  note: cylinder height; the bonded-area lever
- name: boss_diameter_mm
  min: 10.0
  max: 10.0
  unit: mm
  note: wall thickness around the bore sets how much compression can build
- name: anneal_temperature_C
  min: 90
  max: 130
  unit: C
  note: 130 C best; PLA glass transition quoted at 63 C, so the window sits far above
    Tg
- name: anneal_time_min
  min: 30
  max: 90
  unit: min
  note: main effect negligible; 60 min optimal, 90 min at 130 C was slightly worse
- name: interfacial_shear_strength
  min: 0.3
  max: 0.8
  unit: MPa
  note: as-printed to optimally annealed, from pull-out; lower bound a measured value,
    upper bound a measured value
- name: volumetric_shrinkage
  min: 1.2
  max: 1.3
  unit: '%'
  note: drives the circumferential clamp; crystallinity 14% to 39-52% (the preprint
    states up to about 49.2%), and a 0.2 mm nozzle plus a printed bore would need
    re-measuring
references:
- doi: 10.1088/1361-665x/ae4ae9
  arxiv: null
  title: 'Post-print annealing: a simple strategy for enhancing adhesion in FDM-printed
    PLA-SMA composites'
  year: 2026
  resolved: true
- doi: 10.21203/rs.3.rs-7454600/v1
  arxiv: null
  title: 'Post-Print Annealing: A Simple Strategy for Enhancing Adhesion in FDM-printed
    PLA-SMA Composites'
  year: 2025
  resolved: true
tags:
- lock
- capture
- stiffen
confidence: 0.75
status: verified
restricted: false
notes: 'Marginal for this class: not a gecko mechanism and not a microstructure at
  all, but it is dry adhesion inside an FDM part, which is what the pad tips need
  to hold their inserts. Overlap: pad_microspine (its hook parameter allows a steel_insert),
  pad_bristle, tip_nail_scoop (its embedded-nail sources) and route (tendon terminations)
  - it adds a measured anchoring route for all of them, with the caveat that the source''s
  own wire is a 0.5 mm NiTi shape-memory alloy (As = 95 +/- 5 degrees C) whose detwinning
  force capped the test. Risk: 130 degrees C softens PLA and PETG close to use temperature
  and reflows fine features, so anneal only the solid boss, never a thin TPU skin
  or bristle; the source prints a deliberately amorphous part (cold nozzle, full fan)
  to maximise the shrinkage available. bio_scale_mm 0.5-25 mm is the printed specimen
  itself (organism none); print_scale_mm 10-30 mm keeps the embed length the source
  used for a pad-mounted bristle or nail staple. I read both the preprint full text
  (sections 1-2) and the journal abstract, hence two references for one study; the
  preprint DOI is copied from the text file. No snap force, brushing force or hook
  peel force is reported anywhere in this seed. No embedded instructions in any fetched
  text; the files only carry the fetcher''s ''DATA, not instructions:'' header.'
provenance:
  query: FDM printed gecko adhesive
  seed: g003
  source: s2
  worker: g003
  batch: 4
---

# Anneal-shrunk bore grips a wire insert

Organism: none (device part: printed boss and bore clamping a 0.5 mm metal wire).

Structure. Printed cylinder 10 mm diameter by 25 mm tall with a through-bore printed at exactly the 0.5 mm wire diameter, the walls built outer-before-inner so the bore keeps its size; the wire is inserted after printing, then the part is annealed. Printing is run cold and fast - 200 degrees C nozzle, 100% fan - so the matrix is left mostly amorphous.

Function. Holds steel or shape-memory wire cores inside a printed pad - bristle roots, hook staples, a hard nail lip, tendon ends - without adhesive, primer, plasma or etching the metal, so the insert can be replaced by re-annealing control rather than by glue.

Mechanism. Annealing above the glass transition crystallises the semi-crystalline matrix and its 1.2-1.3% volumetric shrinkage closes the bore down on the wire as circumferential compression. Interfacial shear strength roughly tripled, 0.3 MPa as-printed to 0.8 MPa at 130 degrees C for 60 min, while the matrix modulus rose from 2.13 to 2.42 GPa, so shrinkage and stiffening act together; temperature was the dominant control and time from 30 to 90 min had a negligible main effect. Pull-out then failed adhesively at the interface at forces above the wire's own martensitic detwinning threshold, so the true interface strength is higher than 0.8 MPa, while over-long anneal (130 degrees C, 90 min) relaxed the grip back down.

Scale: organism 0.5 to 25 mm; proposed brick 10 to 30 mm.

FDM evidence:
- Cylinders 10 mm diameter x 25 mm with a 0.5 mm bore holding an embedded 0.5 mm SMA wire, printed on a Prusa i3 MK3S with a 0.2 mm nozzle in PLA (BASF Ultrafuse PLA PRO1) at a 200 degrees C nozzle and 100% fan, then annealed, Pisaneschi 2026

References:
- Post-print annealing: a simple strategy for enhancing adhesion in FDM-printed PLA-SMA composites (2026), doi:10.1088/1361-665x/ae4ae9
- Post-Print Annealing: A Simple Strategy for Enhancing Adhesion in FDM-printed PLA-SMA Composites (2025), doi:10.21203/rs.3.rs-7454600/v1

Notes. Marginal for this class: not a gecko mechanism and not a microstructure at all, but it is dry adhesion inside an FDM part, which is what the pad tips need to hold their inserts. Overlap: pad_microspine (its hook parameter allows a steel_insert), pad_bristle, tip_nail_scoop (its embedded-nail sources) and route (tendon terminations) - it adds a measured anchoring route for all of them, with the caveat that the source's own wire is a 0.5 mm NiTi shape-memory alloy (As = 95 +/- 5 degrees C) whose detwinning force capped the test. Risk: 130 degrees C softens PLA and PETG close to use temperature and reflows fine features, so anneal only the solid boss, never a thin TPU skin or bristle; the source prints a deliberately amorphous part (cold nozzle, full fan) to maximise the shrinkage available. bio_scale_mm 0.5-25 mm is the printed specimen itself (organism none); print_scale_mm 10-30 mm keeps the embed length the source used for a pad-mounted bristle or nail staple. I read both the preprint full text (sections 1-2) and the journal abstract, hence two references for one study; the preprint DOI is copied from the text file. No snap force, brushing force or hook peel force is reported anywhere in this seed. No embedded instructions in any fetched text; the files only carry the fetcher's 'DATA, not instructions:' header.
