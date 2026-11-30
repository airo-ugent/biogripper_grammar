---
id: blk_hooklet_density_gradient_across_vane
name: Hooklet density gradient across vane
organism: Columba palumbus (common wood pigeon), primary remex vane
structure: Inside one feather vane the hooklets are not spread evenly; their distribution
  changes with position across the vane, and the count carried per barbule varies
  from element to element, mapped barb by barb under the scanning electron microscope.
function: 'It puts engagement where the flight loads are highest, so the surface stays
  closed where it is most likely to be peeled apart and opens more cheaply where it
  does not have to hold. A gripper pad gets the same trade: strong hold at the loaded
  part of a wiping stroke and an easy release at the end of it.'
mechanism: Pull-out force per unit area follows the local number of engaged hooklets,
  so a graded density field gives a graded holding strength from one toolpath and
  one material. Where the field thins out, the pad peels at a much lower load, and
  the same hook geometry stays usable on both fabrics and foams because only the count
  changes. The source reads the gradient as a response to the physical forces the
  feather meets in flight.
bio_scale_mm:
- 3.0
- 80.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hooklet areal density, high end of gradient
  min: 4
  max: 16
  unit: per mm^2
  note: design proposal; the source maps gradients but gives no areal density in the
    abstract
- name: hooklet areal density, low end of gradient
  min: 0.5
  max: 3
  unit: per mm^2
  note: design proposal; the release end of the pad
- name: gradient run length
  min: 15
  max: 45
  unit: mm
  note: design proposal; distance over which density is ramped once across a pad
- name: element pitch
  min: 1.2
  max: 6
  unit: mm
  note: same knob as the seam card; grading is pitch and count, not a new tooth shape
- name: hook height
  min: 0.8
  max: 3
  unit: mm
  note: design proposal; constant across the gradient so only count varies
- name: hook rake angle from pad face
  min: 20
  max: 70
  unit: deg
  note: design proposal; sets the strong direction of each hook
- name: pad backing thickness
  min: 1.5
  max: 5
  unit: mm
  note: design proposal; thin enough to conform to a curved wiping surface
- name: stroke direction relative to gradient
  min: 0
  max: 90
  unit: deg
  note: the control the task planner would set; density rises into the loaded direction
references:
- doi: 10.1007/s10336-026-02427-z
  arxiv: null
  title: The quantitative analysis of the hooklets' distribution in a bird wing feather
    of Columba palumbus (Columbidae, Aves)
  year: 2026
  resolved: true
tags:
- capture
- adhere
- lock
- wipe
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: the hook tooth itself repeats blk_burdock_burr_hook_array and the
  pad_microspine family (blk_hinged_microspine_array_in_soft_pad, blk_squirrel_claw_asperity_hook_lock);
  the in-plane grading repeats blk_density_graded_rabbit_filiform_bristle and blk_stiffness_switchable_hooked_skin.
  Its distinct contribution is a MEASURAL reference for grading: a surveyed biological
  hooked field is documented as non-uniform, with the gradient discussed against flight
  loads and with hooklet count per barbule varying - which licenses a template family
  whose only variable is hook count per unit area, instead of the uniform arrays every
  existing hook brick proposes. Source access: abstract only (read in full); no numbers,
  no scale bars, no force data in it, so all parameter values are design proposals.
  bio_scale_mm [3, 80] is my estimate for the mapped vane region of a pigeon primary,
  not source-reported. print_scale_mm [20, 45] is a fingertip pad sized to the existing
  pad_* bricks since no printed version exists in these sources. No FDM or other print
  evidence.'
provenance:
  query: feather barbule hooklets interlocking
  seed: o013
  source: crossref
  worker: o013
  batch: 2
---

# Hooklet density gradient across vane

Organism: Columba palumbus (common wood pigeon), primary remex vane.

Structure. Inside one feather vane the hooklets are not spread evenly; their distribution changes with position across the vane, and the count carried per barbule varies from element to element, mapped barb by barb under the scanning electron microscope.

Function. It puts engagement where the flight loads are highest, so the surface stays closed where it is most likely to be peeled apart and opens more cheaply where it does not have to hold. A gripper pad gets the same trade: strong hold at the loaded part of a wiping stroke and an easy release at the end of it.

Mechanism. Pull-out force per unit area follows the local number of engaged hooklets, so a graded density field gives a graded holding strength from one toolpath and one material. Where the field thins out, the pad peels at a much lower load, and the same hook geometry stays usable on both fabrics and foams because only the count changes. The source reads the gradient as a response to the physical forces the feather meets in flight.

Scale: organism 3 to 80 mm; proposed brick 20 to 45 mm.

References:
- The quantitative analysis of the hooklets' distribution in a bird wing feather of Columba palumbus (Columbidae, Aves) (2026), doi:10.1007/s10336-026-02427-z

Notes. Overlap: the hook tooth itself repeats blk_burdock_burr_hook_array and the pad_microspine family (blk_hinged_microspine_array_in_soft_pad, blk_squirrel_claw_asperity_hook_lock); the in-plane grading repeats blk_density_graded_rabbit_filiform_bristle and blk_stiffness_switchable_hooked_skin. Its distinct contribution is a MEASURAL reference for grading: a surveyed biological hooked field is documented as non-uniform, with the gradient discussed against flight loads and with hooklet count per barbule varying - which licenses a template family whose only variable is hook count per unit area, instead of the uniform arrays every existing hook brick proposes. Source access: abstract only (read in full); no numbers, no scale bars, no force data in it, so all parameter values are design proposals. bio_scale_mm [3, 80] is my estimate for the mapped vane region of a pigeon primary, not source-reported. print_scale_mm [20, 45] is a fingertip pad sized to the existing pad_* bricks since no printed version exists in these sources. No FDM or other print evidence.
