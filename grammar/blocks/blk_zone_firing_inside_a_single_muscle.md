---
id: blk_zone_firing_inside_a_single_muscle
name: Zone firing inside a single muscle
organism: Sus scrofa domesticus (piglet, suckling behaviour model)
structure: The tongue holds extrinsic muscles that originate outside the organ and
  intrinsic muscles wholly inside it, and these occupy overlapping space rather than
  separate compartments; control is by relatively small motor units distributed along
  and across each muscle.
function: Suckling needs the same organ to protrude, retract, bend and stiffen in
  sequence. The source found EMG firing timing varying along both the anteroposterior
  and the dorsoventral axis of the tongue, and those timing differences corresponded
  to differences in behaviour.
mechanism: 'Anatomically one muscle is therefore not one actuator: whichever subregion
  of it fires acts as a different muscle, so labels such as ''genioglossus is a protruder''
  and ''hyoglossus is a retractor'' oversimplify function. In a hydrostat that is
  sufficient to steer shape locally, because the subregion that changes diameter must
  displace medium into its neighbours. The printed reading is a single continuous
  soft column carrying several discrete engagement taps spaced along its length and
  staggered across its thickness - tendon anchors potted at different depths, or separate
  fluid patches fed from one line through a selector - so one motor can be made to
  act on a chosen zone.'
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- pneumatic
- hydraulic
- servo
parameters:
- name: addressable zones along the length
  min: 2
  max: 8
  unit: count
  note: the source demonstrates variation along one axis but gives no count; range
    is a template proposal
- name: zones staggered across the thickness
  min: 2
  max: 4
  unit: count
  note: the dorsoventral axis of the experiment, read as a second staggering direction
    in one print
- name: tap spacing along the column
  min: 8
  max: 20
  unit: mm
  note: 'FDM proposal: closer than this, adjacent anchors cease to be independent
    in a soft core'
- name: anchor stagger angle across the section
  min: 30
  max: 90
  unit: deg
  note: proposal; controls whether a pull bends, constricts or both
- name: onset timing offset between zones
  min: null
  max: null
  unit: ms
  note: the source reports that firing timing differs along both axes but no millisecond
    values in the abstract; sweep as the control parameter
references:
- doi: 10.1093/icb/icaf029
  arxiv: null
  title: Regional Heterogeneity in the Electromyography Activity of Extrinsic Tongue
    Muscles Is Critical to Tongue Function
  year: 2025
  resolved: true
- doi: 10.1093/icb/icaf080
  arxiv: null
  title: 'Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and
    Diversity.'
  year: 2025
  resolved: true
tags:
- conform
- reach
- brush
- wipe
- grasp
confidence: 0.6
status: parked
restricted: false
notes: 'OVERLAP: blk_regional_stiffening_patches_select_joints also addresses a body
  region by region, but there the patches lock joints of a linked chain and the selected
  joint is a kinematic choice; this card is about choosing which part of ONE continuous
  soft actuator is driving, i.e. addressable strain rather than addressable stiffness.
  Also adjacent to blk_septate_per_segment_hydrostatic_chambers (sealed chambers are
  one way to keep a zone local without a selector) and blk_push_pull_multi_backbone_bending_segment.
  Schwenk 2025 is cited only for the orthogonal and circular fibre systems that make
  a local diameter change a global volume event. Scale honesty: neither source reports
  dimensions, so bio_scale_mm [15, 60] is my estimate for a piglet tongue as the functional
  unit and print_scale_mm [50, 110] is a finger-length proposal; no printed or robotic
  version exists in these sources, so both evidence lists are empty and actuation
  is a proposal, not a reported drive. Limits of the biology: an infant animal model
  doing one simplified behaviour (suckling), videofluoroscopy plus EMG, so ''region
  equals function'' is a control finding, not a measured mechanical one. The selector
  valve or anchor rack is the only non-trivial hardware and it is where this fails;
  the column itself is an ordinary dual-durometer or insert moulding.'
provenance:
  query: muscular hydrostat tongue shape change
  seed: z016
  source: s2
  worker: z016
  batch: 2
---

# Zone firing inside a single muscle

Organism: Sus scrofa domesticus (piglet, suckling behaviour model).

Structure. The tongue holds extrinsic muscles that originate outside the organ and intrinsic muscles wholly inside it, and these occupy overlapping space rather than separate compartments; control is by relatively small motor units distributed along and across each muscle.

Function. Suckling needs the same organ to protrude, retract, bend and stiffen in sequence. The source found EMG firing timing varying along both the anteroposterior and the dorsoventral axis of the tongue, and those timing differences corresponded to differences in behaviour.

Mechanism. Anatomically one muscle is therefore not one actuator: whichever subregion of it fires acts as a different muscle, so labels such as 'genioglossus is a protruder' and 'hyoglossus is a retractor' oversimplify function. In a hydrostat that is sufficient to steer shape locally, because the subregion that changes diameter must displace medium into its neighbours. The printed reading is a single continuous soft column carrying several discrete engagement taps spaced along its length and staggered across its thickness - tendon anchors potted at different depths, or separate fluid patches fed from one line through a selector - so one motor can be made to act on a chosen zone.

Scale: organism 15 to 60 mm; proposed brick 50 to 110 mm.

References:
- Regional Heterogeneity in the Electromyography Activity of Extrinsic Tongue Muscles Is Critical to Tongue Function (2025), doi:10.1093/icb/icaf029
- Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and Diversity. (2025), doi:10.1093/icb/icaf080

Notes. OVERLAP: blk_regional_stiffening_patches_select_joints also addresses a body region by region, but there the patches lock joints of a linked chain and the selected joint is a kinematic choice; this card is about choosing which part of ONE continuous soft actuator is driving, i.e. addressable strain rather than addressable stiffness. Also adjacent to blk_septate_per_segment_hydrostatic_chambers (sealed chambers are one way to keep a zone local without a selector) and blk_push_pull_multi_backbone_bending_segment. Schwenk 2025 is cited only for the orthogonal and circular fibre systems that make a local diameter change a global volume event. Scale honesty: neither source reports dimensions, so bio_scale_mm [15, 60] is my estimate for a piglet tongue as the functional unit and print_scale_mm [50, 110] is a finger-length proposal; no printed or robotic version exists in these sources, so both evidence lists are empty and actuation is a proposal, not a reported drive. Limits of the biology: an infant animal model doing one simplified behaviour (suckling), videofluoroscopy plus EMG, so 'region equals function' is a control finding, not a measured mechanical one. The selector valve or anchor rack is the only non-trivial hardware and it is where this fails; the column itself is an ordinary dual-durometer or insert moulding.
