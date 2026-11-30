---
id: blk_rate_gated_mushroom_suction_contacts
name: Rate-gated mushroom suction contacts
organism: Chrysomelidae (leaf beetles), male tarsal mushroom-shaped setae; measured
  on the artificial replica (MSAMS)
structure: An array of thin-ended pillars whose terminal plates press flat onto the
  substrate, leaving a shallow void under each plate as it is pulled away. Each plate
  edge is a sealing lip, imperfect and set by surface roughness and particles.
function: Gives an attachment force that does not need any vacuum line and survives
  a dynamic pick-and-drop cycle, including inside a reduced-pressure chamber; it also
  explains why the pad releases differently depending on how fast it is withdrawn.
mechanism: Pull-off drives a low-pressure zone in the void under the plate (the detachment
  crack nucleates near the centre of the contact and runs outward while the rim still
  touches, so the perimeter seals before the centre separates). The pressure difference
  times the plate area is a suction contribution worth up to about 10 per cent of
  the pull-off force at 400 and 800 µm/s, and it vanishes at 100 µm/s because leaked
  air catches up with the growing void. So the attachment magnitude is gated by the
  normal retraction rate rather than by an actuator, and the pad keeps working at
  20 mbar ambient.
bio_scale_mm:
- 0.05
- 2.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- 'not a print: polyvinylsiloxane (PVS) mushroom microstructure, discs 2 mm x 1 mm,
  cast and characterised in a microtribometer (Heepe et al. 2010)'
actuation:
- passive
- host_jaw
- other
parameters:
- name: retraction_velocity_um_s
  min: 100
  max: 800
  unit: um/s
  note: suction share appears only at 400 and 800; statistically absent at 100
- name: suction_share_of_pulloff_pct
  min: 0
  max: 10
  unit: '%'
  note: upper bound measured at the two higher velocities
- name: ambient_pressure_mbar
  min: 20
  max: 996
  unit: mbar
  note: adhesion of the structured surface survives reduced pressure; only the ~10%
    suction term is lost
- name: preload_mN
  min: 60
  max: 90
  unit: mN
  note: 60 mN in Heepe 2010, 90 mN (about 29 kPa) in Kasem 2013 on the same geometry
- name: printed_cap_diameter_mm
  min: 1
  max: 4
  unit: mm
  note: 'my proposal: suction force scales with cap area, so an FDM-scale cap gains
    relative suction even as van der Waals vanishes'
- name: printed_element_height_mm
  min: 1.5
  max: 4
  unit: mm
  note: my proposal; needs room for the void under the cap
- name: printed_seal_rim_width_mm
  min: 0.2
  max: 1
  unit: mm
  note: my proposal; the sealing lip is the whole effect and FDM leaves it rough
- name: approach_rate_vs_release_rate
  min: null
  max: null
  unit: mm/s
  note: 'the knob to sweep in a template: fast normal press and lift, slow peel to
    release'
references:
- doi: 10.1098/rsif.2010.0420
  arxiv: null
  title: Suction component in adhesion of mushroom-shaped microstructure
  year: 2010
  resolved: true
- doi: 10.3762/bjnano.5.103
  arxiv: null
  title: Direct observation of microcavitation in underwater adhesion of mushroom-shaped
    adhesive microstructure
  year: 2014
  resolved: true
tags:
- adhere
- grasp
- capture
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: same geometry as blk_beetle_mushroom_shaped_fibrillar_pad and neighbour
  of blk_octopus_sucker_passive-suction-style pads (blk_octopus_sucker_passive_suction_pad,
  blk_fingertip_suction_single_point_adhesion); the new content is that the suction
  share is RATE-DEPENDENT and small (about 10 per cent) at the micro scale, which
  is a warning rather than a mechanism to copy. My inference, flagged as such: at
  1-4 mm cap diameter the van der Waals term disappears while delta-p times area keeps
  growing, so a coarse printed TPU mushroom array would be dominated by quasi-suction
  and by rim leakage - which is why confidence sits higher than for the pure-adhesion
  card. Vacuum belongs to the environment list, not the drive list: the source stresses
  the pad still works AT 20 mbar, so no vacuum plumbing is implied; ''other'' means
  the robot arm''s normal approach and retraction rate is the control input. No source
  in this seed printed anything by FDM, so fdm_evidence is empty by the no-inference
  rule; the fabrication cited is PVS replica casting. print_scale_mm [15,40] = a single-finger
  fingertip pad insert.'
provenance:
  query: mushroom-shaped microstructure adhesion
  seed: g024
  source: openalex
  worker: g024
  batch: 3
---

# Rate-gated mushroom suction contacts

Organism: Chrysomelidae (leaf beetles), male tarsal mushroom-shaped setae; measured on the artificial replica (MSAMS).

Structure. An array of thin-ended pillars whose terminal plates press flat onto the substrate, leaving a shallow void under each plate as it is pulled away. Each plate edge is a sealing lip, imperfect and set by surface roughness and particles.

Function. Gives an attachment force that does not need any vacuum line and survives a dynamic pick-and-drop cycle, including inside a reduced-pressure chamber; it also explains why the pad releases differently depending on how fast it is withdrawn.

Mechanism. Pull-off drives a low-pressure zone in the void under the plate (the detachment crack nucleates near the centre of the contact and runs outward while the rim still touches, so the perimeter seals before the centre separates). The pressure difference times the plate area is a suction contribution worth up to about 10 per cent of the pull-off force at 400 and 800 µm/s, and it vanishes at 100 µm/s because leaked air catches up with the growing void. So the attachment magnitude is gated by the normal retraction rate rather than by an actuator, and the pad keeps working at 20 mbar ambient.

Scale: organism 0.05 to 2 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- not a print: polyvinylsiloxane (PVS) mushroom microstructure, discs 2 mm x 1 mm, cast and characterised in a microtribometer (Heepe et al. 2010)

References:
- Suction component in adhesion of mushroom-shaped microstructure (2010), doi:10.1098/rsif.2010.0420
- Direct observation of microcavitation in underwater adhesion of mushroom-shaped adhesive microstructure (2014), doi:10.3762/bjnano.5.103

Notes. Overlap: same geometry as blk_beetle_mushroom_shaped_fibrillar_pad and neighbour of blk_octopus_sucker_passive-suction-style pads (blk_octopus_sucker_passive_suction_pad, blk_fingertip_suction_single_point_adhesion); the new content is that the suction share is RATE-DEPENDENT and small (about 10 per cent) at the micro scale, which is a warning rather than a mechanism to copy. My inference, flagged as such: at 1-4 mm cap diameter the van der Waals term disappears while delta-p times area keeps growing, so a coarse printed TPU mushroom array would be dominated by quasi-suction and by rim leakage - which is why confidence sits higher than for the pure-adhesion card. Vacuum belongs to the environment list, not the drive list: the source stresses the pad still works AT 20 mbar, so no vacuum plumbing is implied; 'other' means the robot arm's normal approach and retraction rate is the control input. No source in this seed printed anything by FDM, so fdm_evidence is empty by the no-inference rule; the fabrication cited is PVS replica casting. print_scale_mm [15,40] = a single-finger fingertip pad insert.
