---
id: blk_hard_margin_on_soft_mandible_blade
name: Hard margin on soft mandible blade
organism: Formica cunicularia (ant); comparative mandible material grading from Klunk
  2023 and Oecophylla/Cataglyphis/Camponotus/Tetraponera
structure: 'One cuticular tool with its hardness spread unevenly on purpose: a toothed
  masticatory margin along the working edge, a thinner and softer triangular blade
  behind it, and hardened cuticle at the two head articulations. Energy-dispersive
  X-ray shows copper and zinc concentrated in the same order.'
function: 'It lets the same versatile tool bite, crush, dig and carry without either
  shattering or going limp: the tough margin takes contact and wear, while the softer
  blade behind it is relieved of stress.'
mechanism: Nanoindentation put hardness and Young's modulus highest at the masticatory
  margin, then at the dorsal and ventral articulations, lowest at the blade, with
  Cu and Zn following the same ranking. When those per-region moduli were put into
  finite-element models instead of one homogeneous modulus, stresses concentrated
  in the stiff zones and the softer blade carried relatively lower stress. The design
  rule for a wiper brick is that the stiff phase should follow the contact line and
  the bearing zones, and the compliant phase should fill everything else, so one print
  grips cloth on a hard lip while a soft body conforms to a curved surface.
bio_scale_mm:
- 0.5
- 1.5
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: material_zones_in_one_part
  min: 3
  max: 4
  unit: count
  note: margin, blade, dorsal and ventral articulation, each assigned its own modulus
    in the FEA
- name: stiffness_rank_order
  min: 1
  max: 3
  unit: rank
  note: hardness and Young modulus rank margin (1) then articulations (2) then blade
    (3); Cu and Zn content follows the same order (Formica cunicularia)
- name: contact_length_fraction_of_margin
  min: 0.1
  max: 1.0
  unit: fraction
  note: 'Klunk 2023 Sci Rep ran whole-margin and apical-tooth-only bites: most species
    showed no relevant stress difference, but Holcoponera striatula and Lenomyrmex
    foveolatus spread high stress further on the tip alone, i.e. a short grip lip
    is usually but not always as good as a long one'
- name: stiff_lip_thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: PROPOSED print value, no cuticle thickness in the fetched text; two or three
    perimeters of PETG or PLA, or 100 percent infill TPU
- name: soft_backing_thickness
  min: 2.0
  max: 6.0
  unit: mm
  note: 'PROPOSED print value: TPU behind the stiff lip so the pad conforms to a curved
    surface while the edge holds the cloth'
- name: loading_case
  min: null
  max: null
  unit: '-'
  note: strike (fast) and pressure (sustained) bite were separate FEA cases with different
    stress maps; a wipe cycle contains both, so grade for the pressure case where
    the blade itself is loaded
references:
- doi: 10.1101/2023.09.20.558673
  arxiv: null
  title: 'Mechanical and elemental characterization of ant mandibles: consequences
    for bite mechanics'
  year: 2023
  resolved: true
- doi: 10.1038/s41598-023-43944-8
  arxiv: null
  title: Simulated biomechanical performance of morphologically disparate ant mandibles
    under bite loading
  year: 2023
  resolved: true
- doi: 10.1098/rsif.2021.0318
  arxiv: null
  title: 'Mandibular morphology, task specialization and bite mechanics in Pheidole
    ants (Hymenoptera: Formicidae)'
  year: 2021
  resolved: true
tags:
- wipe
- scrape
- grasp
- conform
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: heavy. Repeats the family of ''Functionally graded hard-soft printed
  finger'', ''Graded mineral shell on tooth cusp'', ''Self-sharpening differential-wear
  mandible tip'', ''Dual-mode graded-stiffness pinch tip'' and ''Infill-graded TPU
  friction face''. What it adds is a load-carrying (not cutting) jaw measured by nanoindentation
  with a four-region modulus map and an explicit homogeneous-versus-heterogeneous
  FEA comparison, plus the tip-tooth-versus-full-margin contact-length result and
  the Pheidole major/minor result (majors better under pressure, minors better on
  strike, small shape changes giving large stress changes) as sweep axes for a template.
  bio_scale_mm 0.5-1.5 mm is an ESTIMATE for a worker mandible: neither mandible paper
  reports a length, only body length 5.0-7.6 mm for a comparably sized Atta worker
  in Moll 2013. print_scale_mm 20-45 mm is a fingertip pad on a cobot finger, proposed
  rather than copied from any source build. The 2023 bioRxiv is an unreviewed preprint
  and its epoxy-resin embedding is sample preparation, not a cast brick, so both evidence
  lists stay empty.'
provenance:
  query: ant mandible load carrying
  seed: m019
  source: openalex
  worker: m019
  batch: 3
---

# Hard margin on soft mandible blade

Organism: Formica cunicularia (ant); comparative mandible material grading from Klunk 2023 and Oecophylla/Cataglyphis/Camponotus/Tetraponera.

Structure. One cuticular tool with its hardness spread unevenly on purpose: a toothed masticatory margin along the working edge, a thinner and softer triangular blade behind it, and hardened cuticle at the two head articulations. Energy-dispersive X-ray shows copper and zinc concentrated in the same order.

Function. It lets the same versatile tool bite, crush, dig and carry without either shattering or going limp: the tough margin takes contact and wear, while the softer blade behind it is relieved of stress.

Mechanism. Nanoindentation put hardness and Young's modulus highest at the masticatory margin, then at the dorsal and ventral articulations, lowest at the blade, with Cu and Zn following the same ranking. When those per-region moduli were put into finite-element models instead of one homogeneous modulus, stresses concentrated in the stiff zones and the softer blade carried relatively lower stress. The design rule for a wiper brick is that the stiff phase should follow the contact line and the bearing zones, and the compliant phase should fill everything else, so one print grips cloth on a hard lip while a soft body conforms to a curved surface.

Scale: organism 0.5 to 1.5 mm; proposed brick 20 to 45 mm.

References:
- Mechanical and elemental characterization of ant mandibles: consequences for bite mechanics (2023), doi:10.1101/2023.09.20.558673
- Simulated biomechanical performance of morphologically disparate ant mandibles under bite loading (2023), doi:10.1038/s41598-023-43944-8
- Mandibular morphology, task specialization and bite mechanics in Pheidole ants (Hymenoptera: Formicidae) (2021), doi:10.1098/rsif.2021.0318

Notes. Overlap: heavy. Repeats the family of 'Functionally graded hard-soft printed finger', 'Graded mineral shell on tooth cusp', 'Self-sharpening differential-wear mandible tip', 'Dual-mode graded-stiffness pinch tip' and 'Infill-graded TPU friction face'. What it adds is a load-carrying (not cutting) jaw measured by nanoindentation with a four-region modulus map and an explicit homogeneous-versus-heterogeneous FEA comparison, plus the tip-tooth-versus-full-margin contact-length result and the Pheidole major/minor result (majors better under pressure, minors better on strike, small shape changes giving large stress changes) as sweep axes for a template. bio_scale_mm 0.5-1.5 mm is an ESTIMATE for a worker mandible: neither mandible paper reports a length, only body length 5.0-7.6 mm for a comparably sized Atta worker in Moll 2013. print_scale_mm 20-45 mm is a fingertip pad on a cobot finger, proposed rather than copied from any source build. The 2023 bioRxiv is an unreviewed preprint and its epoxy-resin embedding is sample preparation, not a cast brick, so both evidence lists stay empty.
