---
id: blk_printed_hook_tab_catching_a_loop
name: Printed hook tab catching a loop
organism: 'None reported (engineered part: material-extrusion printed PLA straps with
  end hooks that capture an elastic loop)'
structure: A thin printed strap, one hook at each end, where a hook is an open throat
  that a compliant loop - an elastic cord or a nylon strand - is pushed into and then
  pulls against. Seven published designs of this part were printed solid in PLA, with
  web thicknesses from 0.4 to 4.0 mm and masses of 1 to 4 g.
function: It converts a pull on a soft loop into a captured tension path without clamping
  or knotting the loop, so a strap can be loaded and unhooked by hand. Read as a brick,
  it is how a fingertip catches a hanging loop, a brush handle, a cloth edge or a
  tether and pulls on it, then lets go by sliding the strand out of the throat.
mechanism: 'The seated loop loads the hook in bending, trying to straighten it, and
  the outcome is a stiffness match rather than a strength contest: thin sections survived
  the pull without breaking but let the loop slide off, while thicker sections held
  and transmitted more force to whatever the strap pulled on. Hook size set the magnitude
  of the transmitted force in the study''s own summary. So a capture hook needs a
  section stiff enough that the loop cannot open it at the working load, which for
  solid PLA at 10 N means web thickness well above the 0.4 mm designs.'
bio_scale_mm:
- 0.4
- 4.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence:
- seven styles of hook-ended tension band, PLA on a material-extrusion (fused deposition)
  printer, 0.2 mm layers, 100% fill, 40 mm/s, 220 C nozzle and 45 C bed, 3.0 mm filament,
  ten copies each, Su 2022
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook and strap web thickness
  min: 0.4
  max: 4.0
  unit: mm
  note: the full range across the seven published designs (1.0; 1.2-4.0; 1.0-2.0;
    1.4; 0.6-1.2; 0.4; 0.4-1.0 mm); the clearest single lever on hold-versus-slip
- name: hook throat depth
  min: null
  max: null
  unit: mm
  note: 'not recoverable: the cached full text stops part-way through the methods,
    so the per-group hook dimensions were not readable. Set it to seat the target
    loop with the strand clear of the hook root.'
- name: hook tip opening
  min: null
  max: null
  unit: mm
  note: not in the cached text; governs whether the loop can be pushed on by hand
    and pulled off under oblique load - the slip threshold the study observed
- name: print layer height
  min: 0.2
  max: 0.2
  unit: mm
  note: Su 2022; the setting that resolved these hook parts
- name: fill density
  min: 100
  max: 100
  unit: '%'
  note: Su 2022; printed solid because the comparison is section stiffness, not weight
- name: print speed
  min: 40
  max: 40
  unit: mm/s
  note: Su 2022
- name: hook material tensile modulus
  min: 3149
  max: 3149
  unit: MPa
  note: PLA value used in the study's finite element model, Poisson ratio 0.36; a
    PETG hook is close, a TPU hook is two to three orders softer and would simply
    open
- name: service axial load
  min: 10
  max: 10
  unit: N
  note: the load the authors applied along the strap to represent an elastic lanyard;
    their failure tests ran at 100 mm/min from a 0.1 kgf (~1 N) pre-load
references:
- doi: 10.3390/s22155897
  arxiv: null
  title: Evaluations of 3D-Printed Surgical Mask Tension Release Bands for Common
    COVID-19 Use with Biomechanics, Sensor Array System, and Finite Element Analysis
  year: 2022
  resolved: true
tags:
- capture
- lock
- grasp
confidence: 0.8
status: verified
restricted: false
notes: 'The only hook in this seed that someone actually printed by FDM and pulled
  to failure, so its value to the library is the print recipe plus the hold-versus-slip
  design rule, not the biology. OVERLAP: mechanically the same discrete-hook family
  as blk_burdock_burr_hook_on_a_fibre_loop, but at one big hook instead of a field,
  and loaded in gross bending instead of capstan slip; it duplicates the cleat function
  of blk_ratcheting_tether_cleat_for_pretension (a cord cleat in the palm) and is
  a coarser, single-strand sibling of pad_microspine. SCALES: bio_scale_mm [0.4,4.0]
  is deliberately the source''s stated web-thickness range because the cached text
  gives no hook length or throat dimension; it is not an organism measurement. print_scale_mm
  [25,90] is PROPOSED: a tab long enough to bridge a fingertip segment and stiff enough
  in 1.5-3 mm PETG/PLA section to hold 10 N. EVIDENCE LIMITS: the file caches only
  the first ~20k characters (methods), so all per-group breaking strength, elongation,
  stiffness and facial-pressure results are missing; the thick-holds / thin-slips
  conclusion is quoted from the abstract, and the ''size of the band hook affected
  the external force'' statement is likewise abstract wording without the underlying
  numbers. The designs themselves are public model files, which helps a template but
  gives no geometry here. Relevance caveat: nothing in the paper was tested on cloth
  or foam, and its 10 N case is a strap on a head, so the force level is a starting
  point, not a grasp specification.'
provenance:
  query: 3D printed hook and loop fastener
  seed: o014
  source: s2
  worker: o014
  batch: 2
---

# Printed hook tab catching a loop

Organism: None reported (engineered part: material-extrusion printed PLA straps with end hooks that capture an elastic loop).

Structure. A thin printed strap, one hook at each end, where a hook is an open throat that a compliant loop - an elastic cord or a nylon strand - is pushed into and then pulls against. Seven published designs of this part were printed solid in PLA, with web thicknesses from 0.4 to 4.0 mm and masses of 1 to 4 g.

Function. It converts a pull on a soft loop into a captured tension path without clamping or knotting the loop, so a strap can be loaded and unhooked by hand. Read as a brick, it is how a fingertip catches a hanging loop, a brush handle, a cloth edge or a tether and pulls on it, then lets go by sliding the strand out of the throat.

Mechanism. The seated loop loads the hook in bending, trying to straighten it, and the outcome is a stiffness match rather than a strength contest: thin sections survived the pull without breaking but let the loop slide off, while thicker sections held and transmitted more force to whatever the strap pulled on. Hook size set the magnitude of the transmitted force in the study's own summary. So a capture hook needs a section stiff enough that the loop cannot open it at the working load, which for solid PLA at 10 N means web thickness well above the 0.4 mm designs.

Scale: organism 0.4 to 4 mm; proposed brick 25 to 90 mm.

FDM evidence:
- seven styles of hook-ended tension band, PLA on a material-extrusion (fused deposition) printer, 0.2 mm layers, 100% fill, 40 mm/s, 220 C nozzle and 45 C bed, 3.0 mm filament, ten copies each, Su 2022

References:
- Evaluations of 3D-Printed Surgical Mask Tension Release Bands for Common COVID-19 Use with Biomechanics, Sensor Array System, and Finite Element Analysis (2022), doi:10.3390/s22155897

Notes. The only hook in this seed that someone actually printed by FDM and pulled to failure, so its value to the library is the print recipe plus the hold-versus-slip design rule, not the biology. OVERLAP: mechanically the same discrete-hook family as blk_burdock_burr_hook_on_a_fibre_loop, but at one big hook instead of a field, and loaded in gross bending instead of capstan slip; it duplicates the cleat function of blk_ratcheting_tether_cleat_for_pretension (a cord cleat in the palm) and is a coarser, single-strand sibling of pad_microspine. SCALES: bio_scale_mm [0.4,4.0] is deliberately the source's stated web-thickness range because the cached text gives no hook length or throat dimension; it is not an organism measurement. print_scale_mm [25,90] is PROPOSED: a tab long enough to bridge a fingertip segment and stiff enough in 1.5-3 mm PETG/PLA section to hold 10 N. EVIDENCE LIMITS: the file caches only the first ~20k characters (methods), so all per-group breaking strength, elongation, stiffness and facial-pressure results are missing; the thick-holds / thin-slips conclusion is quoted from the abstract, and the 'size of the band hook affected the external force' statement is likewise abstract wording without the underlying numbers. The designs themselves are public model files, which helps a template but gives no geometry here. Relevance caveat: nothing in the paper was tested on cloth or foam, and its 10 N case is a strap on a head, so the force level is a starting point, not a grasp specification.
