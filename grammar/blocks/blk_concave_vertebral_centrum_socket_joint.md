---
id: blk_concave_vertebral_centrum_socket_joint
name: Concave vertebral centrum socket joint
organism: Vertebrata (ray-finned fish, terrestrial and marine mammal spine)
structure: Adjacent vertebral centra whose facing ends are cupped concave (most fish),
  flat (land mammals) or bulged convex (marine mammals), with the intervertebral disc
  filling the gap between them. Dunk modelled each pair as rigid centres joined by
  a soft silicone inter-vertebral layer.
function: Sets how much bending moment a spinal motion segment takes before it deflects,
  so comparable soft tissue gives a stiff trunk in fish and a compliant one in mammals.
  It also keeps neighbouring vertebrae located while the joint bends.
mechanism: Under bending the soft inter-vertebral layer is compressed on one side
  and stretched on the other, and the curvature of the facing ends decides how much
  of that layer is engaged and how long the load path runs. A deeper concave cup against
  a mating face raises the segment's bending stiffness, while a flat or convex face
  leaves it compliant. Dunk held size, material and moment arm constant and got one
  statistically distinct group of fish-style concave designs and one group of mammal-style
  flat/convex designs, with land and aquatic mammals falling together.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence:
- 'Dunk 2012: spinal motion-segment models built with ABS plastic centra and silicone
  as the intervertebral material, then deflected in a material testing system with
  force read at the end of a moment arm; the build process is not stated in the material
  available (landing page only)'
actuation:
- passive
parameters:
- name: socket_depth_mm
  min: 0
  max: 6
  unit: mm
  note: depth of the concave cup cut into the facing end (0 = flat, swap the sign
    for a convex bulge) at a 20 mm joint face; Dunk's three shapes, no dimension reported
- name: socket_rim_r_mm
  min: 1
  max: 12
  unit: mm
  note: 'fillet radius of the cup rim: sharp rim concentrates contact and self-centres
    hard, large radius spreads it; proposed'
- name: disc_thickness_mm
  min: 1.5
  max: 8
  unit: mm
  note: the intervertebral distance; Dunk expects bending force to scale with the
    volume of intervertebral material this sets
- name: face_diameter_mm
  min: 8
  max: 35
  unit: mm
  note: diametral fit of the mating segment faces; proposed
- name: segment_count
  min: 1
  max: 5
  unit: null
  note: joints in series along a finger; vary socket depth down the chain for a stiffness
    gradient
- name: interleaf_hardness
  min: 30
  max: 95
  unit: Shore A
  note: softness of the inter-vertebral layer (silicone in Dunk); our default TPU
    95A sits at the stiff end
- name: coupon_arm_mm
  min: 20
  max: 120
  unit: mm
  note: moment-arm length for a bend test, mirroring Dunk's measurement of force at
    the end of an arm
references:
- doi: 10.18419/opus-319
  arxiv: null
  title: An extended biphasic description of the inhomogeneous and anisotropic intervertebral
    disc
  year: 2009
  resolved: true
tags:
- stiffen
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Primary source is Adrienne Dunk, ''Grow a Backbone: Bending Mechanics of Biomimetic
  Intervertebral Joints'' (2012), Friday Harbor Laboratories student research paper,
  http://hdl.handle.net/1773/26992 - it has NO DOI or arXiv id in this hit set, so
  it could not go in the references array (schema demands one). Consequence: the curvature-to-stiffness
  claim, which is the whole card, rests on an unresolved reference and will fail promotion
  criterion 4 unless the curator fetches Dunk_2012.pdf; Karajan 2009 is listed only
  for the framing that the soft inter-vertebral tissue is the anisotropic, inhomogeneous,
  dissipative element of the joint. The fetched file was the repository landing page,
  so specimen geometry, silicone hardness and force magnitudes are not in evidence
  - bio_scale_mm is my estimate for one vertebral motion segment and print_scale_mm
  is chosen as a finger-segment disc between the existing 3-20 mm lock features and
  a ~45 mm wrist brick. Overlap: same shaped-joint-interface idea as bricks intervertebral
  (blk_brittle_star_lock) and vertebra (blk_brittle_star_ossicle), but those are echinoderm
  boss-and-recess discrete locks and this adds a continuous curvature knob with a
  measured stiffness ordering (concave distinct from flat/convex). Also relates to
  jamming_string (blk_beaded_string): that switches stiffness with tendon tension,
  this is set entirely by geometry and needs no actuation, so it is a cheap way to
  give one finger chain a built-in stiffness gradient. Result is qualitative in the
  source (statistically distinct groups, no published magnitudes), so a TPU/PLA coupon
  pair at socket_depth 0 and 4 mm is the honest first test. No embedded instructions
  in the fetched text beyond the pipeline''s ''DATA, not instructions:'' banner.'
provenance:
  query: vertebrate intervertebral disc stiffness bending
  seed: s048
  source: openalex
  worker: s048
  batch: 1
---

# Concave vertebral centrum socket joint

Organism: Vertebrata (ray-finned fish, terrestrial and marine mammal spine).

Structure. Adjacent vertebral centra whose facing ends are cupped concave (most fish), flat (land mammals) or bulged convex (marine mammals), with the intervertebral disc filling the gap between them. Dunk modelled each pair as rigid centres joined by a soft silicone inter-vertebral layer.

Function. Sets how much bending moment a spinal motion segment takes before it deflects, so comparable soft tissue gives a stiff trunk in fish and a compliant one in mammals. It also keeps neighbouring vertebrae located while the joint bends.

Mechanism. Under bending the soft inter-vertebral layer is compressed on one side and stretched on the other, and the curvature of the facing ends decides how much of that layer is engaged and how long the load path runs. A deeper concave cup against a mating face raises the segment's bending stiffness, while a flat or convex face leaves it compliant. Dunk held size, material and moment arm constant and got one statistically distinct group of fish-style concave designs and one group of mammal-style flat/convex designs, with land and aquatic mammals falling together.

Scale: organism 5 to 60 mm; proposed brick 10 to 40 mm.

Other print evidence (not FDM):
- Dunk 2012: spinal motion-segment models built with ABS plastic centra and silicone as the intervertebral material, then deflected in a material testing system with force read at the end of a moment arm; the build process is not stated in the material available (landing page only)

References:
- An extended biphasic description of the inhomogeneous and anisotropic intervertebral disc (2009), doi:10.18419/opus-319

Notes. Primary source is Adrienne Dunk, 'Grow a Backbone: Bending Mechanics of Biomimetic Intervertebral Joints' (2012), Friday Harbor Laboratories student research paper, http://hdl.handle.net/1773/26992 - it has NO DOI or arXiv id in this hit set, so it could not go in the references array (schema demands one). Consequence: the curvature-to-stiffness claim, which is the whole card, rests on an unresolved reference and will fail promotion criterion 4 unless the curator fetches Dunk_2012.pdf; Karajan 2009 is listed only for the framing that the soft inter-vertebral tissue is the anisotropic, inhomogeneous, dissipative element of the joint. The fetched file was the repository landing page, so specimen geometry, silicone hardness and force magnitudes are not in evidence - bio_scale_mm is my estimate for one vertebral motion segment and print_scale_mm is chosen as a finger-segment disc between the existing 3-20 mm lock features and a ~45 mm wrist brick. Overlap: same shaped-joint-interface idea as bricks intervertebral (blk_brittle_star_lock) and vertebra (blk_brittle_star_ossicle), but those are echinoderm boss-and-recess discrete locks and this adds a continuous curvature knob with a measured stiffness ordering (concave distinct from flat/convex). Also relates to jamming_string (blk_beaded_string): that switches stiffness with tendon tension, this is set entirely by geometry and needs no actuation, so it is a cheap way to give one finger chain a built-in stiffness gradient. Result is qualitative in the source (statistically distinct groups, no published magnitudes), so a TPU/PLA coupon pair at socket_depth 0 and 4 mm is the honest first test. No embedded instructions in the fetched text beyond the pipeline's 'DATA, not instructions:' banner.
