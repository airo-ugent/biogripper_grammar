---
id: blk_claw_curvature_matched_to_perch_diameter
name: Claw curvature matched to perch diameter
organism: Anolis cristatellus and Anolis stratulus (Greater Antillean anoles, Dactyloidae),
  manus and pes digits with their recurved claws wrapping a cylindrical perch
structure: A digit whose claw curvature and claw height (depth) differ systematically
  between species according to the diameter and elevation of the perches they use,
  so that on a round branch the pads wrap the near side while the claws hook over
  the far side. In lizards with longer limbs relative to perch circumference all digits
  reach round and interlock; with short limbs or fat perches they only press on part
  of the way round.
function: 'It lets the animal station-hold on poles, rails and branches of a given
  thickness, resisting a pull that tries to peel it off (measured against dowels,
  and against simulated hurricane wind). Performance is better the narrower the perch:
  clinging force was greater on a 12 mm dowel than a 33 mm one in both species tested.'
mechanism: 'Two contributions add: a geometric one, reach-around, which grows with
  limb length and shrinks with perch diameter, and which converts the grip from form
  closure (claws and digits interlocking behind the cylinder) to pure compressive
  friction when wrap is incomplete; and a shape one, where the engaged arc of the
  claw matches the cylinder, so more tips contact at once and each carries shear rather
  than peel. Bigger muscle cross-section (bigger limbs) raises the force that can
  be held in either regime.'
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- tendon
parameters:
- name: target perch or tube diameter
  min: 12
  max: 33
  unit: mm
  note: the two dowel diameters compared by Kolbe 2015; clinging was higher on the
    12 mm one
- name: hook inner radius (half the target diameter)
  min: 6
  max: 17
  unit: mm
  note: 'proposed print rule: make the claw hook radius equal the radius of the rail
    or pipe to be gripped'
- name: digit reach as fraction of perch circumference
  min: 0.25
  max: 1.0
  unit: ratio
  note: at 1.0 the claws interlock behind the cylinder; below that the grip is compressive
    friction only (Kolbe 2015)
- name: claw height to perch diameter scaling
  min: 0.2
  max: 0.8
  unit: ratio
  note: claw height is positively associated with perch diameter across 57 anole species
    (Yuan 2019); no numbers given, ratio proposed
- name: claw curvature index
  min: null
  max: null
  unit: index
  note: claw curvature rises with perch height (arboreality) in Yuan 2019; the source
    reports a statistical association, not a numeric range
- name: claws sharing the wrap
  min: 3
  max: 5
  unit: count
  note: digits of the lizard manus; printed fingertip version one to three per finger
references:
- doi: 10.1670/13-104
  arxiv: null
  title: Effects of Hind-Limb Length and Perch Diameter on Clinging Performance in
    Anolis Lizards from the British Virgin Islands
  year: 2015
  resolved: true
- doi: 10.1111/evo.13673
  arxiv: null
  title: Phenotypic integration between claw and toepad traits promotes microhabitat
    specialization in the Anolis adaptive radiation
  year: 2019
  resolved: true
- doi: 10.1111/1365-2435.14260
  arxiv: null
  title: 'Blowing in the wind: experimental assessment of clinging performance and
    behavior in Anolis lizards during hurricane-force winds'
  year: 2023
  resolved: true
- doi: 10.1016/j.zool.2023.126078
  arxiv: null
  title: 'Get to the point: Claw morphology impacts frictional interactions on rough
    substrates.'
  year: 2023
  resolved: true
tags:
- wrap
- lock
- grasp
- conform
- reach
- capture
confidence: 0.65
status: verified
restricted: false
notes: 'Directly useful for the cleaning task of clinging to or wiping round pipes,
  rails and tube ends: it gives a print rule (choose hook radius from the target diameter)
  instead of a fixed hook. OVERLAP: adjacent to blk_perching_claw_hook_form_closure
  (Aves), blk_hooked_toes_for_dynamic_perch_capture and blk_branch_angle_hook_kept_in_tension;
  the new content is the reptile perch-diameter scaling law and the measured 12 mm
  vs 33 mm performance difference. DOUBTS: Kolbe 2015 used smooth wooden dowels, so
  the pad (not the claw) did most of the work there - the card separates the two contributions
  but the source cannot; Yuan 2019 gives associations, not dimensions. The hits record
  DOI 10.1111/evo.13673 while the same hit''s oa_url points at 10.1111/evo.13871;
  I copied the DOI field verbatim. The text file for this hit (b029/08.txt) is a repository
  landing page, i.e. abstract only, no full text. bio_scale_mm [8,30] mm and print_scale_mm
  [40,90] mm are scout estimates; no source gives part sizes.'
provenance:
  query: lizard claw clinging rough
  seed: b029
  source: s2
  worker: b029
  batch: 3
---

# Claw curvature matched to perch diameter

Organism: Anolis cristatellus and Anolis stratulus (Greater Antillean anoles, Dactyloidae), manus and pes digits with their recurved claws wrapping a cylindrical perch.

Structure. A digit whose claw curvature and claw height (depth) differ systematically between species according to the diameter and elevation of the perches they use, so that on a round branch the pads wrap the near side while the claws hook over the far side. In lizards with longer limbs relative to perch circumference all digits reach round and interlock; with short limbs or fat perches they only press on part of the way round.

Function. It lets the animal station-hold on poles, rails and branches of a given thickness, resisting a pull that tries to peel it off (measured against dowels, and against simulated hurricane wind). Performance is better the narrower the perch: clinging force was greater on a 12 mm dowel than a 33 mm one in both species tested.

Mechanism. Two contributions add: a geometric one, reach-around, which grows with limb length and shrinks with perch diameter, and which converts the grip from form closure (claws and digits interlocking behind the cylinder) to pure compressive friction when wrap is incomplete; and a shape one, where the engaged arc of the claw matches the cylinder, so more tips contact at once and each carries shear rather than peel. Bigger muscle cross-section (bigger limbs) raises the force that can be held in either regime.

Scale: organism 8 to 30 mm; proposed brick 40 to 90 mm.

References:
- Effects of Hind-Limb Length and Perch Diameter on Clinging Performance in Anolis Lizards from the British Virgin Islands (2015), doi:10.1670/13-104
- Phenotypic integration between claw and toepad traits promotes microhabitat specialization in the Anolis adaptive radiation (2019), doi:10.1111/evo.13673
- Blowing in the wind: experimental assessment of clinging performance and behavior in Anolis lizards during hurricane-force winds (2023), doi:10.1111/1365-2435.14260
- Get to the point: Claw morphology impacts frictional interactions on rough substrates. (2023), doi:10.1016/j.zool.2023.126078

Notes. Directly useful for the cleaning task of clinging to or wiping round pipes, rails and tube ends: it gives a print rule (choose hook radius from the target diameter) instead of a fixed hook. OVERLAP: adjacent to blk_perching_claw_hook_form_closure (Aves), blk_hooked_toes_for_dynamic_perch_capture and blk_branch_angle_hook_kept_in_tension; the new content is the reptile perch-diameter scaling law and the measured 12 mm vs 33 mm performance difference. DOUBTS: Kolbe 2015 used smooth wooden dowels, so the pad (not the claw) did most of the work there - the card separates the two contributions but the source cannot; Yuan 2019 gives associations, not dimensions. The hits record DOI 10.1111/evo.13673 while the same hit's oa_url points at 10.1111/evo.13871; I copied the DOI field verbatim. The text file for this hit (b029/08.txt) is a repository landing page, i.e. abstract only, no full text. bio_scale_mm [8,30] mm and print_scale_mm [40,90] mm are scout estimates; no source gives part sizes.
