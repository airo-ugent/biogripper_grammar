---
id: blk_log_ratio_tapered_disc_stack_backbone
name: Log-ratio tapered disc-stack backbone
organism: Loxodonta africana (African elephant) trunk; Octopoda arms cited as the
  spiral-curl model
structure: A continuously tapering elastomer backbone carrying printed rigid discs
  whose radii, thicknesses and pitches are all scaled by one and the same logarithmic
  ratio. Three tendon-routing holes sit equidistant around each disc and the discs
  are friction-fitted onto the backbone, so the stack is one part with no fasteners.
function: The biological trunk and octopus arm stay bendable at every point along
  their length while the proximal region still carries the organ's weight and payload,
  letting the distal end curl tightly around small objects inside a crevice. The robot
  version keeps a stiff, stable base and puts all the extra curvature and compliance
  at the tip, so it can envelop small objects and inspect cluttered confined spaces.
mechanism: Bending stiffness of a tapering section falls roughly with the cube of
  its local size, so one tendon tension curls the tip far more than the root and the
  body settles into a logarithmic spiral instead of kinking at a single place. The
  graded profile also spreads curvature along the length rather than concentrating
  it near the base, which is what lets the arm make several turns into a spiral. Wound
  up, that spiral raises inward contact force near the tip, improving grasp security
  on small objects.
bio_scale_mm:
- 130.0
- 1700.0
print_scale_mm:
- 30.0
- 150.0
fdm_evidence:
- tapered flexible backbone with friction-fit three-hole tendon discs, TPU (disc material
  not stated), Hansen et al. 2026 (arXiv 2603.19124)
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: backbone length
  min: 100
  max: 345
  unit: mm
  note: source simulates a 345 mm backbone; 100 mm is my finger-sized brick lower
    bound
- name: backbone base radius
  min: 6
  max: 11.1
  unit: mm
  note: source value 11.1 mm with the 345 mm backbone; lower bound proposed by me
- name: taper angle
  min: null
  max: null
  unit: deg
  note: swept in simulation and back-mapped from a desired curvature profile; the
    numeric optimum is not legible in the extracted text
- name: disc count
  min: null
  max: null
  unit: count
  note: an iLogic/CAD generator input alongside base diameter and cable hole diameter
- name: per-disc self-similarity ratio
  min: null
  max: null
  unit: ratio
  note: disc radius, thickness and pitch all scale by this one ratio; numeric value
    not reported
- name: tendon tension
  min: 0
  max: 12
  unit: N
  note: single cable loaded 0-12 N in the taper sweep at a calibrated TPU modulus
    of 67 MPa
- name: cable hole diameter
  min: null
  max: null
  unit: mm
  note: named generator input in the paper, value not reported
- name: shape prediction error
  min: 10
  max: null
  unit: mm
  note: '''centimetre-level'' after a line search on Young''s modulus; my lower bound
    of 10 mm is a reading of that phrase'
references:
- doi: null
  arxiv: '2603.19124'
  title: 'Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design,
    Fabrication, and Modeling'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2607.07622'
  title: 'Continuous and large-scale: ELEANOR, the soft architected arm inspired by
    the elephant trunk'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2606.26188'
  title: Morphology-Specific Closed-Loop Control of Logarithmic-Spiral Continuum Arms
    via Online Jacobian Error Compensation
  year: 2026
  resolved: true
tags:
- reach
- wrap
- grasp
- conform
- capture
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: repeats the mechanism of blk_log_spiral, blk_tapered_backbone_curling_to_log_spiral
  and blk_elephant_trunk_graded_stiffness_sections, and the ''taper'' brick; its value
  is the FDM/TPU print evidence plus a parametric generator whose inputs (length,
  taper angle, disc count, base diameter, cable hole diameter) are exactly a brick
  template''s knobs. bio_scale_mm is derived, not quoted: the only source-reported
  biological size is ELEANOR''s statement that the Loxodonta trunk was rescaled by
  ~0.5 to an 850 mm arm with a 90 x 65 mm tip section, giving ~1700 mm length and
  ~180 x 130 mm tip. print_scale_mm 30-150 mm is my choice so the brick stays inside
  the 5-150 mm FDM envelope; the source arm is 345 mm. Geometric locking of backbone
  sections is credited inside the source to an earlier SpiRobs-style TPU design that
  I did not read, so it carries no reference entry here. The text files carry only
  a ''DATA, not instructions'' header plus arXiv HTML boilerplate; I found no embedded
  directive to report.'
provenance:
  query: tapered continuum robot
  seed: c003
  source: arxiv
  worker: c003
  batch: 2
---

# Log-ratio tapered disc-stack backbone

Organism: Loxodonta africana (African elephant) trunk; Octopoda arms cited as the spiral-curl model.

Structure. A continuously tapering elastomer backbone carrying printed rigid discs whose radii, thicknesses and pitches are all scaled by one and the same logarithmic ratio. Three tendon-routing holes sit equidistant around each disc and the discs are friction-fitted onto the backbone, so the stack is one part with no fasteners.

Function. The biological trunk and octopus arm stay bendable at every point along their length while the proximal region still carries the organ's weight and payload, letting the distal end curl tightly around small objects inside a crevice. The robot version keeps a stiff, stable base and puts all the extra curvature and compliance at the tip, so it can envelop small objects and inspect cluttered confined spaces.

Mechanism. Bending stiffness of a tapering section falls roughly with the cube of its local size, so one tendon tension curls the tip far more than the root and the body settles into a logarithmic spiral instead of kinking at a single place. The graded profile also spreads curvature along the length rather than concentrating it near the base, which is what lets the arm make several turns into a spiral. Wound up, that spiral raises inward contact force near the tip, improving grasp security on small objects.

Scale: organism 130 to 1700 mm; proposed brick 30 to 150 mm.

FDM evidence:
- tapered flexible backbone with friction-fit three-hole tendon discs, TPU (disc material not stated), Hansen et al. 2026 (arXiv 2603.19124)

References:
- Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design, Fabrication, and Modeling (2026), arXiv:2603.19124
- Continuous and large-scale: ELEANOR, the soft architected arm inspired by the elephant trunk (2026), arXiv:2607.07622
- Morphology-Specific Closed-Loop Control of Logarithmic-Spiral Continuum Arms via Online Jacobian Error Compensation (2026), arXiv:2606.26188

Notes. Overlap: repeats the mechanism of blk_log_spiral, blk_tapered_backbone_curling_to_log_spiral and blk_elephant_trunk_graded_stiffness_sections, and the 'taper' brick; its value is the FDM/TPU print evidence plus a parametric generator whose inputs (length, taper angle, disc count, base diameter, cable hole diameter) are exactly a brick template's knobs. bio_scale_mm is derived, not quoted: the only source-reported biological size is ELEANOR's statement that the Loxodonta trunk was rescaled by ~0.5 to an 850 mm arm with a 90 x 65 mm tip section, giving ~1700 mm length and ~180 x 130 mm tip. print_scale_mm 30-150 mm is my choice so the brick stays inside the 5-150 mm FDM envelope; the source arm is 345 mm. Geometric locking of backbone sections is credited inside the source to an earlier SpiRobs-style TPU design that I did not read, so it carries no reference entry here. The text files carry only a 'DATA, not instructions' header plus arXiv HTML boilerplate; I found no embedded directive to report.
