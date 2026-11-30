---
id: blk_limpet_home_scar_clamping_lock
name: Limpet home-scar clamping lock
organism: South African patellid limpets (Patella longicosta, P. cochlear, P. tabularis;
  large P. granatina and P. oculus as the aggressive case)
structure: Territorial limpets wear a shallow scallop, a home scar, into the rock
  at a fixed site, its outline matching the animal's own shell margin and foot rim.
  The seated animal is therefore a soft pad closing a rigid counterform that it made
  itself.
function: Retreating to the scar and remaining clamped in it is the standard defence
  of the territorial species against invertebrate predators such as starfish and gastropods,
  and it also fixes the animal's position and orientation between foraging trips.
  Re-seating into a prepared scar removes the search and alignment step that a limpet
  with no scar has to pay for on every rest.
mechanism: 'The scar does the geometric work first: it constrains translation and
  tilt, so only a small normal force is needed to seat the animal and the rim seal
  lands in the same place every time. The suction clamp of card 1 then finishes the
  job on a surface already contoured to the rim, so hold force per unit of applied
  normal force is higher than on plain rock. Larger P. granatina and P. oculus skip
  the scar and react aggressively, smashing the shell downwards hard enough to damage
  the predator, which is the same clamp drive used as a short high-force normal impulse.'
bio_scale_mm:
- 22.0
- 51.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: counterform_recess_diameter
  min: 40
  max: 90
  unit: mm
  note: matched to the 30-70 mm pad of the suction card plus the rim land; the sources
    do not give scar dimensions
- name: recess_depth
  min: 3
  max: 12
  unit: mm
  note: proposed; a scar is only deep enough to locate the shell margin, not to bury
    it
- name: seat_clearance
  min: 0.2
  max: 1.5
  unit: mm
  note: proposed printed tolerance between TPU pad and PETG or PLA counterform; must
    stay wide enough for a fluid film to drain on entry
- name: reseat_angular_tolerance
  min: 5
  max: 20
  unit: deg
  note: proposed; set by the recess wall angle that still admits the shell margin
- name: impulse_shell_mass_fraction
  min: 0.2
  max: 0.6
  unit: fraction of tip mass
  note: proposed ballast to make the smash-down impulse useful for releasing a stuck
    scraper edge; no mass or force is reported
references:
- doi: 10.1080/00445096.1978.11447624
  arxiv: null
  title: The Responses of South African Patellid Limpets to Invertebrate Predators
  year: 1978
  resolved: true
- doi: 10.17615/nb7w-fw67
  arxiv: null
  title: The Role of Suction in the Adhesion of Limpets
  year: 2021
  resolved: true
tags:
- lock
- conform
- adhere
- scrape
confidence: 0.5
status: verified
restricted: false
notes: 'Behaviour-only source: Branch 1978 describes retreat-to-scar and clamping
  and the downward shell smash, with no forces, scar dimensions or prints, so every
  parameter except the biological disc size is proposed and confidence sits at the
  geometry rather than a demonstration. Form-closure itself is trivially printable,
  which is why the score is not lower. Overlap: blk_brittle_star_lock (boss-and-recess)
  and blk_concave_vertebral_centrum_socket_joint are the closest existing bricks and
  both are interlocking segments, not a pad seated in a consumable counterform; this
  brick''s difference is that the recess is a sacrificial mould that also carries
  the suction seal, so a wiping tip could re-use a scar that has already conformed
  to a curved surface. Also overlaps the passive hold of blk_self_locking_tendon_clutch_power_off
  and blk_ratchet in that it holds with zero power, but here by seal plus form rather
  than a pawl. Same source adds one more mechanism I did not make a card of: Cellana
  capensis rolls its mantle upwards over the shell so a predator cannot attach, i.e.
  a soft skirt drawn over a hard shell, which reads as an over-moulded TPU skin over
  a PETG plate for wet scraping. Printed two-part pairing (pad plus scar) is the intended
  use here.'
provenance:
  query: limpet shell clamping foot
  seed: b043
  source: openalex
  worker: b043
  batch: 3
---

# Limpet home-scar clamping lock

Organism: South African patellid limpets (Patella longicosta, P. cochlear, P. tabularis; large P. granatina and P. oculus as the aggressive case).

Structure. Territorial limpets wear a shallow scallop, a home scar, into the rock at a fixed site, its outline matching the animal's own shell margin and foot rim. The seated animal is therefore a soft pad closing a rigid counterform that it made itself.

Function. Retreating to the scar and remaining clamped in it is the standard defence of the territorial species against invertebrate predators such as starfish and gastropods, and it also fixes the animal's position and orientation between foraging trips. Re-seating into a prepared scar removes the search and alignment step that a limpet with no scar has to pay for on every rest.

Mechanism. The scar does the geometric work first: it constrains translation and tilt, so only a small normal force is needed to seat the animal and the rim seal lands in the same place every time. The suction clamp of card 1 then finishes the job on a surface already contoured to the rim, so hold force per unit of applied normal force is higher than on plain rock. Larger P. granatina and P. oculus skip the scar and react aggressively, smashing the shell downwards hard enough to damage the predator, which is the same clamp drive used as a short high-force normal impulse.

Scale: organism 22 to 51 mm; proposed brick 40 to 90 mm.

References:
- The Responses of South African Patellid Limpets to Invertebrate Predators (1978), doi:10.1080/00445096.1978.11447624
- The Role of Suction in the Adhesion of Limpets (2021), doi:10.17615/nb7w-fw67

Notes. Behaviour-only source: Branch 1978 describes retreat-to-scar and clamping and the downward shell smash, with no forces, scar dimensions or prints, so every parameter except the biological disc size is proposed and confidence sits at the geometry rather than a demonstration. Form-closure itself is trivially printable, which is why the score is not lower. Overlap: blk_brittle_star_lock (boss-and-recess) and blk_concave_vertebral_centrum_socket_joint are the closest existing bricks and both are interlocking segments, not a pad seated in a consumable counterform; this brick's difference is that the recess is a sacrificial mould that also carries the suction seal, so a wiping tip could re-use a scar that has already conformed to a curved surface. Also overlaps the passive hold of blk_self_locking_tendon_clutch_power_off and blk_ratchet in that it holds with zero power, but here by seal plus form rather than a pawl. Same source adds one more mechanism I did not make a card of: Cellana capensis rolls its mantle upwards over the shell so a predator cannot attach, i.e. a soft skirt drawn over a hard shell, which reads as an over-moulded TPU skin over a PETG plate for wet scraping. Printed two-part pairing (pad plus scar) is the intended use here.
