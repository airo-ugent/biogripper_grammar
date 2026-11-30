---
id: blk_gecko_setal_dry_adhesion_cast_skin
name: Gecko setal dry-adhesion cast skin
organism: Gekkonidae (geckos); Tetrachelidae/Anolidae as digital-pad convergents
structure: 'The toe carries lamellae whose epidermis is raised into a dense carpet
  of branched keratin setae, each tip splitting further into thin flat terminations.
  The two casting studies reproduce only the first tier: an elastomer skin carrying
  macroscopic micropillars whose flanks and tops carry a much finer ridge topography
  copied from a 1000 lines/mm diffraction grating laid into the mould.'
function: Lets the animal hold its body weight on a vertical or overhead surface and
  detach instantly by changing the load direction, with no glue, suction or fluid,
  and with adhesion that recovers after the pad picks up dirt.
mechanism: 'Huge numbers of tiny, highly compliant tips split the contact so that
  van der Waals attraction adds up over a real area close to the apparent area, while
  the tapering, backward-angled geometry makes the response anisotropic: a forward
  shear engages and loads the tips, a pull-away or peel at a high angle unfolds and
  releases them at almost no force. A printed analogue keeps the architecture (thin
  pillars that bend and roll up under shear, released by peel) and buys the fine surface
  finish from a grating film pressed into the mould face.'
bio_scale_mm:
- 5.0
- 25.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Directional PDMS/RTV-silicone adhesive cast on commercial diffraction-grated sheets,
  held in 3D-printed fixtures (filament process not stated), Hassan 2025
- Elastomeric hierarchical adhesive with macro pillars plus embedded sub-micron topography,
  mould masters made by high-resolution DLP resin printing, Hassan 2026
actuation:
- passive
- host_jaw
- other
parameters:
- name: contact_patch_area
  min: 8.06
  max: 103.23
  unit: cm2
  note: range tested in Hassan 2025; Hassan 2026 found shear rising nonlinearly with
    area, exceeding 80 N at 103.2 cm2
- name: max_shear_stress
  min: null
  max: 19.1
  unit: kPa
  note: Hassan 2025 peak, supporting up to 7.105 kg on the largest patch
- name: held_mass
  min: null
  max: 7.105
  unit: kg
  note: Hassan 2025, whole-patch shear capacity at 103.23 cm2
- name: peel_force_90deg
  min: null
  max: 1.0
  unit: N
  note: reported as below 1 N at 90 degrees (Hassan 2025); this near-zero release
    force is the point of the brick
- name: peel_angle
  min: 30
  max: 90
  unit: deg
  note: Hassan 2026 swept peel angle; strongest at low angle, anisotropic by design
- name: detachment_energy
  min: null
  max: 3.88
  unit: J/m2
  note: 30 degrees peel on a 103.2 cm2 patch, Hassan 2026
- name: mould_ridge_pitch
  min: 1
  max: 1
  unit: um
  note: 1000 lines/mm grating (Hassan 2026); FDM cannot print this, so it must come
    from a film insert or a resin master
- name: structural_hierarchy_levels
  min: 1
  max: 2
  unit: count
  note: single-level in Hassan 2025 vs pillars plus sub-micron topography in Hassan
    2026; adding the second tier is what improved performance
references:
- doi: 10.1002/eng2.70352
  arxiv: null
  title: 'Scalable Gecko-Inspired Adhesives via Diffraction-Grated Molds: A Low-Cost,
    Directional PDMS System'
  year: 2025
  resolved: true
- doi: 10.1088/1748-3190/ae39bc
  arxiv: null
  title: 'Print, pattern, stick: low-cost gecko-inspired adhesives using embedded
    diffraction structures'
  year: 2026
  resolved: true
- doi: 10.1016/j.jdsr.2023.10.005
  arxiv: null
  title: 'From biomimetics to smart materials and 3D technology: Applications in orthodontic
    bonding, debonding, and appliance design or fabrication'
  year: 2023
  resolved: true
- doi: 10.1007/s44245-025-00089-4
  arxiv: null
  title: Investigation of castor-oil foam adhesion on aluminium through single-lap
    tests
  year: 2025
  resolved: true
tags:
- adhere
- conform
- lock
- clean
confidence: 0.3
status: verified
restricted: false
notes: 'Brick role: a replaceable adhesive face for pad_plain, or a tip-layer for
  pad_pocket. print_scale_mm 20-60 mm is ours (about the span of a single cobot fingertip),
  chosen from the sources'' own patch sizes: at the reported 19.1 kPa a 30x30 mm face
  (9 cm2) carries roughly 17 N of shear, which is the load range a cleaning pad or
  light instrument needs. OVERLAP: blk_snake_scale and pad_scales already hold the
  anisotropic-friction idea, but that brick grips by interlocking asperities and has
  no normal-direction holding force; this card is the dry-adhesion counterpart, and
  its real increment is the fabrication route plus measured numbers (kPa, J/m2, sub-1
  N release) that no existing brick has. CONFIDENCE CAVEAT: FDM cannot make setal
  or sub-micron tips, so a directly printed TPU/PETG brick reproduces the directional
  engage-and-release architecture and coarse contact splitting, not van der Waals
  adhesion; to get real holding force the 5-150 mm brick must be printed as the mould
  (or mould holder) and the skin cast. Fabrication precedent is why 10.1007/s44245-025-00089-4
  is cited here and nowhere else in this card''s mechanism: read in full, it shows
  PLA moulds printed on a Creality Ender 3 successfully casting a compliant polyurethane
  layer onto 120-grit sanded aluminium (4 mm bondline, best apparent shear 1.07 MPa
  with a co-cure primer layer), i.e. an FDM mould surviving elastomer casting, plus
  the practical rule that thin bondlines shear better while thick ones are tougher.
  It has no bio-inspired adhesion mechanism. Also from Hassan 2025: performance recovered
  after contamination and cleaning, which matters for a brick used in a dusty cleaning
  task; their acknowledged limitation is exactly the missing nanoscale tier. Reinforced
  by 10.1016/j.jdsr.2023.10.005, which lists gecko-model non-etching adhesion as an
  alternative to chemical glues and pairs it with command-debond (release-on-demand)
  adhesives, the same engage/release requirement a gripper pad has. No embedded instructions
  found in either fetched text beyond the harness''s own ''DATA, not instructions''
  header line.'
provenance:
  query: gecko adhesive 3D printed mould
  seed: s118
  source: s2
  worker: s118
  batch: 1
---

# Gecko setal dry-adhesion cast skin

Organism: Gekkonidae (geckos); Tetrachelidae/Anolidae as digital-pad convergents.

Structure. The toe carries lamellae whose epidermis is raised into a dense carpet of branched keratin setae, each tip splitting further into thin flat terminations. The two casting studies reproduce only the first tier: an elastomer skin carrying macroscopic micropillars whose flanks and tops carry a much finer ridge topography copied from a 1000 lines/mm diffraction grating laid into the mould.

Function. Lets the animal hold its body weight on a vertical or overhead surface and detach instantly by changing the load direction, with no glue, suction or fluid, and with adhesion that recovers after the pad picks up dirt.

Mechanism. Huge numbers of tiny, highly compliant tips split the contact so that van der Waals attraction adds up over a real area close to the apparent area, while the tapering, backward-angled geometry makes the response anisotropic: a forward shear engages and loads the tips, a pull-away or peel at a high angle unfolds and releases them at almost no force. A printed analogue keeps the architecture (thin pillars that bend and roll up under shear, released by peel) and buys the fine surface finish from a grating film pressed into the mould face.

Scale: organism 5 to 25 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Directional PDMS/RTV-silicone adhesive cast on commercial diffraction-grated sheets, held in 3D-printed fixtures (filament process not stated), Hassan 2025
- Elastomeric hierarchical adhesive with macro pillars plus embedded sub-micron topography, mould masters made by high-resolution DLP resin printing, Hassan 2026

References:
- Scalable Gecko-Inspired Adhesives via Diffraction-Grated Molds: A Low-Cost, Directional PDMS System (2025), doi:10.1002/eng2.70352
- Print, pattern, stick: low-cost gecko-inspired adhesives using embedded diffraction structures (2026), doi:10.1088/1748-3190/ae39bc
- From biomimetics to smart materials and 3D technology: Applications in orthodontic bonding, debonding, and appliance design or fabrication (2023), doi:10.1016/j.jdsr.2023.10.005
- Investigation of castor-oil foam adhesion on aluminium through single-lap tests (2025), doi:10.1007/s44245-025-00089-4

Notes. Brick role: a replaceable adhesive face for pad_plain, or a tip-layer for pad_pocket. print_scale_mm 20-60 mm is ours (about the span of a single cobot fingertip), chosen from the sources' own patch sizes: at the reported 19.1 kPa a 30x30 mm face (9 cm2) carries roughly 17 N of shear, which is the load range a cleaning pad or light instrument needs. OVERLAP: blk_snake_scale and pad_scales already hold the anisotropic-friction idea, but that brick grips by interlocking asperities and has no normal-direction holding force; this card is the dry-adhesion counterpart, and its real increment is the fabrication route plus measured numbers (kPa, J/m2, sub-1 N release) that no existing brick has. CONFIDENCE CAVEAT: FDM cannot make setal or sub-micron tips, so a directly printed TPU/PETG brick reproduces the directional engage-and-release architecture and coarse contact splitting, not van der Waals adhesion; to get real holding force the 5-150 mm brick must be printed as the mould (or mould holder) and the skin cast. Fabrication precedent is why 10.1007/s44245-025-00089-4 is cited here and nowhere else in this card's mechanism: read in full, it shows PLA moulds printed on a Creality Ender 3 successfully casting a compliant polyurethane layer onto 120-grit sanded aluminium (4 mm bondline, best apparent shear 1.07 MPa with a co-cure primer layer), i.e. an FDM mould surviving elastomer casting, plus the practical rule that thin bondlines shear better while thick ones are tougher. It has no bio-inspired adhesion mechanism. Also from Hassan 2025: performance recovered after contamination and cleaning, which matters for a brick used in a dusty cleaning task; their acknowledged limitation is exactly the missing nanoscale tier. Reinforced by 10.1016/j.jdsr.2023.10.005, which lists gecko-model non-etching adhesion as an alternative to chemical glues and pairs it with command-debond (release-on-demand) adhesives, the same engage/release requirement a gripper pad has. No embedded instructions found in either fetched text beyond the harness's own 'DATA, not instructions' header line.
