---
id: blk_setal_array_tuned_to_asperity_spacing
name: Setal array tuned to asperity spacing
organism: Gastrophysa viridula (green dock leaf beetle); Nauphoeta cinerea (speckled
  cockroach) as the smooth-pad comparator
structure: 'The beetle''s hairy tarsal pad is an array of inclined setae ending in
  flat spatulae; the cockroach has a continuous soft smooth plantular pad instead.
  Both were tested on transparent engineered substrates: square pillar arrays of 1.4
  um diameter, heights 0.5 and 1.4 um, spacings 3 to 22 um.'
function: It keeps beetles attached on rough, structured plant and substrate surfaces
  where a continuous pad only touches the crowns of the asperities.
mechanism: 'Contact elements must span the asperity field and reach the substrate
  between the pillars; a smooth pad either makes partial contact on pillar tops or
  full contact on the base, and the shear force jumps sharply at that transition.
  The setal array reaches the base for the wider spacings and adheres between pillars,
  but fails on the densest tall arrays, and its shear force degrades more gradually
  with short pillars because the seta array samples a range of lengths. The brick
  rule: hook or bristle length must exceed substrate asperity height, pitch must exceed
  asperity spacing, and a graded backing smooths the transition instead of producing
  a cliff.'
bio_scale_mm:
- 0.3
- 2.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle or hook length
  min: 2.0
  max: 8.0
  unit: mm
  note: print-scale; source asperity heights are 0.5 and 1.4 um
- name: bristle pitch
  min: 2.0
  max: 8.0
  unit: mm
  note: print-scale; source substrate spacings 3 to 22 um
- name: length to asperity-height ratio
  min: 2.0
  max: 10.0
  unit: ratio
  note: engagement rule read off the partial-to-full contact transition
- name: pitch to asperity-spacing ratio
  min: 1.5
  max: 8.0
  unit: ratio
  note: dense arrays blocked attachment in both pad types
- name: bristle inclination from the pad normal
  min: 10.0
  max: 45.0
  unit: deg
  note: setae are inclined; print proposal
- name: compliant interlayer thickness
  min: 1.0
  max: 5.0
  unit: mm
  note: graded backing that mimics setal length scatter
- name: tip width
  min: 0.8
  max: 3.0
  unit: mm
  note: spatula analogue at printable scale
references:
- doi: 10.1098/rsif.2014.0499
  arxiv: null
  title: 'Insect adhesion on rough surfaces: analysis of adhesive contact of smooth
    and hairy pads on transparent microstructured substrates'
  year: 2014
  resolved: true
- doi: 10.1093/ae/51.1.31
  arxiv: null
  title: 'Uncovering Insect Stickiness: Structure and Properties of Hairy Attachment
    Devices'
  year: 2005
  resolved: true
- doi: 10.18174/471878
  arxiv: null
  title: 'Getting a grip on tree frog attachment: structures, mechanisms, and biomimetic
    potential'
  year: 2019
  resolved: true
tags:
- adhere
- conform
- brush
- grasp
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_beetle_hairy_tarsal_adhesive_pad and blk_self_cleaning_beetle_hairy_pad
  (the latter names the same organism, Gastrophysa viridula) and the pad_bristle template.
  Contribution over them is quantitative: asperity height and spacing thresholds and
  the partial-to-full-contact shear jump, i.e. a design rule for hook length and pitch
  on fabric pile and foam pores, which the library currently has only qualitatively.
  No printed model of the pad in these sources: the pillar arrays in the rsif paper
  are lithographically fabricated TEST SUBSTRATES, not FDM prints of the mechanism,
  so they do not belong in either evidence field. The micro-contact mechanics itself
  is not FDM-printable (1.4 um features); only the scaled engagement rule is, hence
  the middling confidence. I read the rsif abstract only (no full text supplied);
  the American Entomologist and tree-frog entries are abstract-level bibliographic
  support and I did not read either full text - the frog record''s abstract is only
  a chapter list, including one chapter on attachment on rough substrates.'
provenance:
  query: beetle claw attachment rough fibrous substrate
  seed: o018
  source: openalex
  worker: o018
  batch: 2
---

# Setal array tuned to asperity spacing

Organism: Gastrophysa viridula (green dock leaf beetle); Nauphoeta cinerea (speckled cockroach) as the smooth-pad comparator.

Structure. The beetle's hairy tarsal pad is an array of inclined setae ending in flat spatulae; the cockroach has a continuous soft smooth plantular pad instead. Both were tested on transparent engineered substrates: square pillar arrays of 1.4 um diameter, heights 0.5 and 1.4 um, spacings 3 to 22 um.

Function. It keeps beetles attached on rough, structured plant and substrate surfaces where a continuous pad only touches the crowns of the asperities.

Mechanism. Contact elements must span the asperity field and reach the substrate between the pillars; a smooth pad either makes partial contact on pillar tops or full contact on the base, and the shear force jumps sharply at that transition. The setal array reaches the base for the wider spacings and adheres between pillars, but fails on the densest tall arrays, and its shear force degrades more gradually with short pillars because the seta array samples a range of lengths. The brick rule: hook or bristle length must exceed substrate asperity height, pitch must exceed asperity spacing, and a graded backing smooths the transition instead of producing a cliff.

Scale: organism 0.3 to 2 mm; proposed brick 25 to 70 mm.

References:
- Insect adhesion on rough surfaces: analysis of adhesive contact of smooth and hairy pads on transparent microstructured substrates (2014), doi:10.1098/rsif.2014.0499
- Uncovering Insect Stickiness: Structure and Properties of Hairy Attachment Devices (2005), doi:10.1093/ae/51.1.31
- Getting a grip on tree frog attachment: structures, mechanisms, and biomimetic potential (2019), doi:10.18174/471878

Notes. Overlap: blk_beetle_hairy_tarsal_adhesive_pad and blk_self_cleaning_beetle_hairy_pad (the latter names the same organism, Gastrophysa viridula) and the pad_bristle template. Contribution over them is quantitative: asperity height and spacing thresholds and the partial-to-full-contact shear jump, i.e. a design rule for hook length and pitch on fabric pile and foam pores, which the library currently has only qualitatively. No printed model of the pad in these sources: the pillar arrays in the rsif paper are lithographically fabricated TEST SUBSTRATES, not FDM prints of the mechanism, so they do not belong in either evidence field. The micro-contact mechanics itself is not FDM-printable (1.4 um features); only the scaled engagement rule is, hence the middling confidence. I read the rsif abstract only (no full text supplied); the American Entomologist and tree-frog entries are abstract-level bibliographic support and I did not read either full text - the frog record's abstract is only a chapter list, including one chapter on attachment on rough substrates.
