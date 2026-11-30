---
id: blk_primate_friction_ridge_moisture_pad
name: Primate friction-ridge moisture pad
organism: Primates (Homo sapiens finger pads; same ridge skin in koalas)
structure: Raised keratinised ridges 0.2 to 0.7 mm wide and 0.1 to 0.4 mm high run
  in looping rows over the finger pad and carry the sweat-duct pores. The recessed
  furrows between them form a connected channel network, and double rows of dermal
  papillae sit in the dermis beneath the furrow lines.
function: Holds the surface keratin at the hydration that gives maximum friction.
  Sweat occluded under the pad plasticises the keratin, while excess water is wicked
  away into the furrows, so a fluid film never lifts the pad off a smooth wet surface.
mechanism: 'Soft-pad friction on a smooth target is set by real contact area and by
  the shear strength of whatever film is in the interface, so a thin water layer can
  produce hydrodynamic slip and catastrophic loss of grip. The furrow network acts
  as a microfluidic channel array that drains and evaporates that layer while the
  crests carry the load. Warman and Ennos measured the opposite trade-off: ridge crests
  cut the dry contact area to about one third of flat skin, so ridging pays only where
  fluid has to be removed.'
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: ridge_pitch_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: crest-to-crest spacing; bio period is roughly 0.4 to 1.2 mm (ridge width 0.2
    to 0.7 mm), scaled up to the 0.4 mm nozzle floor
- name: ridge_height_mm
  min: 0.3
  max: 1.0
  unit: mm
  note: bio ridge height 0.1 to 0.4 mm (Gromnicka, quoting Moszczynski 1997)
- name: groove_width_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: furrow that drains the water film; printable as a gap in a printed top skin
    or as an inset groove
- name: crest_contact_fraction
  min: 0.33
  max: 1.0
  unit: fraction
  note: share of the pad footprint carried on crests; ridged human skin measured at
    0.33 of a flat pad
- name: ridge_orientation_deg
  min: 0
  max: 90
  unit: deg
  note: angle of the ridge rows to the wiping stroke; transverse rows move fluid sideways
    out of the contact
- name: pad_thickness_mm
  min: 1.5
  max: 6.0
  unit: mm
  note: compliant skin over the fingertip shell; proposed, no source value
- name: dome_radius_mm
  min: 6
  max: 20
  unit: mm
  note: curvature of the bearing surface, for the concave bowl and convex pipe targets;
    proposed
references:
- doi: 10.1073/pnas.2001055117
  arxiv: null
  title: Fingerprint ridges allow primates to regulate grip
  year: 2020
  resolved: true
- doi: 10.1242/jeb.028977
  arxiv: null
  title: Fingerprints are unlikely to increase the friction of primate fingerpads
  year: 2009
  resolved: true
- doi: 10.18778/1898-6773.85.1.02
  arxiv: null
  title: Usefulness of the analysis of the average ridge width of fingerprints in
    archaeological research
  year: 2022
  resolved: true
tags:
- conform
- adhere
- wipe
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Printable geometry: grooves and crests at 0.8 mm pitch and above are ordinary
  TPU FDM work, bio ridge size (0.2 to 0.7 mm) is not. Honest doubt: the sweat-pore
  plasticisation half of the biology cannot be reproduced in a dry printed elastomer,
  so only the drainage and evaporation-channel function transfers, and Warman and
  Ennos show ridging costs dry friction, so the template must also allow a crest fraction
  of 1.0 (i.e. a flat pad). Overlap: no ridged-pad brick exists in the registry; nearest
  is pad_scales (snake ventral scales), which is anisotropic overlapping scales, whereas
  primate ridge rows are non-directional, and pad_plain is the flat variant of this
  same contact problem. bio_scale_mm is my estimate of an adult finger-pad contact
  patch; the sources report ridge width and height and skin roughness only, not pad
  area. print_scale_mm chosen as a cobot fingertip pad since no source built a printed
  version.'
provenance:
  query: primate palm friction ridged skin
  seed: s057
  source: openalex
  worker: s057
  batch: 1
---

# Primate friction-ridge moisture pad

Organism: Primates (Homo sapiens finger pads; same ridge skin in koalas).

Structure. Raised keratinised ridges 0.2 to 0.7 mm wide and 0.1 to 0.4 mm high run in looping rows over the finger pad and carry the sweat-duct pores. The recessed furrows between them form a connected channel network, and double rows of dermal papillae sit in the dermis beneath the furrow lines.

Function. Holds the surface keratin at the hydration that gives maximum friction. Sweat occluded under the pad plasticises the keratin, while excess water is wicked away into the furrows, so a fluid film never lifts the pad off a smooth wet surface.

Mechanism. Soft-pad friction on a smooth target is set by real contact area and by the shear strength of whatever film is in the interface, so a thin water layer can produce hydrodynamic slip and catastrophic loss of grip. The furrow network acts as a microfluidic channel array that drains and evaporates that layer while the crests carry the load. Warman and Ennos measured the opposite trade-off: ridge crests cut the dry contact area to about one third of flat skin, so ridging pays only where fluid has to be removed.

Scale: organism 10 to 20 mm; proposed brick 15 to 30 mm.

References:
- Fingerprint ridges allow primates to regulate grip (2020), doi:10.1073/pnas.2001055117
- Fingerprints are unlikely to increase the friction of primate fingerpads (2009), doi:10.1242/jeb.028977
- Usefulness of the analysis of the average ridge width of fingerprints in archaeological research (2022), doi:10.18778/1898-6773.85.1.02

Notes. Printable geometry: grooves and crests at 0.8 mm pitch and above are ordinary TPU FDM work, bio ridge size (0.2 to 0.7 mm) is not. Honest doubt: the sweat-pore plasticisation half of the biology cannot be reproduced in a dry printed elastomer, so only the drainage and evaporation-channel function transfers, and Warman and Ennos show ridging costs dry friction, so the template must also allow a crest fraction of 1.0 (i.e. a flat pad). Overlap: no ridged-pad brick exists in the registry; nearest is pad_scales (snake ventral scales), which is anisotropic overlapping scales, whereas primate ridge rows are non-directional, and pad_plain is the flat variant of this same contact problem. bio_scale_mm is my estimate of an adult finger-pad contact patch; the sources report ridge width and height and skin roughness only, not pad area. print_scale_mm chosen as a cobot fingertip pad since no source built a printed version.
