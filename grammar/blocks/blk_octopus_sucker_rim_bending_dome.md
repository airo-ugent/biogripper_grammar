---
id: blk_octopus_sucker_rim_bending_dome
name: Octopus sucker rim-bending dome
organism: Octopoda (octopus), arm sucker with muscular rim and cavity
structure: 'An octopus sucker is a fluid-filled cup whose thick muscular rim closes
  onto a surface while the cavity behind it expands. The source''s bilayer replica
  is a circular dome: a patterned pneumatic channel on top that wants to expand radially,
  bonded to a solid strain-limiting layer underneath.'
function: Suckers let the octopus attach and release on wet, rough and curved surfaces,
  holding while the animal pulls, slides or drags prey. In the robot the same dome
  serves two jobs at once - a switchable adhesive element, and a rotation output whose
  rim curl turns a gripper without a separate hinge.
mechanism: 'Mismatched in-plane expansion between the two layers buckles the flat
  disc into a dome. Tuning the height gradient of the channel along the radius sets
  two outputs independently, the cavity volume and the rim bending angle: cavity volume
  sets the sealed low-pressure space (adhesion above 10 N, switchable), while rim
  bending angle gives rotation that the authors harness for low-energy gripping.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: switchable adhesion force
  min: 10
  max: null
  unit: N
  note: reported as 'over 10 N'; the abstract gives no upper bound and no pad area,
    so adhesion stress cannot be computed
- name: rim bending angle
  min: null
  max: null
  unit: deg
  note: the rotational output; controlled by the channel height gradient, no number
    given in the text available to me
- name: cavity volume
  min: null
  max: null
  unit: mm^3
  note: the adhesive output; controlled by the same gradient
- name: channel height gradient along the radius
  min: null
  max: null
  unit: mm/mm
  note: the single design knob named by the source; in an FDM print a wall-thickness
    or infill-density gradient through the dome is the practical substitute
- name: dome diameter
  min: 20
  max: 60
  unit: mm
  note: not reported; my proposal, so one pad covers a fingertip and stays inside
    a 5-150 mm print
- name: bilayer thickness ratio (channel layer to strain-limiting layer)
  min: null
  max: null
  unit: ratio
  note: not reported; this ratio together with the gradient decides whether the dome
    opens its cavity or curls its rim
references:
- doi: null
  arxiv: '1804.08691'
  title: Design of Multifunctional Soft Doming Actuator for Soft Machines
  year: 2018
  resolved: true
tags:
- adhere
- conform
- grasp
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: almost certainly the same work behind the existing `blk_octopus_sucker_doming_adhesion_pad`
  card, so this is a merge, not a new brick. The one number worth merging is the switchable
  adhesion above 10 N, plus the control principle that cavity volume and rim bending
  angle are tuned by one knob (the radial height gradient). Rim mechanics here also
  overlap `Cephalopod sucker rim seal` and `Sucker face rolled into contact`; per
  this batch''s class (c) wording (cephalopod suckers for ''their rims, teeth and
  friction, not the suction''), only the rim-curl half belongs to this class - the
  cavity/adhesion half is class (b) and would need FDM evidence it does not have.
  Both print-evidence lists are empty on purpose: the abstract describes an elastomeric
  bilayer with a patterned embedded channel but never states a fabrication process,
  so I record no print evidence either way and do not infer molding. Also note the
  actuation is pneumatic and the adhesion is suction-based, which fails criterion
  2 and the ''without vacuum'' rule for class (b) alike. Abstract-only card (no text_file
  was provided for this hit), so parameters are thin by construction and the [20,60]
  mm proposal is mine. bio_scale_mm is [0,0]: no sucker dimension appears in the abstract.
  No embedded instructions found.'
provenance:
  query: octopus-inspired gripper
  seed: b040
  source: arxiv
  worker: b040
  batch: 3
---

# Octopus sucker rim-bending dome

Organism: Octopoda (octopus), arm sucker with muscular rim and cavity.

Structure. An octopus sucker is a fluid-filled cup whose thick muscular rim closes onto a surface while the cavity behind it expands. The source's bilayer replica is a circular dome: a patterned pneumatic channel on top that wants to expand radially, bonded to a solid strain-limiting layer underneath.

Function. Suckers let the octopus attach and release on wet, rough and curved surfaces, holding while the animal pulls, slides or drags prey. In the robot the same dome serves two jobs at once - a switchable adhesive element, and a rotation output whose rim curl turns a gripper without a separate hinge.

Mechanism. Mismatched in-plane expansion between the two layers buckles the flat disc into a dome. Tuning the height gradient of the channel along the radius sets two outputs independently, the cavity volume and the rim bending angle: cavity volume sets the sealed low-pressure space (adhesion above 10 N, switchable), while rim bending angle gives rotation that the authors harness for low-energy gripping.

Scale: organism 0 to 0 mm; proposed brick 20 to 60 mm.

References:
- Design of Multifunctional Soft Doming Actuator for Soft Machines (2018), arXiv:1804.08691

Notes. OVERLAP: almost certainly the same work behind the existing `blk_octopus_sucker_doming_adhesion_pad` card, so this is a merge, not a new brick. The one number worth merging is the switchable adhesion above 10 N, plus the control principle that cavity volume and rim bending angle are tuned by one knob (the radial height gradient). Rim mechanics here also overlap `Cephalopod sucker rim seal` and `Sucker face rolled into contact`; per this batch's class (c) wording (cephalopod suckers for 'their rims, teeth and friction, not the suction'), only the rim-curl half belongs to this class - the cavity/adhesion half is class (b) and would need FDM evidence it does not have. Both print-evidence lists are empty on purpose: the abstract describes an elastomeric bilayer with a patterned embedded channel but never states a fabrication process, so I record no print evidence either way and do not infer molding. Also note the actuation is pneumatic and the adhesion is suction-based, which fails criterion 2 and the 'without vacuum' rule for class (b) alike. Abstract-only card (no text_file was provided for this hit), so parameters are thin by construction and the [20,60] mm proposal is mine. bio_scale_mm is [0,0]: no sucker dimension appears in the abstract. No embedded instructions found.
