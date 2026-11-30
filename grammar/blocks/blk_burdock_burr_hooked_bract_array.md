---
id: blk_burdock_burr_hooked_bract_array
name: Burdock burr hooked bract array
organism: Arctium minus (lesser burdock)
structure: A dry hemispherical bur about 14-26 mm across whose involucre carries roughly
  100 modified hooked bracts per half. Each bract is flattened where it arises, narrows
  into a shaft near 200 um thick, and curves to a needle-like tip; the opening from
  tip to inner shaft face (the span) is about 250 um.
function: 'Epizoochory: the desiccated burr latches onto fur and feathers and is carried
  away with the seeds inside, and the same hooks defend the immature fruit. It is
  a one-off attachment with no secretion, and it works equally well wet or dry.'
mechanism: 'The narrow tip inserts into a fibre like a needle and the curved tip catches
  under it, so any pull loads the shaft in bending until the stiff cellulose composite
  (E = 7-15 GPa) fractures; the hook never springs the fibre out. Tensile tests on
  mounted hooks against a silk loop gave 0.6-1.4 mN per hook and showed no dependence
  on hook span or on the diameter of the fruit the bract came from, so at this scale
  the bending-moment lever arm is negligible. Capture is non-specific: the hook accepts
  any fibre diameter, and the burr needs no matched counter-surface.'
bio_scale_mm:
- 14.0
- 26.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: burr array diameter
  min: 14
  max: 60
  unit: mm
  note: 14-26 mm measured across six fruits (Saunders Table 1); 30-60 mm is the proposed
    fingertip snag pad
- name: hook span (tip to inner shaft)
  min: 0.25
  max: 4
  unit: mm
  note: bio ~250 um; separation force was span-independent, so the span may be scaled
    up freely for FDM
- name: hook shaft diameter
  min: 0.2
  max: 2.5
  unit: mm
  note: bio ~200 um; lower end of the printed range set by a 0.4 mm nozzle and three
    or more perimeters in TPU
- name: hook areal density
  min: 2
  max: 240
  unit: hooks/cm2
  note: 'bio ~100 bracts per hemi-burr; a superelastic NiTi burdock analogue was measured
    up to 240 hooks/cm2, where only a fraction engage: N = round(0.21m + 0.0035m^2
    - 6.6)'
- name: single-hook contact separation force
  min: 0.0006
  max: 0.0014
  unit: N
  note: Instron against a silk thread loop at 1 mm/s on dry bracts, 1 N load cell
    (Saunders)
- name: array detachment stress
  min: 1
  max: 10.5
  unit: N/cm2
  note: room-temperature NiTi hook-array analogue, highest value at 240 hooks/cm2;
    strength was near-linear in hook density
- name: hook material Young's modulus
  min: 7000
  max: 15000
  unit: MPa
  note: desiccated bract is a cellulose/hemicellulose/lignin composite in this band;
    TPU, PETG and PLA are far softer, which moves the release mode from fracture to
    elastic unhooking
- name: shaft root condition (fixed vs flexible)
  min: null
  max: null
  unit: null
  note: 'Saunders'' two design indicators besides geometry, given no numbers: a flattened
    fixed root with a stiff material gives high force but single use, while a flexible
    root or a more resilient material lets the hook spring the loop out and survive,
    which is what a reusable brick needs'
references:
- doi: 10.1186/s40638-015-0028-5
  arxiv: null
  title: A biomimetic study of natural attachment mechanisms - Arctium minus part
    1
  year: 2015
  resolved: true
- doi: 10.3390/met11060909
  arxiv: null
  title: Strength of Superelastic NiTi Velcro-Like Fasteners
  year: 2021
  resolved: true
- doi: 10.1088/0964-1726/20/8/085027
  arxiv: null
  title: Velcro-like fasteners based on NiTi micro-hook arrays
  year: 2011
  resolved: true
tags:
- adhere
- lock
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'New mechanism for the library: no existing brick is a hook. Adjacent to pad_scales
  (anisotropic friction, no interlock) and pad_bristle (bristles without a catching
  head); a merge with either would lose the mechanism. Likely overlaps the batch''s
  own debris-capture seed s111 (hooked hairs burr capture), so rank with it. print_scale_mm
  chosen as a fingertip pad covering one jaw face of a cobot gripper (30-60 mm) with
  hooks 1.5-4 mm, a 6-16x scale-up of the 250 um burdock span; that scale-up is justified
  by the source''s own finding that separation force is independent of hook span,
  and it is forced by resolution - the source notes a deposition prototyper lays nylon
  at ~100 um, half the burdock shaft thickness, so a 1:1 print is impossible. No source
  printed a burdock hook array, so both evidence lists are empty. Consequence of printing
  in TPU/PETG instead of desiccated cellulose: hooks will unhook elastically rather
  than fracture, i.e. the brick behaves like the reusable Circaea/Velcro mode, lower
  peak force per hook but many cycles. Doubt: at mm scale the hooks catch cord, mesh
  and cloth loops rather than single hairs, so this is a fabric and net grapple, not
  a smooth-surface adhesive; it needs a fibrous counter-surface. The NiTi papers contribute
  parameters only (density-to-strength linearity, force rising with temperature, silent
  forceless contact, better function in dirty environments, which matters for a pad
  fouled with cleaning debris).'
provenance:
  query: burdock hook velcro attachment mechanics
  seed: s119
  source: openalex
  worker: s119
  batch: 1
---

# Burdock burr hooked bract array

Organism: Arctium minus (lesser burdock).

Structure. A dry hemispherical bur about 14-26 mm across whose involucre carries roughly 100 modified hooked bracts per half. Each bract is flattened where it arises, narrows into a shaft near 200 um thick, and curves to a needle-like tip; the opening from tip to inner shaft face (the span) is about 250 um.

Function. Epizoochory: the desiccated burr latches onto fur and feathers and is carried away with the seeds inside, and the same hooks defend the immature fruit. It is a one-off attachment with no secretion, and it works equally well wet or dry.

Mechanism. The narrow tip inserts into a fibre like a needle and the curved tip catches under it, so any pull loads the shaft in bending until the stiff cellulose composite (E = 7-15 GPa) fractures; the hook never springs the fibre out. Tensile tests on mounted hooks against a silk loop gave 0.6-1.4 mN per hook and showed no dependence on hook span or on the diameter of the fruit the bract came from, so at this scale the bending-moment lever arm is negligible. Capture is non-specific: the hook accepts any fibre diameter, and the burr needs no matched counter-surface.

Scale: organism 14 to 26 mm; proposed brick 30 to 60 mm.

References:
- A biomimetic study of natural attachment mechanisms - Arctium minus part 1 (2015), doi:10.1186/s40638-015-0028-5
- Strength of Superelastic NiTi Velcro-Like Fasteners (2021), doi:10.3390/met11060909
- Velcro-like fasteners based on NiTi micro-hook arrays (2011), doi:10.1088/0964-1726/20/8/085027

Notes. New mechanism for the library: no existing brick is a hook. Adjacent to pad_scales (anisotropic friction, no interlock) and pad_bristle (bristles without a catching head); a merge with either would lose the mechanism. Likely overlaps the batch's own debris-capture seed s111 (hooked hairs burr capture), so rank with it. print_scale_mm chosen as a fingertip pad covering one jaw face of a cobot gripper (30-60 mm) with hooks 1.5-4 mm, a 6-16x scale-up of the 250 um burdock span; that scale-up is justified by the source's own finding that separation force is independent of hook span, and it is forced by resolution - the source notes a deposition prototyper lays nylon at ~100 um, half the burdock shaft thickness, so a 1:1 print is impossible. No source printed a burdock hook array, so both evidence lists are empty. Consequence of printing in TPU/PETG instead of desiccated cellulose: hooks will unhook elastically rather than fracture, i.e. the brick behaves like the reusable Circaea/Velcro mode, lower peak force per hook but many cycles. Doubt: at mm scale the hooks catch cord, mesh and cloth loops rather than single hairs, so this is a fabric and net grapple, not a smooth-surface adhesive; it needs a fibrous counter-surface. The NiTi papers contribute parameters only (density-to-strength linearity, force rising with temperature, silent forceless contact, better function in dirty environments, which matters for a pad fouled with cleaning debris).
