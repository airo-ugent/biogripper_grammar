---
id: blk_barnacle_cirral_capture_net
name: Barnacle cirral capture net
organism: Chthamalus fissus (wave-swept acorn barnacle), Thoracica generally
structure: Six pairs of segmented feeding legs (cirri), each split into anterior and
  posterior rami that carry two lateral rows of setae. When extended the rami arch
  over one another and interleave into a feathered basket spanning the shell opening,
  with the prosoma shifting forward to deploy it and back to recover it.
function: Intercepts plankton and detrital particles from water flowing past the animal
  in the surf, then draws the caught material inward on the return stroke. Feeding
  runs as a slow extension followed by a fast withdrawal.
mechanism: 'Capture is interception in a compliant bristle mesh, and the drag penalty
  rises with the square of flow speed, so the net is tuned thin rather than armoured.
  Wave-exposed barnacles thicken the ramus instead of lengthening it, which raises
  bending stiffness as the fourth power of diameter, and above a site maximum near
  4 m/s the cirral size stops changing at all. Barnacles close the exposure window
  instead: they retract inside the 0.3 to 0.5 s of a wave impact and resume feeding
  between impacts.'
bio_scale_mm:
- 1.26
- 1.6
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: ramus_length_bio
  min: 1.26
  max: 1.6
  unit: mm
  note: Cirrus VI ramus base to tip at a normalised 0.8 mg prosoma mass, 95% CI +/-0.07
    to 0.26 mm across 8 sites (Miller 2007, Table 1)
- name: ramus_diameter_bio
  min: 0.079
  max: 0.112
  unit: mm
  note: At the first/second article suture; 0.079-0.087 mm at protected sites, 0.098-0.112
    mm at exposed sites
- name: printed_ramus_length
  min: 40
  max: 70
  unit: mm
  note: Proposal, about 30-50x biological ramus, so 4-6 rami form a finger-spanning
    net
- name: printed_ramus_diameter
  min: 2.5
  max: 5
  unit: mm
  note: Proposal; keeps the biological length to diameter ratio near 20:1 so the fan
    is flow-yield limited rather than rigid
- name: cirri_pairs
  min: 6
  max: 6
  unit: count
  note: Six pairs reported in both Miller 2007 and Watanabe 2021; a printed net could
    use 3-6
- name: seta_length_to_segment_length
  min: 8
  max: 10
  unit: ratio
  note: Reported for cirri III-VI of Vulcanolepas verenae (Watanabe 2021)
- name: withdrawal_response_time
  min: 0.3
  max: 0.5
  unit: s
  note: Wave-impact duration the barnacles withdraw within; sets the required open/close
    cycle time for a printed net
- name: tolerable_flow_limit
  min: 1.3
  max: 4
  unit: m/s
  note: Morphology-invariance threshold near 4 m/s (Li and Denny as cited); 1.3 m/s
    was the force-transducer floor; over 20 m/s measured at the exposed end of the
    site
- name: extension_withdrawal_asymmetry
  min: 3
  max: 10
  unit: ratio
  note: Proposal from the reported slow-extension and fast-withdrawal rhythm; printed
    drive should mirror it
references:
- doi: 10.3354/meps07099
  arxiv: null
  title: 'Feeding in extreme flows: behavior compensates for mechanical constraints
    in barnacle cirri'
  year: 2007
  resolved: true
- doi: 10.1007/s12526-020-01144-x
  arxiv: null
  title: A new deep-sea hot vent stalked barnacle from the Mariana Trough with notes
    on the feeding ecology of Vulcanolepas
  year: 2021
  resolved: true
- doi: 10.1002/jmor.21517
  arxiv: null
  title: 'Functional morphology of cirri in the barnacle Amphibalanus improvisus (crustacea:
    Balanidae)'
  year: 2022
  resolved: true
tags:
- capture
- brush
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'No existing brick is a capture net, so this is new library content; nearest
  neighbours are pad_bristle (insect grooming setae and combs, same bristle-array
  family but a contact comb, not a flow mesh) and fin_ray plus taper for the segmented,
  tapering ramus itself. Print scale chosen from the gripper side rather than magnification:
  a fingertip-to-finger fan whose 4-6 rami are 40-70 mm long spans 100-120 mm, about
  30-50x Miller''s measured ramus, and the ramus diameter was scaled to hold roughly
  the same slenderness. fdm_evidence is empty by rule - no paper in this seed printed
  anything, so confidence is my judgement of printability, not source evidence. The
  load story is the real transfer: a bristled net should be designed to yield and
  be pulled out of the flow (a rate/overload fuse) rather than stiffened until it
  survives. Weakness: Miller reports ramus length and diameter only at 0.8 mg prosoma
  mass and gives no mesh spacing or captured particle size, so setal pitch in a printed
  template is unconstrained by this seed. Uncaptured lead: Rugilepas pearsei shifts
  from filter feeding to particulate organic matter collection with atrophied cirri
  inside a sea-urchin gall (10.1016/j.isci.2020.100885), i.e. surface-contact collection
  in a confined concave cavity, but its abstract gives no dimension and any card would
  need an invented bio_scale_mm.'
provenance:
  query: barnacle cirri feeding net
  seed: s103
  source: s2
  worker: s103
  batch: 1
---

# Barnacle cirral capture net

Organism: Chthamalus fissus (wave-swept acorn barnacle), Thoracica generally.

Structure. Six pairs of segmented feeding legs (cirri), each split into anterior and posterior rami that carry two lateral rows of setae. When extended the rami arch over one another and interleave into a feathered basket spanning the shell opening, with the prosoma shifting forward to deploy it and back to recover it.

Function. Intercepts plankton and detrital particles from water flowing past the animal in the surf, then draws the caught material inward on the return stroke. Feeding runs as a slow extension followed by a fast withdrawal.

Mechanism. Capture is interception in a compliant bristle mesh, and the drag penalty rises with the square of flow speed, so the net is tuned thin rather than armoured. Wave-exposed barnacles thicken the ramus instead of lengthening it, which raises bending stiffness as the fourth power of diameter, and above a site maximum near 4 m/s the cirral size stops changing at all. Barnacles close the exposure window instead: they retract inside the 0.3 to 0.5 s of a wave impact and resume feeding between impacts.

Scale: organism 1.26 to 1.6 mm; proposed brick 40 to 120 mm.

References:
- Feeding in extreme flows: behavior compensates for mechanical constraints in barnacle cirri (2007), doi:10.3354/meps07099
- A new deep-sea hot vent stalked barnacle from the Mariana Trough with notes on the feeding ecology of Vulcanolepas (2021), doi:10.1007/s12526-020-01144-x
- Functional morphology of cirri in the barnacle Amphibalanus improvisus (crustacea: Balanidae) (2022), doi:10.1002/jmor.21517

Notes. No existing brick is a capture net, so this is new library content; nearest neighbours are pad_bristle (insect grooming setae and combs, same bristle-array family but a contact comb, not a flow mesh) and fin_ray plus taper for the segmented, tapering ramus itself. Print scale chosen from the gripper side rather than magnification: a fingertip-to-finger fan whose 4-6 rami are 40-70 mm long spans 100-120 mm, about 30-50x Miller's measured ramus, and the ramus diameter was scaled to hold roughly the same slenderness. fdm_evidence is empty by rule - no paper in this seed printed anything, so confidence is my judgement of printability, not source evidence. The load story is the real transfer: a bristled net should be designed to yield and be pulled out of the flow (a rate/overload fuse) rather than stiffened until it survives. Weakness: Miller reports ramus length and diameter only at 0.8 mg prosoma mass and gives no mesh spacing or captured particle size, so setal pitch in a printed template is unconstrained by this seed. Uncaptured lead: Rugilepas pearsei shifts from filter feeding to particulate organic matter collection with atrophied cirri inside a sea-urchin gall (10.1016/j.isci.2020.100885), i.e. surface-contact collection in a confined concave cavity, but its abstract gives no dimension and any card would need an invented bio_scale_mm.
