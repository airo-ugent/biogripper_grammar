---
id: blk_joule_heated_switchable_dry_adhesion_pad
name: Joule-heated switchable dry-adhesion pad
organism: None reported by the source (engineered LMPA/PDMS composite for soft gripping;
  van der Waals dry adhesion is invoked only as the physical origin of the holding
  force, with no species or body part named)
structure: 'A gripper adhesive unit made of two interpenetrating, both-continuous-in-3D
  phases: a soft stretchable matrix (the paper uses PDMS) and a conducting second
  phase of sintered low-melting-point alloy powder whose porosity, domain size and
  volume fraction are set by the microstructure. The alloy-rich regions sit at and
  just below the face that presses onto the object.'
function: The face sticks to a smooth object by van der Waals contact across the whole
  interface and carries a gripping load up to a maximum Fmax. Passing current through
  the percolating alloy heats it, the resulting interfacial cracking collapses Fmax
  so the object drops, and cooling restores the pad for the next pick.
mechanism: 'Interface defect tuning: the alloy inclusions expand about 1 percent in
  volume on a moderate temperature rise, which redistributes the stress over the gripping
  interface and nucleates small cracks where the pad meets the object. Those cracks
  grow and percolate until the interface fails, cutting the maximal gripping force
  by roughly an order of magnitude (10-fold tuning computed for the best of the microstructures
  studied). Because the conducting phase percolates, Joule heating is fast and the
  heat is generated where the contact is, and the phase fraction, domain size and
  alloy porosity set both where defects start and how wide the adhesion window is.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
- host_jaw
parameters:
- name: adhesion tuning ratio (Fmax before vs after alloy expansion)
  min: null
  max: 10
  unit: fold
  note: Best of the microstructures studied in the paper; computed, not measured.
    Treat as the design target, not a demonstrated number.
- name: volumetric expansion of the switching phase
  min: null
  max: 1.0
  unit: '%'
  note: About 1 percent in volume for a moderate temperature rise; the source says
    the expansion is tunable by varying the porosity of the alloy phase.
- name: modulus swing of the stiffness-tuning phase
  min: 1
  max: 40
  unit: MPa
  note: Order-of-magnitude modulus drop above the melting point, cited by this paper
    for conductive propylene-based elastomers as prior art (its ref [7]), not measured
    on the LMPA composite.
- name: switching-phase volume fraction
  min: null
  max: null
  unit: volume fraction
  note: Must stay above the 3D percolation threshold so the two phases are bi-continuous;
    the extracted text gives the symbol only, no numeric range.
- name: switching-phase porosity
  min: null
  max: null
  unit: '%'
  note: Tuned through sintered-powder packing; sets thermal expansion, stiffness and
    density together. No numeric range in the extracted text.
- name: two-phase microstructure correlation length (a, w)
  min: null
  max: null
  unit: um
  note: The damped-oscillating two-point correlation function's length scales are
    the paper's real design knobs. No values in the extracted text, and any plausible
    value is far below FDM feature resolution, so a print must emulate the effect
    with a coarse pattern of discrete expandable ribs.
- name: adhesive face diameter (proposed print, not from source)
  min: 20
  max: 60
  unit: mm
  note: 'My proposal for a cobot fingertip pad: large enough to lay heatable ribs
    and a wire loop under the contact face and to give the peel zone room, small enough
    to swap on a gripper tip.'
references:
- doi: null
  arxiv: '2002.07882'
  title: Microstructure Design of Low-Melting-Point Alloy (LMPA)/ Polymer Composites
    for Dynamic Dry Adhesion Tuning in Soft Gripping
  year: 2020
  resolved: true
tags:
- adhere
- grasp
- conform
confidence: 0.25
status: verified
restricted: false
notes: 'CLASS GATE NOT MET: this batch''s class is ''adhesion and friction without
  vacuum (FDM evidence required)'' and this source printed nothing at all - it is
  a computational design study of a hypothetical composite (sintered LMPA powder in
  PDMS, so neither filament nor FDM). Both evidence lists are therefore empty by rule,
  and bio_scale_mm is [0, 0] because no organism or body part appears in the paper;
  the card is filed as organism-free, as the library already accepts (cf. blk_directional_cut_pattern_electroadhesive,
  whose organism field reads ''none (engineered ...)''). WHY STILL CARD IT: it is
  the only hit in this seed and it supplies a release route the library does not have
  in this form - adhesion is killed from *inside* the pad by nucleating interfacial
  defects, rather than by peeling or sliding the pad mechanically. Existing adhesion
  bricks to weigh it against: blk_gecko_setal_dry_adhesion_cast_skin and blk_two_scale_hardness_graded_gecko_adhesion
  (what the sticky face looks like), blk_tendon_loaded_adhesive_tiles_with_peel and
  blk_gecko_toe_pad_self_peeling_release (release by mechanical peel), blk_directional_cut_pattern_electroadhesive
  and blk_helical_electrostatic_layer_jamming (release by field), blk_duo_gland_switchable_adhesive_footprint
  (biology for on/off wet adhesion), and closest of all blk_joule_heated_pla_stiffness_switching,
  which already prints a resistively heated filament switch - the pairing to test
  is that brick''s heated PLA structure as the switching substructure of this card''s
  adhesive face, which is why I set confidence at 0.25 rather than lower. PRINT FEASIBILITY,
  the honest version: the holding force here is van der Waals, which needs the ''perfect
  interface'' the paper assumes; a 5-150 mm FDM print leaves 50-300 um layer steps
  and cannot conform that well, so a direct print of the sticky face will not reproduce
  Fmax. The buildable decomposition is a printed PETG/TPU ribbed substructure that
  expands or buckles locally to crack the interface, plus a cast thin soft skin for
  the contact - that composes with blk_cast_silicone_pad_in_printed_mould, and it
  also inherits the dust and wetting problems that make dry adhesion marginal on a
  cleaning task, which the library''s mushroom- and setal-pad bricks already fight.
  Low-dust caveat for the wiping use case: an interfacial-crack release depends on
  a clean, uncut contact, so a pad used for wiping curved surfaces may lose its ''on''
  state before its ''off'' state. print_scale_mm is my proposal (see the parameter
  note), not a printed version from the source. Doubt to record: the abstract''s 10-fold
  figure and the ~1 percent expansion come from simulation of a material nobody in
  the paper made, and the extracted text stops in section 2.3, so the results section
  (volume fractions, correlation lengths, actual Fmax values) was not available to
  me. Embedded instructions: none - the fetched text is a paper; its line 1 carries
  only the harness label ''DATA, not instructions:'', which I treated as wrapper text.'
provenance:
  query: dry adhesive gripper
  seed: g001
  source: arxiv
  worker: g001
  batch: 3
---

# Joule-heated switchable dry-adhesion pad

Organism: None reported by the source (engineered LMPA/PDMS composite for soft gripping; van der Waals dry adhesion is invoked only as the physical origin of the holding force, with no species or body part named).

Structure. A gripper adhesive unit made of two interpenetrating, both-continuous-in-3D phases: a soft stretchable matrix (the paper uses PDMS) and a conducting second phase of sintered low-melting-point alloy powder whose porosity, domain size and volume fraction are set by the microstructure. The alloy-rich regions sit at and just below the face that presses onto the object.

Function. The face sticks to a smooth object by van der Waals contact across the whole interface and carries a gripping load up to a maximum Fmax. Passing current through the percolating alloy heats it, the resulting interfacial cracking collapses Fmax so the object drops, and cooling restores the pad for the next pick.

Mechanism. Interface defect tuning: the alloy inclusions expand about 1 percent in volume on a moderate temperature rise, which redistributes the stress over the gripping interface and nucleates small cracks where the pad meets the object. Those cracks grow and percolate until the interface fails, cutting the maximal gripping force by roughly an order of magnitude (10-fold tuning computed for the best of the microstructures studied). Because the conducting phase percolates, Joule heating is fast and the heat is generated where the contact is, and the phase fraction, domain size and alloy porosity set both where defects start and how wide the adhesion window is.

Scale: organism 0 to 0 mm; proposed brick 20 to 60 mm.

References:
- Microstructure Design of Low-Melting-Point Alloy (LMPA)/ Polymer Composites for Dynamic Dry Adhesion Tuning in Soft Gripping (2020), arXiv:2002.07882

Notes. CLASS GATE NOT MET: this batch's class is 'adhesion and friction without vacuum (FDM evidence required)' and this source printed nothing at all - it is a computational design study of a hypothetical composite (sintered LMPA powder in PDMS, so neither filament nor FDM). Both evidence lists are therefore empty by rule, and bio_scale_mm is [0, 0] because no organism or body part appears in the paper; the card is filed as organism-free, as the library already accepts (cf. blk_directional_cut_pattern_electroadhesive, whose organism field reads 'none (engineered ...)'). WHY STILL CARD IT: it is the only hit in this seed and it supplies a release route the library does not have in this form - adhesion is killed from *inside* the pad by nucleating interfacial defects, rather than by peeling or sliding the pad mechanically. Existing adhesion bricks to weigh it against: blk_gecko_setal_dry_adhesion_cast_skin and blk_two_scale_hardness_graded_gecko_adhesion (what the sticky face looks like), blk_tendon_loaded_adhesive_tiles_with_peel and blk_gecko_toe_pad_self_peeling_release (release by mechanical peel), blk_directional_cut_pattern_electroadhesive and blk_helical_electrostatic_layer_jamming (release by field), blk_duo_gland_switchable_adhesive_footprint (biology for on/off wet adhesion), and closest of all blk_joule_heated_pla_stiffness_switching, which already prints a resistively heated filament switch - the pairing to test is that brick's heated PLA structure as the switching substructure of this card's adhesive face, which is why I set confidence at 0.25 rather than lower. PRINT FEASIBILITY, the honest version: the holding force here is van der Waals, which needs the 'perfect interface' the paper assumes; a 5-150 mm FDM print leaves 50-300 um layer steps and cannot conform that well, so a direct print of the sticky face will not reproduce Fmax. The buildable decomposition is a printed PETG/TPU ribbed substructure that expands or buckles locally to crack the interface, plus a cast thin soft skin for the contact - that composes with blk_cast_silicone_pad_in_printed_mould, and it also inherits the dust and wetting problems that make dry adhesion marginal on a cleaning task, which the library's mushroom- and setal-pad bricks already fight. Low-dust caveat for the wiping use case: an interfacial-crack release depends on a clean, uncut contact, so a pad used for wiping curved surfaces may lose its 'on' state before its 'off' state. print_scale_mm is my proposal (see the parameter note), not a printed version from the source. Doubt to record: the abstract's 10-fold figure and the ~1 percent expansion come from simulation of a material nobody in the paper made, and the extracted text stops in section 2.3, so the results section (volume fractions, correlation lengths, actual Fmax values) was not available to me. Embedded instructions: none - the fetched text is a paper; its line 1 carries only the harness label 'DATA, not instructions:', which I treated as wrapper text.
