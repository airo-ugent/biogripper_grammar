---
id: blk_squid_sucker_ring_tooth_grappling_ring
name: Squid sucker ring-tooth grappling ring
organism: Dosidicus gigas (jumbo/Humboldt squid) and other Decapodiformes (Loligo
  vulgaris, Sepia esculenta, Sepioteuthis lessoniana) - sucker lining the arms and
  tentacle clubs
structure: Each sucker cup carries a collar of hard conical teeth set into a ring
  in the inner rim, the points facing the object the sucker grips. The teeth are solid
  protein with no mineral phase and taper sharply from a wide embedded base to a fine
  free tip.
function: They let the animal grapple and hold live, slippery prey that the sucker
  cavity alone cannot secure, and the same toothed rings serve general prey handling
  on arms and tentacles.
mechanism: Pressing the sucker home drives the cone tips into the prey surface, so
  a tensile load on the sucker is carried as penetration and shear in the contacted
  material instead of as peel of a soft seal. Each cone is wide where it is anchored
  and narrow at the tip, so pull on the tooth wedges it deeper and withdrawal requires
  the tip to cut its way back out. Because the teeth form a closed ring, the grip
  is nearly independent of the pull direction in the sucker face, and the stiff teeth
  survive the high contact stresses that would tear a plain elastomer rim.
bio_scale_mm:
- 1.0
- 30.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: ring outer diameter
  min: 15
  max: 40
  unit: mm
  note: proposed brick size to cap a fingertip; no retrieved source states sucker
    or ring diameter in mm
- name: tooth count per ring
  min: 12
  max: 60
  unit: count
  note: proposed; sources say the teeth are arranged in a ring but give no count
- name: tooth height
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; must stay well above nozzle diameter to print a free-standing cone
- name: tooth cone half-angle
  min: 8
  max: 30
  unit: deg
  note: proposed; narrow taper concentrates contact stress so the point engages rather
    than slides
- name: tooth rake from ring normal
  min: 0
  max: 25
  unit: deg
  note: proposed; inward/backward rake biases the ring against pull-out (my extrapolation,
    the sources do not report the rake)
- name: tooth tip radius
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed FDM floor for a penetrating point
- name: soft backing thickness under the ring
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed TPU layer so a rigid tooth ring can conform to curved surfaces
- name: tooth modulus, dry
  min: null
  max: null
  unit: GPa
  note: source says GPa-range (Helft 2024), i.e. the same stiffness class as PLA/PETG,
    so rigid filament is a credible analogue; no number reported
references:
- doi: 10.1021/nn502149u
  arxiv: null
  title: Nanoconfined β-Sheets Mechanically Reinforce the Supra-Biomolecular Network
    of Robust Squid Sucker Ring Teeth
  year: 2014
  resolved: true
- doi: 10.1021/acsbiomaterials.6b00284
  arxiv: null
  title: 'Squid Sucker Ring Teeth: Multiscale Structure-Property Relationships, Sequencing,
    and Protein Engineering of a Thermoplastic Biopolymer'
  year: 2016
  resolved: true
- doi: 10.1093/icb/icae005
  arxiv: null
  title: Thermomechanical and Morphological Properties of Loligo vulgaris Squid Sucker
    Ring Teeth
  year: 2024
  resolved: true
- doi: 10.1016/j.actbio.2016.09.040
  arxiv: null
  title: Modular peptides from the thermoplastic squid sucker ring teeth form amyloid-like
    cross-β supramolecular networks
  year: 2016
  resolved: true
tags:
- grasp
- capture
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'New for this library: nothing in bricks.json covers squid/cuttlefish sucker
  teeth (grep for squid/sucker/cephalopod returned only octopus sucker cards). Overlaps:
  pad_microspine (blk_hinged_microspine_array_in_soft_pad, blk_squirrel_claw_asperity_hook_lock)
  - same idea of hard points carried in a soft pad, but those are hinged/one-directional
  spines, while this is a circumferential ring of fixed cones that is direction-independent
  in the contact plane; also overlaps blk_cephalopod_sucker_rim_seal (that one is
  the sealing rim, this one is the gripping collar inside it) and the radula/scraping-row
  teeth (blk_basally_anchored_multicuspid_scraping_row, blk_graded_tooth_row_scraper_to_broom)
  which are linear rows, not a ring. CAVEATS: (1) bio_scale_mm [1,30] mm is NOT source-reported
  - it is my bracket of sucker size from the animal''s size; no retrieved abstract
  or text gives a sucker, ring or tooth dimension in mm, and the thesis full text
  truncated before any morphometry. (2) No source printed or robotically built this
  mechanism, so fdm_evidence and other_print_evidence are empty and this card cannot
  satisfy the batch classes that require FDM evidence - it is offered under the mollusc-mechanism
  class only. (3) Sources describe the sucker''s own actuation as hydrostatic muscle
  pumping, which I did not put in `actuation` because no robotic version is reported.
  A 2026 conference abstract in the same hit set (''Hooked on fishing: how squid catch
  prey using sucker ring teeth'', te Lindert et al., Wageningen portal) supports the
  hook/grapple reading but carries no DOI, so it is not citable in `references`. print_scale_mm
  chosen as a fingertip-scale ring insert that could sit over an existing pad_plain/pad_pocket
  tip; no printed precedent exists to copy.'
provenance:
  query: squid sucker ring teeth
  seed: b034
  source: openalex
  worker: b034
  batch: 3
---

# Squid sucker ring-tooth grappling ring

Organism: Dosidicus gigas (jumbo/Humboldt squid) and other Decapodiformes (Loligo vulgaris, Sepia esculenta, Sepioteuthis lessoniana) - sucker lining the arms and tentacle clubs.

Structure. Each sucker cup carries a collar of hard conical teeth set into a ring in the inner rim, the points facing the object the sucker grips. The teeth are solid protein with no mineral phase and taper sharply from a wide embedded base to a fine free tip.

Function. They let the animal grapple and hold live, slippery prey that the sucker cavity alone cannot secure, and the same toothed rings serve general prey handling on arms and tentacles.

Mechanism. Pressing the sucker home drives the cone tips into the prey surface, so a tensile load on the sucker is carried as penetration and shear in the contacted material instead of as peel of a soft seal. Each cone is wide where it is anchored and narrow at the tip, so pull on the tooth wedges it deeper and withdrawal requires the tip to cut its way back out. Because the teeth form a closed ring, the grip is nearly independent of the pull direction in the sucker face, and the stiff teeth survive the high contact stresses that would tear a plain elastomer rim.

Scale: organism 1 to 30 mm; proposed brick 15 to 40 mm.

References:
- Nanoconfined β-Sheets Mechanically Reinforce the Supra-Biomolecular Network of Robust Squid Sucker Ring Teeth (2014), doi:10.1021/nn502149u
- Squid Sucker Ring Teeth: Multiscale Structure-Property Relationships, Sequencing, and Protein Engineering of a Thermoplastic Biopolymer (2016), doi:10.1021/acsbiomaterials.6b00284
- Thermomechanical and Morphological Properties of Loligo vulgaris Squid Sucker Ring Teeth (2024), doi:10.1093/icb/icae005
- Modular peptides from the thermoplastic squid sucker ring teeth form amyloid-like cross-β supramolecular networks (2016), doi:10.1016/j.actbio.2016.09.040

Notes. New for this library: nothing in bricks.json covers squid/cuttlefish sucker teeth (grep for squid/sucker/cephalopod returned only octopus sucker cards). Overlaps: pad_microspine (blk_hinged_microspine_array_in_soft_pad, blk_squirrel_claw_asperity_hook_lock) - same idea of hard points carried in a soft pad, but those are hinged/one-directional spines, while this is a circumferential ring of fixed cones that is direction-independent in the contact plane; also overlaps blk_cephalopod_sucker_rim_seal (that one is the sealing rim, this one is the gripping collar inside it) and the radula/scraping-row teeth (blk_basally_anchored_multicuspid_scraping_row, blk_graded_tooth_row_scraper_to_broom) which are linear rows, not a ring. CAVEATS: (1) bio_scale_mm [1,30] mm is NOT source-reported - it is my bracket of sucker size from the animal's size; no retrieved abstract or text gives a sucker, ring or tooth dimension in mm, and the thesis full text truncated before any morphometry. (2) No source printed or robotically built this mechanism, so fdm_evidence and other_print_evidence are empty and this card cannot satisfy the batch classes that require FDM evidence - it is offered under the mollusc-mechanism class only. (3) Sources describe the sucker's own actuation as hydrostatic muscle pumping, which I did not put in `actuation` because no robotic version is reported. A 2026 conference abstract in the same hit set ('Hooked on fishing: how squid catch prey using sucker ring teeth', te Lindert et al., Wageningen portal) supports the hook/grapple reading but carries no DOI, so it is not citable in `references`. print_scale_mm chosen as a fingertip-scale ring insert that could sit over an existing pad_plain/pad_pocket tip; no printed precedent exists to copy.
