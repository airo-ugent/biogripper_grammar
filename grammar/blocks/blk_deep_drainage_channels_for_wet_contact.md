---
id: blk_deep_drainage_channels_for_wet_contact
name: Deep drainage channels for wet contact
organism: Litoria caerulea (White's tree frog) adhesive toe pad
structure: Pad skin that is a close-packed field of hexagonal epidermal cells, each
  studded with peg-like protrusions and separated by deep grooves into which the mucus
  glands open. The pad is permanently and completely wetted with watery mucus held
  in those grooves.
function: 'It lets the frog cling under its own fluid film: the grooves store and
  shed secreted mucus so the peg-studded cell tops can still reach the substrate instead
  of the pad floating on a lubricating layer. That is what keeps a wet pad from being
  a slippery one.'
mechanism: 'Single-toe force measurements, laser-tweezer microrheometry of the mucus
  and interference reflection microscopy of the contact zone showed that attachment
  is not capillary and viscous alone - close contacts and boundary friction between
  the pad epidermis and the substrate carry a significant share of the force, and
  the regular microstructure is what makes those close contacts possible. So the design
  rule is geometric: channel volume and runout must exceed the fluid the interface
  will be served, or the joint becomes a lubricated one and shear capacity collapses.
  The 2026 replica states the same rule in print terms - micropillar arrays need a
  critical curvature/spacing range to keep draining, and with working channels gained
  about 40% transverse friction over a flat pad at films of 10 mg/cm2 and above.'
bio_scale_mm:
- 2.0
- 8.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- CMF-Pad micropillar arrays with drainage microchannels, prototype tested to 10,000
  wet contact cycles; material and process not stated in the abstract - Keju Ji et
  al., 2026
actuation:
- passive
- host_jaw
parameters:
- name: pad_diameter
  min: 20
  max: 45
  unit: mm
  note: fingertip-scale wet wiping pad; our choice
- name: channel_depth
  min: 1.5
  max: 6
  unit: mm
  note: the biological grooves are described only as deep; scaled to hold the fluid
    a wiping stroke delivers
- name: channel_depth_to_pillar_height_ratio
  min: 0.3
  max: 0.9
  unit: '-'
  note: proposed; below this the channels close under load and the pad loses boundary
    contact
- name: pillar_pitch
  min: 1
  max: 4
  unit: mm
  note: proposed spacing between contact cells; sets channel volume per unit area
- name: pillar_top_diameter
  min: 0.8
  max: 3
  unit: mm
  note: proposed; the solid contact fraction, the analogue of the hexagonal cell top
- name: channel_width
  min: 0.5
  max: 2
  unit: mm
  note: proposed; keep the gap wider than a printed bead so it cannot be bridged shut
- name: drainage_runout_length
  min: 2
  max: 10
  unit: mm
  note: unobstructed channel run to the pad edge; a closed cell of channel traps fluid
    instead of shedding it
- name: interfacial_liquid_dose
  min: 10
  max: null
  unit: mg/cm^2
  note: source threshold at which drainage pays off (2026 replica); the frog pad runs
    wetter than this permanently
references:
- doi: 10.1098/rsif.2006.0135
  arxiv: null
  title: 'Wet but not slippery: boundary friction in tree frog adhesive toe pads'
  year: 2006
  resolved: true
- doi: 10.26599/frict.2026.9441256
  arxiv: null
  title: Tree-frog inspired friction pads provide positive curved contact performance
    in wet environment
  year: 2026
  resolved: true
- doi: 10.1049/bsb2.12049
  arxiv: null
  title: Recent progress of tree frog toe pads inspired wet adhesive materials
  year: 2022
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Heaviest overlap of the four cards: same mechanism as blk_tree_frog_hexagonal_toe_pad_cells,
  blk_tree_frog_hexagonal_drainage_pad, blk_torrent_frog_toe_pad_drainage_channels,
  blk_elongated_hexagonal_wet_drainage_pockets, blk_mucus_channel_fluid_reservoir_pad
  and (for the pegs) blk_peg_studded_dimpled_pad_face. Its reason to exist is the
  number, not the shape: the drainage-threshold framing (a channel volume budget against
  a stated liquid dose of >=10 mg/cm2) plus 40% transverse friction and >90% retention
  at 10,000 cycles from the 2026 replica, which is what a printed template can actually
  be tuned against. Highest confidence of the set because 0.5-2 mm open grooves in
  TPU are trivially FDM-printable and the mechanism is a fluid-shunting one that does
  not depend on micron detail. Federle 2006 gives no dimensions in the abstract, so
  bio_scale_mm [2, 8] is my size-class estimate for a Litoria caerulea toe pad, not
  a source figure; print_scale_mm is our fingertip-pad convention.'
provenance:
  query: tree frog inspired wet friction
  seed: g029
  source: crossref
  worker: g029
  batch: 3
---

# Deep drainage channels for wet contact

Organism: Litoria caerulea (White's tree frog) adhesive toe pad.

Structure. Pad skin that is a close-packed field of hexagonal epidermal cells, each studded with peg-like protrusions and separated by deep grooves into which the mucus glands open. The pad is permanently and completely wetted with watery mucus held in those grooves.

Function. It lets the frog cling under its own fluid film: the grooves store and shed secreted mucus so the peg-studded cell tops can still reach the substrate instead of the pad floating on a lubricating layer. That is what keeps a wet pad from being a slippery one.

Mechanism. Single-toe force measurements, laser-tweezer microrheometry of the mucus and interference reflection microscopy of the contact zone showed that attachment is not capillary and viscous alone - close contacts and boundary friction between the pad epidermis and the substrate carry a significant share of the force, and the regular microstructure is what makes those close contacts possible. So the design rule is geometric: channel volume and runout must exceed the fluid the interface will be served, or the joint becomes a lubricated one and shear capacity collapses. The 2026 replica states the same rule in print terms - micropillar arrays need a critical curvature/spacing range to keep draining, and with working channels gained about 40% transverse friction over a flat pad at films of 10 mg/cm2 and above.

Scale: organism 2 to 8 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- CMF-Pad micropillar arrays with drainage microchannels, prototype tested to 10,000 wet contact cycles; material and process not stated in the abstract - Keju Ji et al., 2026

References:
- Wet but not slippery: boundary friction in tree frog adhesive toe pads (2006), doi:10.1098/rsif.2006.0135
- Tree-frog inspired friction pads provide positive curved contact performance in wet environment (2026), doi:10.26599/frict.2026.9441256
- Recent progress of tree frog toe pads inspired wet adhesive materials (2022), doi:10.1049/bsb2.12049

Notes. Heaviest overlap of the four cards: same mechanism as blk_tree_frog_hexagonal_toe_pad_cells, blk_tree_frog_hexagonal_drainage_pad, blk_torrent_frog_toe_pad_drainage_channels, blk_elongated_hexagonal_wet_drainage_pockets, blk_mucus_channel_fluid_reservoir_pad and (for the pegs) blk_peg_studded_dimpled_pad_face. Its reason to exist is the number, not the shape: the drainage-threshold framing (a channel volume budget against a stated liquid dose of >=10 mg/cm2) plus 40% transverse friction and >90% retention at 10,000 cycles from the 2026 replica, which is what a printed template can actually be tuned against. Highest confidence of the set because 0.5-2 mm open grooves in TPU are trivially FDM-printable and the mechanism is a fluid-shunting one that does not depend on micron detail. Federle 2006 gives no dimensions in the abstract, so bio_scale_mm [2, 8] is my size-class estimate for a Litoria caerulea toe pad, not a source figure; print_scale_mm is our fingertip-pad convention.
