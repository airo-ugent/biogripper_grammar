---
id: blk_water_immersion_fingertip_wrinkle_treads
name: Water-immersion fingertip wrinkle treads
organism: Homo sapiens (wrinkled finger-pad skin; a neurally mediated vasoconstriction
  response, not a passive soak effect)
structure: Prolonged immersion breaks the pad surface into an array of raised bands
  separated by valleys, running across the contact face like tyre treads, produced
  by constriction of the sub-epidermal blood vessels after water enters the sweat
  pores.
function: It distributes water away from the contact so a wet object can be held with
  no more grip force than the same object dry, and the response is confined to the
  finger pads and toes.
mechanism: In a grip-force tracking task the raised bands land on drier peaks while
  the valleys collect and export the water film, so friction recovers without extra
  normal force. Across 516 analysed participants the grip:load force ratio was significantly
  higher for wet non-wrinkled fingers than for dry, while wrinkled fingers were statistically
  indistinguishable from dry; grip-force ramp rates were intermediate for the wrinkly
  condition. The response needs autonomic innervation and comes on readily around
  40 C in a bath.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- pneumatic
parameters:
- name: tread groove spacing
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed; the source gives no wrinkle wavelength, only that grooves run across
    the pad
- name: tread groove depth
  min: 0.3
  max: 1.0
  unit: mm
  note: proposed; must survive a full pad squeeze against a smooth shell
- name: land fraction of the face
  min: 0.3
  max: 0.6
  unit: fraction
  note: proposed from the contact-area penalty in the Warman and Ennos result
- name: trigger water temperature
  min: 30
  max: 40
  unit: C
  note: 'source: experiment bath 30 C; vasoconstriction occurs most readily near 40
    C'
- name: immersion time to onset
  min: 5
  max: 30
  unit: min
  note: 'source: participants soaked until visibly wrinkled to the experimenter''s
    satisfaction; no fixed duration reported'
- name: load range in the task
  min: 0.5
  max: 2.0
  unit: N
  note: source target forces for grip:load measurement
- name: grip force saving on a wet target
  min: 0.1
  max: 0.3
  unit: fraction of grip:load ratio
  note: proposed magnitude; the source reports the direction and significance of the
    effect, not a normalised saving
references:
- doi: 10.1371/journal.pone.0253185
  arxiv: null
  title: Water-immersion finger-wrinkling improves grip efficiency in handling wet
    objects
  year: 2021
  resolved: true
tags:
- adhere
- grasp
- conform
- wipe
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: same drainage job as blk_torrent_frog_toe_pad_drainage_channels,
  blk_tree_frog_hexagonal_drainage_pad, blk_elongated_hexagonal_wet_drainage_pockets
  and the tread geometry of blk_gecko_directional_micro_wedge_traction_tread, and
  shares the furrow lattice with the fingerprint card above. What is distinct here
  is that the tread is SWITCHABLE: the pad is smooth when dry and grooved only when
  wet, which is a mechanism class the static frog and fingerprint geometries do not
  cover. Two printed routes: (a) a swellable or porous skin that buckles into parallel
  ridges after soaking, permanently grooved once wet, or (b) an elastomeric pad over
  printed ribs that only reach the surface when an inflatable or tendon-loaded sub-layer
  bulges the matrix, hence pneumatic in actuation. Caution: the biological cause is
  sympathetic vasoconstriction, which is not reproducible in a print, so only the
  tread geometry and its measured grip:load benefit transfer. No print evidence in
  the source; the class FDM requirement is unmet. The grip:load saving is the number
  worth measuring on a printed pad, and the source''s own protocol (instrumented grip
  and load cells, 0.5 to 2 N ramp) is directly reusable as an acceptance test.'
provenance:
  query: fingerprint ridges friction wet grip
  seed: g023
  source: openalex
  worker: g023
  batch: 3
---

# Water-immersion fingertip wrinkle treads

Organism: Homo sapiens (wrinkled finger-pad skin; a neurally mediated vasoconstriction response, not a passive soak effect).

Structure. Prolonged immersion breaks the pad surface into an array of raised bands separated by valleys, running across the contact face like tyre treads, produced by constriction of the sub-epidermal blood vessels after water enters the sweat pores.

Function. It distributes water away from the contact so a wet object can be held with no more grip force than the same object dry, and the response is confined to the finger pads and toes.

Mechanism. In a grip-force tracking task the raised bands land on drier peaks while the valleys collect and export the water film, so friction recovers without extra normal force. Across 516 analysed participants the grip:load force ratio was significantly higher for wet non-wrinkled fingers than for dry, while wrinkled fingers were statistically indistinguishable from dry; grip-force ramp rates were intermediate for the wrinkly condition. The response needs autonomic innervation and comes on readily around 40 C in a bath.

Scale: organism 10 to 25 mm; proposed brick 20 to 45 mm.

References:
- Water-immersion finger-wrinkling improves grip efficiency in handling wet objects (2021), doi:10.1371/journal.pone.0253185

Notes. OVERLAP: same drainage job as blk_torrent_frog_toe_pad_drainage_channels, blk_tree_frog_hexagonal_drainage_pad, blk_elongated_hexagonal_wet_drainage_pockets and the tread geometry of blk_gecko_directional_micro_wedge_traction_tread, and shares the furrow lattice with the fingerprint card above. What is distinct here is that the tread is SWITCHABLE: the pad is smooth when dry and grooved only when wet, which is a mechanism class the static frog and fingerprint geometries do not cover. Two printed routes: (a) a swellable or porous skin that buckles into parallel ridges after soaking, permanently grooved once wet, or (b) an elastomeric pad over printed ribs that only reach the surface when an inflatable or tendon-loaded sub-layer bulges the matrix, hence pneumatic in actuation. Caution: the biological cause is sympathetic vasoconstriction, which is not reproducible in a print, so only the tread geometry and its measured grip:load benefit transfer. No print evidence in the source; the class FDM requirement is unmet. The grip:load saving is the number worth measuring on a printed pad, and the source's own protocol (instrumented grip and load cells, 0.5 to 2 N ramp) is directly reusable as an acceptance test.
