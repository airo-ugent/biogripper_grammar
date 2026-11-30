---
id: blk_ladybird_hooked_tip_setae_pad_margin
name: Ladybird hooked-tip setae pad margin
organism: 'Harmonia axyridis (harlequin ladybird, Coleoptera: Coccinellidae)'
structure: 'Ventral tarsal attachment devices made of claws plus two fibrillar pads:
  pointed-tip setae whose endplate is usually hooked, spread in concentric bands over
  the marginal area of both the proximal and distal pads, and discoid-tip setae with
  a spoon-shaped, usually concave endplate filling the central area of each pad (absent
  centrally in the hind legs). The pretarsal claws are apically diverged hooks.'
function: 'One foot that works on almost any substrate the beetle meets: the central
  discs make close contact on smooth surfaces while the hooked marginal setae and
  the diverged claws catch rough, cracked and fibrous substrates.'
mechanism: Load is zoned rather than uniform - the smooth fibrillar centre relies
  on compliant contact adhesion, the marginal hooked tips engage surface asperities
  and fibres, and the claws take over entirely when roughness exceeds pad conformity.
  The fibrillar system is direction-dependent, so a pull away from the body engages
  the hooked tips and forward motion releases them. A pad whose elements differ in
  tip geometry tolerates both a waxy smooth cuticle and a hairy leaf without changing
  the attachment strategy.
bio_scale_mm:
- 0.3
- 2.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hooked_zone_fraction
  min: 0.2
  max: 0.5
  unit: fraction of pad radius
  note: proposal from the reported concentric marginal band of pointed/hooked setae;
    the source gives no band width
- name: pads_per_tarsus
  min: 2
  max: 2
  unit: count
  note: source names a proximal and a distal pad per tarsomere
- name: setal_tip_type_mix
  min: null
  max: null
  unit: ratio
  note: discoid central vs hooked marginal; qualitative in the source except that
    discoid tips drop out centrally on the hind legs
- name: fibril_directionality
  min: null
  max: null
  unit: deg
  note: a direction-dependent fibrillar pattern is reported but no tilt angle; set
    by trial in a printed brick
- name: printed_marginal_spike_height
  min: 1.5
  max: 4.0
  unit: mm
  note: proposal so an FDM rim of hooked spikes can catch fabric and foam; natural
    setae are tens of micrometres
- name: claw_divergence
  min: null
  max: null
  unit: deg
  note: '''apically diverged'' claws are described, no angle reported'
references:
- doi: 10.1080/19768354.2012.699003
  arxiv: null
  title: 'Microstructure of the biological attachment devices in the ladybug Harmonia
    axyridis (Coleoptera: Coccinellidae)'
  year: 2012
  resolved: true
tags:
- adhere
- lock
- capture
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_ladybird_beetle_tarsal_setae_pad (Coccinella septempunctata),
  blk_zoned_directional_tarsal_pads, blk_beetle_hairy_tarsal_adhesive_pad and blk_claw_hook_and_pad_substrate_switch.
  Adds a second coccinellid species and, more usefully, a concrete zoning rule for
  a printed tip: hooked spike tips in concentric marginal bands, flat/discoid contacts
  in the centre, and the same tip losing its central discs on the hind pair - i.e.
  a swappable pad family with the rim geometry held and the centre re-tuned per digit,
  which fits the pad_bristle / pad_microspine templates and blk_independently_sprung_hook_cassette.
  SEM descriptive study only: no print, no forces, no measured dimensions, so bio_scale_mm
  is inferred from the microstructural scale of a ladybird tarsus rather than reported,
  and every parameter without a number is flagged. FDM confidence is limited by the
  100x size gap between setal tips and a printable hook; the rim spikes must be coarse
  and would behave like a low-density hooked microspine array rather than true setae.'
provenance:
  query: hooked microstructure attachment
  seed: ro020
  source: openalex
  worker: ro020
  batch: 3
---

# Ladybird hooked-tip setae pad margin

Organism: Harmonia axyridis (harlequin ladybird, Coleoptera: Coccinellidae).

Structure. Ventral tarsal attachment devices made of claws plus two fibrillar pads: pointed-tip setae whose endplate is usually hooked, spread in concentric bands over the marginal area of both the proximal and distal pads, and discoid-tip setae with a spoon-shaped, usually concave endplate filling the central area of each pad (absent centrally in the hind legs). The pretarsal claws are apically diverged hooks.

Function. One foot that works on almost any substrate the beetle meets: the central discs make close contact on smooth surfaces while the hooked marginal setae and the diverged claws catch rough, cracked and fibrous substrates.

Mechanism. Load is zoned rather than uniform - the smooth fibrillar centre relies on compliant contact adhesion, the marginal hooked tips engage surface asperities and fibres, and the claws take over entirely when roughness exceeds pad conformity. The fibrillar system is direction-dependent, so a pull away from the body engages the hooked tips and forward motion releases them. A pad whose elements differ in tip geometry tolerates both a waxy smooth cuticle and a hairy leaf without changing the attachment strategy.

Scale: organism 0.3 to 2 mm; proposed brick 15 to 45 mm.

References:
- Microstructure of the biological attachment devices in the ladybug Harmonia axyridis (Coleoptera: Coccinellidae) (2012), doi:10.1080/19768354.2012.699003

Notes. Overlaps blk_ladybird_beetle_tarsal_setae_pad (Coccinella septempunctata), blk_zoned_directional_tarsal_pads, blk_beetle_hairy_tarsal_adhesive_pad and blk_claw_hook_and_pad_substrate_switch. Adds a second coccinellid species and, more usefully, a concrete zoning rule for a printed tip: hooked spike tips in concentric marginal bands, flat/discoid contacts in the centre, and the same tip losing its central discs on the hind pair - i.e. a swappable pad family with the rim geometry held and the centre re-tuned per digit, which fits the pad_bristle / pad_microspine templates and blk_independently_sprung_hook_cassette. SEM descriptive study only: no print, no forces, no measured dimensions, so bio_scale_mm is inferred from the microstructural scale of a ladybird tarsus rather than reported, and every parameter without a number is flagged. FDM confidence is limited by the 100x size gap between setal tips and a printable hook; the rim spikes must be coarse and would behave like a low-density hooked microspine array rather than true setae.
