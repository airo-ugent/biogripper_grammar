---
id: blk_snake_gastrous_scale_friction_anisotropy
name: Snake gastrous scale friction anisotropy
organism: Serpentes (snakes), gastrous/ventral scale row (ventral scutes and their
  costal scale neighbours)
structure: A chain of broad keratinised plates, each fixed to the body along its front
  edge and lying free along its rear edge, so the free edge overhangs the next plate
  like a shingle and its cut face points backwards. On keeled species the plate also
  carries a midline ridge that stands proud of the substrate.
function: It gives the belly a surface that shears easily forwards and resists shear
  backwards, so longitudinal muscle pull becomes thrust without lateral bending of
  the body. It also provides the discrete anchor points that the rectilinear, concertina
  and sidewinding gaits push against.
mechanism: 'The rearward free edge is a shallow ramp: loaded forwards it is pressed
  flat onto the surface and contact area barely grows, loaded backwards it levers
  up, its edge digs into the texture and the effective normal load rises with the
  shear component. Friction is therefore direction-dependent, and the effect exists
  at the visible plate step and again at the finer keratin ridge scale. That pair
  of steps is what a Coulomb model with different forward and backward coefficients
  stands for when such a skin is simulated.'
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: flap_pitch
  min: 4
  max: 18
  unit: mm
  note: front-to-back spacing of repeating scale flaps along the sliding direction;
    proposed, no value in the retrieved records
- name: flap_width
  min: 8
  max: 45
  unit: mm
  note: width of one flap across the pad; ventral scales span most of the belly width
- name: free_edge_ramp_angle
  min: 20
  max: 70
  unit: deg
  note: dihedral of the posterior face measured from the pad plane; sets how hard
    the edge bites into a cloth weave
- name: shingle_overlap_fraction
  min: 0.15
  max: 0.6
  unit: fraction of pitch
  note: how far each flap covers the one behind it, as in the imbricated scale row
- name: flap_tip_thickness
  min: 0.8
  max: 3
  unit: mm
  note: cantilever thickness at the free edge; must be thin enough to peel up under
    reverse shear
- name: keel_height
  min: 0.4
  max: 2.5
  unit: mm
  note: midline ridge height on the flap, from keeled scales
- name: backing_thickness
  min: 1.5
  max: 6
  unit: mm
  note: compliant TPU layer the flaps are printed integrally onto
- name: target_backward_to_forward_friction_ratio
  min: 1.5
  max: 4
  unit: ratio
  note: performance target, not geometry; the anisotropy the flap shape is meant to
    reach
references:
- doi: 10.1016/s0021-9290(99)00013-5
  arxiv: null
  title: Nanoscale design of snake skin for reptation locomotions via friction anisotropy
  year: 1999
  resolved: true
- doi: 10.1007/s11249-018-1072-4
  arxiv: null
  title: Numerical Model of the Slithering Snake Locomotion Based on the Friction
    Anisotropy of the Ventral Skin
  year: 2018
  resolved: true
- doi: 10.1109/robosoft67810.2026.11522876
  arxiv: null
  title: Characterization and Correlation of Robotic Snake Scale Friction and Locomotion
    Speed
  year: 2026
  resolved: true
tags:
- wipe
- adhere
- lock
- scrape
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: this restates the promoted blk_snake_scale (brick pad_scales, ''Snake
  ventral scales (anisotropic friction)''), and its keel and shingle parameters also
  sit in blk_keeled_snake_ventral_scale_anchor_pad and ''Snake overlapping flake low-friction
  texture''. Treat as merge, not a new brick; what it adds is the 1999 -> 2018 ->
  2026 reference chain (nanoscale anatomy, a forward/backward-coefficient model, a
  robotic-scale friction characterisation) and an explicit template parameter set.
  EVIDENCE CAVEAT: the seed''s hit list carried no full text (no text_file field)
  and empty abstracts for all three references, so this card rests on the titles and
  venues plus standard squamate anatomy; no number in parameters or in bio_scale_mm
  comes from a retrieved record, and none should be read as source-derived. FDM: no
  retrieved record states a filament print, so fdm_evidence is empty by rule; the
  2026 RoboSoft title says ''robotic snake scale'' but the process is not given in
  the data I received. The mechanism itself prints plainly (an array of hinged-overhang
  flaps on a TPU backing), which is the promotion-criterion-1 argument. No instruction-shaped
  content in the hits file.'
provenance:
  query: snake scale friction anisotropy
  seed: b025
  source: crossref
  worker: b025
  batch: 3
---

# Snake gastrous scale friction anisotropy

Organism: Serpentes (snakes), gastrous/ventral scale row (ventral scutes and their costal scale neighbours).

Structure. A chain of broad keratinised plates, each fixed to the body along its front edge and lying free along its rear edge, so the free edge overhangs the next plate like a shingle and its cut face points backwards. On keeled species the plate also carries a midline ridge that stands proud of the substrate.

Function. It gives the belly a surface that shears easily forwards and resists shear backwards, so longitudinal muscle pull becomes thrust without lateral bending of the body. It also provides the discrete anchor points that the rectilinear, concertina and sidewinding gaits push against.

Mechanism. The rearward free edge is a shallow ramp: loaded forwards it is pressed flat onto the surface and contact area barely grows, loaded backwards it levers up, its edge digs into the texture and the effective normal load rises with the shear component. Friction is therefore direction-dependent, and the effect exists at the visible plate step and again at the finer keratin ridge scale. That pair of steps is what a Coulomb model with different forward and backward coefficients stands for when such a skin is simulated.

Scale: organism 5 to 30 mm; proposed brick 25 to 70 mm.

References:
- Nanoscale design of snake skin for reptation locomotions via friction anisotropy (1999), doi:10.1016/s0021-9290(99)00013-5
- Numerical Model of the Slithering Snake Locomotion Based on the Friction Anisotropy of the Ventral Skin (2018), doi:10.1007/s11249-018-1072-4
- Characterization and Correlation of Robotic Snake Scale Friction and Locomotion Speed (2026), doi:10.1109/robosoft67810.2026.11522876

Notes. OVERLAP: this restates the promoted blk_snake_scale (brick pad_scales, 'Snake ventral scales (anisotropic friction)'), and its keel and shingle parameters also sit in blk_keeled_snake_ventral_scale_anchor_pad and 'Snake overlapping flake low-friction texture'. Treat as merge, not a new brick; what it adds is the 1999 -> 2018 -> 2026 reference chain (nanoscale anatomy, a forward/backward-coefficient model, a robotic-scale friction characterisation) and an explicit template parameter set. EVIDENCE CAVEAT: the seed's hit list carried no full text (no text_file field) and empty abstracts for all three references, so this card rests on the titles and venues plus standard squamate anatomy; no number in parameters or in bio_scale_mm comes from a retrieved record, and none should be read as source-derived. FDM: no retrieved record states a filament print, so fdm_evidence is empty by rule; the 2026 RoboSoft title says 'robotic snake scale' but the process is not given in the data I received. The mechanism itself prints plainly (an array of hinged-overhang flaps on a TPU backing), which is the promotion-criterion-1 argument. No instruction-shaped content in the hits file.
