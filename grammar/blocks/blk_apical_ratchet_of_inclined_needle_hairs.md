---
id: blk_apical_ratchet_of_inclined_needle_hairs
name: Apical ratchet of inclined needle hairs
organism: Cannabis sativa and other pubescent herbs with uniformly apically-directed
  needle-like non-glandular trichomes (Roridula, Rumex as the traction pair)
structure: Long, needle-like, unbranched, often mineralised hairs that all lie tilted
  in the same direction toward the organ apex rather than standing at random, tapering
  from a broad root to a sharp free tip, and reaching from micrometres to several
  centimetres in extreme forms such as cotton hairs.
function: 'The proposed role is a one-way guide that steers a walking herbivore toward
  the apex and eventually off the leaf, while the hair coat as a whole strongly changes
  traction: a highly pubescent Roridula surface and a smooth Rumex surface gave very
  different traction, with the glabrous surface close to plain glass.'
mechanism: Hairs inclined with the direction of travel bend out of the way under a
  sweeping limb, while hairs met against their slope stay stiff and present a barrier,
  so friction becomes strongly anisotropic and repeated contacts bias motion one way.
  The taper spreads bending along the shaft so a hair deflects elastically and snaps
  back rather than breaking. Effective one-way action needs the lay angle steep enough
  to be contacted at all, since hairs below about 30 degrees to the surface were not
  engaged by insects.
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hair lay angle from surface
  min: 30
  max: 90
  unit: deg
  note: under about 30 degrees the inclined hairs are never contacted and neither
    capture nor ratcheting happens (Pillemer and Tingey 1976, via Bar and Shtein 2019)
- name: hair length
  min: 0.005
  max: 65
  unit: mm
  note: the reported whole-trichome size span, unicellular hairs of a few um up to
    6.5 cm cotton hairs; a printed brick sits far inside this
- name: orientation uniformity toward apex
  min: null
  max: null
  unit: '%'
  note: long needle hairs point uniformly to the leaf apex in the described examples;
    the anisotropy is the whole point
- name: shaft taper
  min: null
  max: null
  unit: ratio
  note: tapered hairs deflect elastically along the shaft instead of failing at the
    base; no numeric taper ratio in the review
- name: field density
  min: null
  max: null
  unit: per mm2
  note: traction and capture rise with density then level off; density also sets whether
    the body contacts hairs at all
references:
- doi: 10.1139/cjb-2019-0144
  arxiv: null
  title: Plant trichomes and the biomechanics of defense in various systems, with
    Solanaceae as a model
  year: 2019
  resolved: true
- doi: 10.1038/s41598-018-29175-2
  arxiv: null
  title: 'Attachment ability of the polyphagous bug Nezara viridula (Heteroptera:
    Pentatomidae) to different host plant surfaces'
  year: 2018
  resolved: true
tags:
- wipe
- brush
- clean
- scrape
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: same mechanism family as blk_angled_bristle_array_anisotropic_friction,
  blk_backward_raked_setae_anchor_band, blk_tapered_rooted_hair_bristle_array and
  blk_density_graded_rabbit_filiform_bristle_field. What it adds for the library is
  a plant-side one-way field with a traction datum (pubescent versus glabrous surfaces,
  glabrous close to glass) and the angle threshold below which an inclined bristle
  simply is not contacted, which is the parameter that decides whether a wipe-sleeve''s
  ratchet works. Cleaning use: a directional hair sleeve on a finger or wrist that
  walks lint, crumbs and debris toward one side of the wipe stroke and releases it
  on the return, useful for corners and gaps. The ratchet steering function is explicitly
  a hypothesis still awaiting test in the review, so confidence is for the anisotropic-friction
  brick, not for the herbivore-guidance claim. No print evidence of any kind, so both
  print lists are empty; print_scale_mm (a 25-60 mm sleeve segment with hairs a few
  mm long, all laid the same way) is my own choice. bio_scale_mm spans the hairy organ
  region rather than a single hair; the hair itself is covered by the length parameter.'
provenance:
  query: plant trichome hooks insect attachment
  seed: o012
  source: openalex
  worker: o012
  batch: 2
---

# Apical ratchet of inclined needle hairs

Organism: Cannabis sativa and other pubescent herbs with uniformly apically-directed needle-like non-glandular trichomes (Roridula, Rumex as the traction pair).

Structure. Long, needle-like, unbranched, often mineralised hairs that all lie tilted in the same direction toward the organ apex rather than standing at random, tapering from a broad root to a sharp free tip, and reaching from micrometres to several centimetres in extreme forms such as cotton hairs.

Function. The proposed role is a one-way guide that steers a walking herbivore toward the apex and eventually off the leaf, while the hair coat as a whole strongly changes traction: a highly pubescent Roridula surface and a smooth Rumex surface gave very different traction, with the glabrous surface close to plain glass.

Mechanism. Hairs inclined with the direction of travel bend out of the way under a sweeping limb, while hairs met against their slope stay stiff and present a barrier, so friction becomes strongly anisotropic and repeated contacts bias motion one way. The taper spreads bending along the shaft so a hair deflects elastically and snaps back rather than breaking. Effective one-way action needs the lay angle steep enough to be contacted at all, since hairs below about 30 degrees to the surface were not engaged by insects.

Scale: organism 5 to 60 mm; proposed brick 25 to 60 mm.

References:
- Plant trichomes and the biomechanics of defense in various systems, with Solanaceae as a model (2019), doi:10.1139/cjb-2019-0144
- Attachment ability of the polyphagous bug Nezara viridula (Heteroptera: Pentatomidae) to different host plant surfaces (2018), doi:10.1038/s41598-018-29175-2

Notes. Overlap: same mechanism family as blk_angled_bristle_array_anisotropic_friction, blk_backward_raked_setae_anchor_band, blk_tapered_rooted_hair_bristle_array and blk_density_graded_rabbit_filiform_bristle_field. What it adds for the library is a plant-side one-way field with a traction datum (pubescent versus glabrous surfaces, glabrous close to glass) and the angle threshold below which an inclined bristle simply is not contacted, which is the parameter that decides whether a wipe-sleeve's ratchet works. Cleaning use: a directional hair sleeve on a finger or wrist that walks lint, crumbs and debris toward one side of the wipe stroke and releases it on the return, useful for corners and gaps. The ratchet steering function is explicitly a hypothesis still awaiting test in the review, so confidence is for the anisotropic-friction brick, not for the herbivore-guidance claim. No print evidence of any kind, so both print lists are empty; print_scale_mm (a 25-60 mm sleeve segment with hairs a few mm long, all laid the same way) is my own choice. bio_scale_mm spans the hairy organ region rather than a single hair; the hair itself is covered by the length parameter.
