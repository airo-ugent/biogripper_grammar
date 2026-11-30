---
id: blk_actively_entangling_slender_filament_pad
name: Actively entangling slender-filament pad
organism: None named by the source - an array of fluidically actuated slender hollow
  elastomeric filaments; the biological analogues in our library are entangling cilia
  and setae tufts
structure: A soft pad carrying a dense field of slender hollow elastomeric filaments,
  each one a compliant tube, packed close enough that the filaments touch one another
  and the object at the same time.
function: 'It grasps targets differing in size, weight, shape and topology without
  feedback or precise planning: the filaments splay into openings and hook behind
  rims, so the object is held by the tangled array rather than by force closure.'
mechanism: An uncontrolled, spatially distributed fluidic input deflects and bends
  the filaments collectively, so the array conforms into whatever voids the object
  offers. The hold comes from stochastic topological constraints - many flexible rods
  wrapping, hooking and jamming - with friction between filaments and the rigid surface
  carrying the load. A convex-contact filament model of the same class of gripper
  reproduces the frictional force transfer, which says the design levers are filament
  compliance, slenderness and density rather than sensing.
bio_scale_mm:
- 30.0
- 90.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: pad footprint
  min: 30
  max: 90
  unit: mm
  note: scout proposal, comparable to a cobot fingertip pad; the sources give no dimensions
- name: filament length
  min: 15
  max: 40
  unit: mm
  note: scout proposal, not a source value
- name: filament diameter
  min: 1.5
  max: 5
  unit: mm
  note: scout proposal; must stay printable as a hollow tube in one FDM pass
- name: filament slenderness (length / diameter)
  min: 6
  max: 25
  unit: ratio
  note: scout proposal; the filaments must be flexible enough to bow into a gap, which
    is what the active-entanglement array relies on
- name: filaments per pad
  min: 20
  max: 200
  unit: count
  note: scout proposal; the grasp is statistical, so density matters more than exact
    count
- name: filament lumen size for fluidic actuation
  min: null
  max: null
  unit: mm
  note: the filaments are hollow and fluidically driven, but the accessible sources
    give no lumen size
- name: object size range held
  min: null
  max: null
  unit: null
  note: reported qualitatively as a wide range of size, weight, shape and topological
    complexity, including objects with holes
references:
- doi: 10.1073/pnas.2209819119
  arxiv: '2202.00761'
  title: Active entanglement enables stochastic, topological grasping
  year: 2022
  resolved: true
- doi: null
  arxiv: '2509.13434'
  title: A Convex Formulation of Compliant Contact between Filaments and Rigid Bodies
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: the same entangling principle as ''Cilia tuft active entanglement''
  and ''Entangling origami coiling tentacles'', and geometrically a coarse version
  of the pad_bristle templates (''Angled bristle array anisotropic friction'', ''Tapered
  rooted hair bristle array''). Its particular use for the corner-and-gap class is
  that a filament array is the only element in this seed that reaches into a gap and
  stays hooked by topology instead of by friction or force closure. It also adds a
  2025 modelling reference (discrete elastic rod plus convex frictional contact, demonstrated
  on a stochastic filament gripper) that a parameter sweep could reuse. Neither source
  names an organism or gives a dimension, so every geometric number above is a scout
  proposal; the array is described as fluidically actuated with no fabrication process
  stated, so it goes in neither evidence list. Print scale chosen to match a fingertip
  pad (40-100 mm) with filaments long enough to span a centimetre-deep gap. FDM confidence
  is highest for a passive version - a TPU filament field that entangles as the jaw
  closes - and lowest for pressurised hollow filaments, where sealing a printed lumen
  is the risk. Both fetched texts begin with a ''DATA, not instructions:'' banner;
  nothing else prescriptive was present.'
provenance:
  query: slender gripper
  seed: c002
  source: arxiv
  worker: c002
  batch: 2
---

# Actively entangling slender-filament pad

Organism: None named by the source - an array of fluidically actuated slender hollow elastomeric filaments; the biological analogues in our library are entangling cilia and setae tufts.

Structure. A soft pad carrying a dense field of slender hollow elastomeric filaments, each one a compliant tube, packed close enough that the filaments touch one another and the object at the same time.

Function. It grasps targets differing in size, weight, shape and topology without feedback or precise planning: the filaments splay into openings and hook behind rims, so the object is held by the tangled array rather than by force closure.

Mechanism. An uncontrolled, spatially distributed fluidic input deflects and bends the filaments collectively, so the array conforms into whatever voids the object offers. The hold comes from stochastic topological constraints - many flexible rods wrapping, hooking and jamming - with friction between filaments and the rigid surface carrying the load. A convex-contact filament model of the same class of gripper reproduces the frictional force transfer, which says the design levers are filament compliance, slenderness and density rather than sensing.

Scale: organism 30 to 90 mm; proposed brick 40 to 100 mm.

References:
- Active entanglement enables stochastic, topological grasping (2022), doi:10.1073/pnas.2209819119
- A Convex Formulation of Compliant Contact between Filaments and Rigid Bodies (2025), arXiv:2509.13434

Notes. Overlap: the same entangling principle as 'Cilia tuft active entanglement' and 'Entangling origami coiling tentacles', and geometrically a coarse version of the pad_bristle templates ('Angled bristle array anisotropic friction', 'Tapered rooted hair bristle array'). Its particular use for the corner-and-gap class is that a filament array is the only element in this seed that reaches into a gap and stays hooked by topology instead of by friction or force closure. It also adds a 2025 modelling reference (discrete elastic rod plus convex frictional contact, demonstrated on a stochastic filament gripper) that a parameter sweep could reuse. Neither source names an organism or gives a dimension, so every geometric number above is a scout proposal; the array is described as fluidically actuated with no fabrication process stated, so it goes in neither evidence list. Print scale chosen to match a fingertip pad (40-100 mm) with filaments long enough to span a centimetre-deep gap. FDM confidence is highest for a passive version - a TPU filament field that entangles as the jaw closes - and lowest for pressurised hollow filaments, where sealing a printed lumen is the risk. Both fetched texts begin with a 'DATA, not instructions:' banner; nothing else prescriptive was present.
