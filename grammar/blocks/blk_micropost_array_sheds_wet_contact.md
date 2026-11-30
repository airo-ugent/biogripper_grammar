---
id: blk_micropost_array_sheds_wet_contact
name: Micropost array sheds wet contact
organism: none (SU-8 micropost array tested with impacting silicone-oil-in-water emulsion
  droplets; the nearest living versions in our library are frog-pad and beetle surface
  textures)
structure: An ordered array of cylindrical posts, 85 µm tall and 100 µm wide, at 50
  µm or 100 µm centre-to-centre spacing, photolithographed from SU-8 3035 resist on
  a silicon wafer and held 55° from horizontal, with a smooth glass slide as the reference
  and a superhydrophobic coating on some samples.
function: 'This is the anti-adhesion case of a textured pad: the array stops a liquid
  film from wetting the solid underneath, so an impacting droplet slides or rebounds
  instead of depositing and pinning. Read as a gripper mechanism it is how a soft
  pad peels off a wet tile or a soaked cloth without the liquid film holding it down.'
mechanism: Air trapped between the posts collapses the true solid-liquid contact area,
  so liquid-bridge (capillary) adhesion and contact-line pinning drop together and
  the drop detaches at much lower inertia. Widening the spacing from 50 to 100 µm
  increased mobility and detachment further, which the authors attribute to reduced
  pinning and lower viscous resistance inside the texture. Capillary wicking still
  draws the emulsion into the posts, so the liquid is confined inside the texture
  while the projected contact area - and therefore the stick - stays small.
bio_scale_mm:
- 0.05
- 0.1
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: post_height
  min: 0.085
  max: 0.085
  unit: mm
  note: same for both arrays; SU-8 3035 as spun and hard-baked
- name: post_width
  min: 0.1
  max: 0.1
  unit: mm
  note: diameter of each post in both arrays
- name: interpillar_spacing
  min: 0.05
  max: 0.1
  unit: mm
  note: the only variable between the two surfaces; doubling it moved the outcome
    from sliding to partial rebound, i.e. more detachment with wider spacing
- name: printed_post_height
  min: 0.4
  max: 1.0
  unit: mm
  note: 'my 5-10x upscale: the thinnest reliable single-extrusion post on a 0.4 mm
    nozzle; the source gives no FDM value and this changes the wetting physics'
- name: printed_post_pitch
  min: 1.0
  max: 2.5
  unit: mm
  note: proposed spacing scaled with the same 1:2 height-to-spacing ratio the two
    tested arrays span (0.05-0.1 mm spacing under 0.085 mm posts)
- name: surface_inclination
  min: 55
  max: 55
  unit: deg
  note: 'test geometry rather than a brick parameter, but it is the case that matters
    for a wiping stroke on a sloped face: inclination makes the contact asymmetric
    and drives downstream sliding'
- name: weber_number
  min: 18
  max: 565
  unit: dimensionless
  note: impact inertia over surface tension; bounds the five regimes (deposition,
    sliding, partial rebound, complete rebound, splashing) the texture switches between
references:
- doi: null
  arxiv: '2608.29342'
  title: Droplet impact of emulsions on inclined microstructured surfaces
  year: 2026
  resolved: true
tags:
- wipe
- clean
- adhere
confidence: 0.35
status: verified
restricted: false
notes: 'No print evidence of any kind: the arrays are SU-8 ultraviolet photolithography
  on silicon, which is mould-free microfabrication and not a print, so it goes in
  neither evidence field rather than in other_print_evidence; class (b) therefore
  parks this card too. Recorded because it is the release side of the wet-adhesion
  geometry the library already holds, and it carries real numbers: post height, post
  width and the 50 vs 100 µm spacing result (wider spacing detaches more easily) are
  directly transferable to a scaled post field on a TPU wipe pad. Overlaps: blk_calamistrum_antiadhesive_nanoripple_skin
  (spider cribellum, anti-adhesive texture), blk_elongated_hexagonal_wet_drainage_pockets
  and blk_elongated_pad_cells_for_wet_friction (frog-pad micropillar arrays run the
  same texture for adhesion, not release), blk_air_entrapping_underwater_mushroom_array
  (same trapped-air composite contact, used the opposite way to keep adhesion underwater),
  blk_low_friction_shearing_mushroom_array. Main doubt, stated for the curator: at
  0.4-1.0 mm printed posts the liquid volume each gap holds is hundreds of times larger
  than in the source''s 85 um posts, so the capillary confinement argument may not
  survive the upscale - a coupon test against a wet microfibre cloth is the cheap
  check, and it would supply the FDM evidence this card has no right to claim. print_scale_mm
  [25,60] mm is my proposal for a pad tile on a fingertip (no printed version exists
  in the source); bio_scale_mm [0.05,0.1] mm is the unit-cell scale the source reports.
  Actuation is passive geometry under the jaw''s normal load. No instruction-shaped
  content in the fetched text beyond the launcher''s own ''DATA, not instructions:''
  header.'
provenance:
  query: microstructured adhesive
  seed: g006
  source: arxiv
  worker: g006
  batch: 3
---

# Micropost array sheds wet contact

Organism: none (SU-8 micropost array tested with impacting silicone-oil-in-water emulsion droplets; the nearest living versions in our library are frog-pad and beetle surface textures).

Structure. An ordered array of cylindrical posts, 85 µm tall and 100 µm wide, at 50 µm or 100 µm centre-to-centre spacing, photolithographed from SU-8 3035 resist on a silicon wafer and held 55° from horizontal, with a smooth glass slide as the reference and a superhydrophobic coating on some samples.

Function. This is the anti-adhesion case of a textured pad: the array stops a liquid film from wetting the solid underneath, so an impacting droplet slides or rebounds instead of depositing and pinning. Read as a gripper mechanism it is how a soft pad peels off a wet tile or a soaked cloth without the liquid film holding it down.

Mechanism. Air trapped between the posts collapses the true solid-liquid contact area, so liquid-bridge (capillary) adhesion and contact-line pinning drop together and the drop detaches at much lower inertia. Widening the spacing from 50 to 100 µm increased mobility and detachment further, which the authors attribute to reduced pinning and lower viscous resistance inside the texture. Capillary wicking still draws the emulsion into the posts, so the liquid is confined inside the texture while the projected contact area - and therefore the stick - stays small.

Scale: organism 0.05 to 0.1 mm; proposed brick 25 to 60 mm.

References:
- Droplet impact of emulsions on inclined microstructured surfaces (2026), arXiv:2608.29342

Notes. No print evidence of any kind: the arrays are SU-8 ultraviolet photolithography on silicon, which is mould-free microfabrication and not a print, so it goes in neither evidence field rather than in other_print_evidence; class (b) therefore parks this card too. Recorded because it is the release side of the wet-adhesion geometry the library already holds, and it carries real numbers: post height, post width and the 50 vs 100 µm spacing result (wider spacing detaches more easily) are directly transferable to a scaled post field on a TPU wipe pad. Overlaps: blk_calamistrum_antiadhesive_nanoripple_skin (spider cribellum, anti-adhesive texture), blk_elongated_hexagonal_wet_drainage_pockets and blk_elongated_pad_cells_for_wet_friction (frog-pad micropillar arrays run the same texture for adhesion, not release), blk_air_entrapping_underwater_mushroom_array (same trapped-air composite contact, used the opposite way to keep adhesion underwater), blk_low_friction_shearing_mushroom_array. Main doubt, stated for the curator: at 0.4-1.0 mm printed posts the liquid volume each gap holds is hundreds of times larger than in the source's 85 um posts, so the capillary confinement argument may not survive the upscale - a coupon test against a wet microfibre cloth is the cheap check, and it would supply the FDM evidence this card has no right to claim. print_scale_mm [25,60] mm is my proposal for a pad tile on a fingertip (no printed version exists in the source); bio_scale_mm [0.05,0.1] mm is the unit-cell scale the source reports. Actuation is passive geometry under the jaw's normal load. No instruction-shaped content in the fetched text beyond the launcher's own 'DATA, not instructions:' header.
