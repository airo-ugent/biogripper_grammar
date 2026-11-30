---
id: blk_single_occipital_condyle_aim_socket
name: Single occipital condyle aim socket
organism: Aves (birds; atlas-axis complex described in Gyps, Aegypius and Necrosyrtes
  vultures)
structure: The skull joins the neck through one median occipital condyle sitting in
  the atlas ring, instead of the paired condyles of mammals, and the atlas-axis complex
  behind it adds a separate pivot. Vultures that gulp, rip and scrape differ in this
  complex and in the number of cervical vertebrae despite a shared muscle layout.
function: The single condyle lowers the contact area between skull and first vertebra,
  which grants the head much freer movement, so the head-neck interface is close to
  polyaxial aiming while the axis pivot supplies the large axial rotation.
mechanism: 'A spherical knob in a ring is a low-friction universal joint: small contact
  area means little resistive moment about any axis, and the socket rim, not muscle,
  sets the cone limit. Loading pushes the knob deeper into its ring, so the joint
  self-centres and the wide range costs no stability at rest. Splitting aiming (condyle)
  from rotation (pivot) into two serial joints keeps each interface simple enough
  to print in one orientation.'
bio_scale_mm:
- 3.0
- 12.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: condyle sphere diameter
  min: 4
  max: 20
  unit: mm
  note: printed proposal; no fetched source reports absolute occipital or atlas dimensions
- name: socket wrap angle
  min: 90
  max: 200
  unit: deg
  note: sets the free aim cone; beyond about 180 deg the knob is captured and the
    joint needs assembly
- name: contact area fraction versus paired condyle
  min: 0.3
  max: 0.7
  unit: ratio
  note: Wang 2025 reports the qualitative result that one condyle reduces contact
    area and frees head movement; the numbers are proposals
- name: rim lip height as end-stop
  min: 0.5
  max: 3
  unit: mm
  note: printed proposal for the socket that arrests the aim cone
- name: pivot stage bore
  min: 6
  max: 25
  unit: mm
  note: space for the second serial rotation stage, after the atlas-axis split; Böhmer
    2019 reports the complex varies with feeding posture but gives no dimensions
- name: free aim cone
  min: 30
  max: 90
  unit: deg
  note: printed target for a tool head; birds are near-omnidirectional at the head-neck
    interface (Wang 2025) without a stated angle
references:
- doi: 10.3389/fvets.2025.1531363
  arxiv: null
  title: Analysis of morphological parameters of vertebrae in domestic geese and ducks
  year: 2025
  resolved: true
- doi: 10.1111/joa.13129
  arxiv: null
  title: 'Gulper, ripper and scrapper: anatomy of the neck in three species of vultures'
  year: 2019
  resolved: true
tags:
- reach
- conform
confidence: 0.66
status: verified
restricted: false
notes: 'Overlaps existing ''wrist'' and ''dxl_wrist'' (seahorse-tail base and vertebrate
  wrist family): this is an alternative passive aim stage built on a low-contact ball-and-ring,
  so it fits behind a fingertip pad where a tool must swivel freely. Böhmer 2019 is
  abstract-only here (no text_file), used solely for the atlas-axis varying with feeding
  strategy; all dimensional content is from the Wang 2025 full text, which gives the
  single-versus-paired condyle argument but no mm. bio_scale_mm is my estimate for
  a small bird''s condyle-and-atlas unit and is not source-reported; print_scale_mm
  chosen so the socket stacks inside a 30 mm mount. Nothing printed by any source.'
provenance:
  query: bird neck vertebrae stabilization head
  seed: s160
  source: openalex
  worker: s160
  batch: 1
---

# Single occipital condyle aim socket

Organism: Aves (birds; atlas-axis complex described in Gyps, Aegypius and Necrosyrtes vultures).

Structure. The skull joins the neck through one median occipital condyle sitting in the atlas ring, instead of the paired condyles of mammals, and the atlas-axis complex behind it adds a separate pivot. Vultures that gulp, rip and scrape differ in this complex and in the number of cervical vertebrae despite a shared muscle layout.

Function. The single condyle lowers the contact area between skull and first vertebra, which grants the head much freer movement, so the head-neck interface is close to polyaxial aiming while the axis pivot supplies the large axial rotation.

Mechanism. A spherical knob in a ring is a low-friction universal joint: small contact area means little resistive moment about any axis, and the socket rim, not muscle, sets the cone limit. Loading pushes the knob deeper into its ring, so the joint self-centres and the wide range costs no stability at rest. Splitting aiming (condyle) from rotation (pivot) into two serial joints keeps each interface simple enough to print in one orientation.

Scale: organism 3 to 12 mm; proposed brick 12 to 30 mm.

References:
- Analysis of morphological parameters of vertebrae in domestic geese and ducks (2025), doi:10.3389/fvets.2025.1531363
- Gulper, ripper and scrapper: anatomy of the neck in three species of vultures (2019), doi:10.1111/joa.13129

Notes. Overlaps existing 'wrist' and 'dxl_wrist' (seahorse-tail base and vertebrate wrist family): this is an alternative passive aim stage built on a low-contact ball-and-ring, so it fits behind a fingertip pad where a tool must swivel freely. Böhmer 2019 is abstract-only here (no text_file), used solely for the atlas-axis varying with feeding strategy; all dimensional content is from the Wang 2025 full text, which gives the single-versus-paired condyle argument but no mm. bio_scale_mm is my estimate for a small bird's condyle-and-atlas unit and is not source-reported; print_scale_mm chosen so the socket stacks inside a 30 mm mount. Nothing printed by any source.
