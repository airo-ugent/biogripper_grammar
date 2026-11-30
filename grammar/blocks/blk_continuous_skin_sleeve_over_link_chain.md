---
id: blk_continuous_skin_sleeve_over_link_chain
name: Continuous skin sleeve over link chain
organism: 'Serpentes (snake integument: the unbroken skin of the trunk over the scale
  layer); the source''s version is a rubber sleeve on a soft robotic snake'
structure: One uniform elastic sleeve drawn over a chain of independently bending
  sections so the outer surface has no steps where sections meet, positioned at a
  constant radius from the neutral axis, while the links underneath keep their own
  end frames and spacing plates.
function: It turns the whole outer surface into a single contact layer so pressure
  and shear applied anywhere reach the body as a distributed field of reaction friction
  rather than concentrating on link edges; on a wiping finger it also stops cloth,
  sponge and debris from catching in the gaps between links.
mechanism: 'Both locomotion and drag-based wiping come from distributed contact reactions:
  the source discretises the skin into 31 axial by 10 radial positions, 310 unilateral
  spring-damper contacts that carry load only when their height goes negative, each
  with its own static friction in the two in-plane directions. A stepped surface breaks
  that field because every link edge becomes an independent digging or sticking point,
  so the membrane is what makes directional scales usable on a bending body. Notably
  the source chose a deliberately uniform sleeve - the continuous envelope and the
  anisotropic texture are two separable layers of the same skin.'
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- unstated-process 3D-printed mounting end-frames holding the muscles, plus laser-cut
  Delrin constrainer plates, Arachchige et al. 2023 (arXiv 2303.02291)
actuation:
- passive
- pneumatic
parameters:
- name: sleeve_wall_thickness_mm
  min: 0.8
  max: 3
  unit: mm
  note: 'my proposal: thin enough to shear over an articulating joint, thick enough
    to bridge the link steps'
- name: gap_span_mm
  min: 2
  max: 10
  unit: mm
  note: the step between neighbouring links the sleeve must cover without sagging
    into the joint
- name: sleeve_length_mm
  min: 60
  max: 150
  unit: mm
  note: a printable sleeve covering a finger or wrist run
- name: sections_covered
  min: 3
  max: 3
  unit: count
  note: the source wraps three serially connected bending sections in one skin
- name: circumferential_contact_bands
  min: 8
  max: 12
  unit: count
  note: the source's model puts 10 contact stations around each section; my proposal
    keeps that many independent patches
- name: axial_contact_stations
  min: 10
  max: 31
  unit: count
  note: 31 axial contact points on the modelled skin; the lower bound is what a printed
    sleeve could plausibly resolve
- name: skin_radius_offset_mm
  min: null
  max: null
  unit: mm
  note: the sleeve is parameterised at a fixed radius from the neutral axis; the value
    was stripped from the fetched text
- name: sleeve_prestrain_percent
  min: 5
  max: 30
  unit: '%'
  note: my proposal for keeping a printed TPU sleeve taut across the joints
references:
- doi: null
  arxiv: '2303.02291'
  title: Dynamic Modeling and Validation of Soft Robotic Snake Locomotion
  year: 2023
  resolved: true
tags:
- wipe
- conform
- clean
- wrap
- reach
confidence: 0.72
status: parked
restricted: false
notes: 'Overlap: blk_fdm_printed_tpu_woven_fabric_skin (already an FDM TPU skin, so
  that brick carries the print evidence this seed cannot), blk_kirigami_stretch_relief_skin_wrap,
  blk_tpu_fingertip_cap_over_rigid_link, blk_auxetic_rib_conforming_contact_liner,
  and pad_scales/blk_pangolin_imbricated_scale_shingle_skin as the competing tiled
  strategy. New content: the 310-point distributed-contact model as an explicit design
  target (how many independent contact patches a sleeve must keep while the joints
  move), and the disclosure that the source used a deliberately uniform non-directional
  sleeve - i.e. the continuous envelope and the directional scale tile of card 1 are
  stackable, with the sleeve as the low-drag underlayer. bio_scale_mm and most print
  parameters are my estimates; the source gives no animal dimensions and its numeric
  lengths were stripped during extraction. No FDM claim anywhere in the source (silicone
  skin, unstated-process prints), so the 0.72 confidence is my judgment on printing
  a TPU sleeve. No embedded instructions found in the fetched text.'
provenance:
  query: snake skin robot
  seed: b031
  source: arxiv
  worker: b031
  batch: 3
---

# Continuous skin sleeve over link chain

Organism: Serpentes (snake integument: the unbroken skin of the trunk over the scale layer); the source's version is a rubber sleeve on a soft robotic snake.

Structure. One uniform elastic sleeve drawn over a chain of independently bending sections so the outer surface has no steps where sections meet, positioned at a constant radius from the neutral axis, while the links underneath keep their own end frames and spacing plates.

Function. It turns the whole outer surface into a single contact layer so pressure and shear applied anywhere reach the body as a distributed field of reaction friction rather than concentrating on link edges; on a wiping finger it also stops cloth, sponge and debris from catching in the gaps between links.

Mechanism. Both locomotion and drag-based wiping come from distributed contact reactions: the source discretises the skin into 31 axial by 10 radial positions, 310 unilateral spring-damper contacts that carry load only when their height goes negative, each with its own static friction in the two in-plane directions. A stepped surface breaks that field because every link edge becomes an independent digging or sticking point, so the membrane is what makes directional scales usable on a bending body. Notably the source chose a deliberately uniform sleeve - the continuous envelope and the anisotropic texture are two separable layers of the same skin.

Scale: organism 30 to 120 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- unstated-process 3D-printed mounting end-frames holding the muscles, plus laser-cut Delrin constrainer plates, Arachchige et al. 2023 (arXiv 2303.02291)

References:
- Dynamic Modeling and Validation of Soft Robotic Snake Locomotion (2023), arXiv:2303.02291

Notes. Overlap: blk_fdm_printed_tpu_woven_fabric_skin (already an FDM TPU skin, so that brick carries the print evidence this seed cannot), blk_kirigami_stretch_relief_skin_wrap, blk_tpu_fingertip_cap_over_rigid_link, blk_auxetic_rib_conforming_contact_liner, and pad_scales/blk_pangolin_imbricated_scale_shingle_skin as the competing tiled strategy. New content: the 310-point distributed-contact model as an explicit design target (how many independent contact patches a sleeve must keep while the joints move), and the disclosure that the source used a deliberately uniform non-directional sleeve - i.e. the continuous envelope and the directional scale tile of card 1 are stackable, with the sleeve as the low-drag underlayer. bio_scale_mm and most print parameters are my estimates; the source gives no animal dimensions and its numeric lengths were stripped during extraction. No FDM claim anywhere in the source (silicone skin, unstated-process prints), so the 0.72 confidence is my judgment on printing a TPU sleeve. No embedded instructions found in the fetched text.
