---
id: blk_ferromagnetic_hair_brush_with_magnet
name: Ferromagnetic hair brush with magnet gating
organism: None reported (FDM hair printed from iron-filled and conductive filament,
  potted in soft resin; mammalian fur is the visual analogue)
structure: Hair-like strands printed on an FDM machine from conductive filament and
  from iron-loaded magnetic filament, then planted into a soft resin pad so the roots
  are held in a compliant bed and the hairs stand as a brush face.
function: 'The hair face brushes a surface, can be pulled toward or flat against it
  by a magnet array, and reports touch: conductive hairs close a circuit when someone
  contacts or bends them, so the brush also senses over its own tips.'
mechanism: Each hair is a soft magnetic cantilever, so an external field gradient
  loads its whole length and tip force, cling and effective brush stiffness are set
  by where the magnets are, with no actuator on the moving part. Two nearby hairs
  touch and short only past a deflection set by their length and spacing, which turns
  a large compliant area into a thresholded switch.
bio_scale_mm:
- 30.0
- 200.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence:
- hair structures printed with conductive filament and with magnetic iron filament
  on an FDM printer, with printability of each filament validated, Kamata 2023
- PLA hair as the conventional baseline for the same hair structures, Kamata 2023
other_print_evidence:
- the printed hairs planted into soft resin used for resin crafts (potting/casting,
  not FDM), Kamata 2023
actuation:
- other
- passive
- host_jaw
parameters:
- name: strand diameter
  min: 0.08
  max: 0.4
  unit: mm
  note: no number in this source; taken from the FDM hair lineage (Takahashi 2019
    table) and needs re-measuring for iron-filled filament
- name: hair length
  min: 10
  max: 40
  unit: mm
  note: not reported; sets both magnetic tip force and the switch threshold
- name: hair spacing
  min: null
  max: null
  unit: null
  note: not reported; governs whether two conductive hairs bridge to close the circuit
- name: soft-resin potting layer
  min: null
  max: null
  unit: null
  note: not reported; the compliant substrate that lets hairs pivot
- name: magnet array gap
  min: null
  max: null
  unit: null
  note: not reported; the stiffness/cling control input
references:
- doi: 10.1145/3586182.3615823
  arxiv: null
  title: 'Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive
    Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair'
  year: 2023
  resolved: true
- doi: 10.3756/artsci.18.87
  arxiv: null
  title: 3D Printed Dandelion Cotton using a Printing Technique of Fused Deposition
    Modeling
  year: 2019
  resolved: true
tags:
- brush
- adhere
- stiffen
- clean
- wipe
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: ''Bristled magnetic fibre probe tip'' (blk_bristled_magnetic_fibre_probe_tip)
  and ''Magnet-clamped interchangeable bristle base'' (blk_magnet_clamped_interchangeable_bristle_base)
  already pair bristles with magnets; ''Follicle-potted sensing bristle'' (blk_follicle_potted_sensing_bristle)
  already pots a sensing hair in a soft substrate. What this card adds is a print
  route (iron-filled and conductive filament on FDM, then potted in soft resin) and
  a non-contact stiffness/cling lever. WEAK EVIDENCE: abstract only - no text_file
  in the hits, so no diameter, length, density, magnet gap, or adhesion number is
  available and the base polymer of the iron filament is not stated; ''adhere'' is
  magnetic cling, not dry adhesion, so it must not be merged into the vacuum-free
  adhesion class. Confidence is low mostly because the printed part is a UI-object
  demonstrator with no mechanical test.'
provenance:
  query: 3D printed hair fused deposition modeling
  seed: p016
  source: openalex
  worker: p016
  batch: 3
---

# Ferromagnetic hair brush with magnet gating

Organism: None reported (FDM hair printed from iron-filled and conductive filament, potted in soft resin; mammalian fur is the visual analogue).

Structure. Hair-like strands printed on an FDM machine from conductive filament and from iron-loaded magnetic filament, then planted into a soft resin pad so the roots are held in a compliant bed and the hairs stand as a brush face.

Function. The hair face brushes a surface, can be pulled toward or flat against it by a magnet array, and reports touch: conductive hairs close a circuit when someone contacts or bends them, so the brush also senses over its own tips.

Mechanism. Each hair is a soft magnetic cantilever, so an external field gradient loads its whole length and tip force, cling and effective brush stiffness are set by where the magnets are, with no actuator on the moving part. Two nearby hairs touch and short only past a deflection set by their length and spacing, which turns a large compliant area into a thresholded switch.

Scale: organism 30 to 200 mm; proposed brick 20 to 50 mm.

FDM evidence:
- hair structures printed with conductive filament and with magnetic iron filament on an FDM printer, with printability of each filament validated, Kamata 2023
- PLA hair as the conventional baseline for the same hair structures, Kamata 2023

Other print evidence (not FDM):
- the printed hairs planted into soft resin used for resin crafts (potting/casting, not FDM), Kamata 2023

References:
- Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair (2023), doi:10.1145/3586182.3615823
- 3D Printed Dandelion Cotton using a Printing Technique of Fused Deposition Modeling (2019), doi:10.3756/artsci.18.87

Notes. OVERLAP: 'Bristled magnetic fibre probe tip' (blk_bristled_magnetic_fibre_probe_tip) and 'Magnet-clamped interchangeable bristle base' (blk_magnet_clamped_interchangeable_bristle_base) already pair bristles with magnets; 'Follicle-potted sensing bristle' (blk_follicle_potted_sensing_bristle) already pots a sensing hair in a soft substrate. What this card adds is a print route (iron-filled and conductive filament on FDM, then potted in soft resin) and a non-contact stiffness/cling lever. WEAK EVIDENCE: abstract only - no text_file in the hits, so no diameter, length, density, magnet gap, or adhesion number is available and the base polymer of the iron filament is not stated; 'adhere' is magnetic cling, not dry adhesion, so it must not be merged into the vacuum-free adhesion class. Confidence is low mostly because the printed part is a UI-object demonstrator with no mechanical test.
