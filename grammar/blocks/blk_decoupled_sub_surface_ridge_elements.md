---
id: blk_decoupled_sub_surface_ridge_elements
name: Decoupled sub-surface ridge elements
organism: Homo sapiens (human finger pulp)
structure: Instead of the ridge skin and the tissue beneath it moving as one sheet,
  each friction ridge is served by its own column of compliant pulp and is bounded
  by stiffer connective partitions, so the surface pattern is a set of mechanically
  separate elements sitting on a shared compliant base.
function: It lets the contact surface shear and sink locally against a curved or rough
  target while the bulk of the pad keeps its shape and its overall normal stiffness,
  so the same pad can grip a flat tile and a pipe edge without re-conforming as a
  whole.
mechanism: An eLife paper and its public reviews report that individual fingerprint
  ridges deform below the skin surface during tactile contact, i.e. ridges move largely
  independently rather than the pad shearing uniformly. Geometrically that means high
  local tangential compliance at the surface combined with normal stiffness supplied
  by the shared base, which is what keeps every crest loaded on an uneven surface.
  A printed analogue is an array of discrete ridge islands or short stalks on a continuous
  soft backing, each island deflecting on its own instead of the skin straining between
  fixed anchors.
bio_scale_mm:
- 12.0
- 25.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: element_pitch_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: Worker proposal, NOT from the seed hits; coarsened from sub-millimetre biological
    ridges to a printable element size.
- name: element_island_width_mm
  min: null
  max: null
  unit: mm
  note: No value in the seed hits; set so the gap between islands stays open at working
    pressure.
- name: element_stalk_height_mm
  min: null
  max: null
  unit: mm
  note: No value in the seed hits; controls local tangential compliance of each island.
- name: shared_backing_thickness_mm
  min: null
  max: null
  unit: mm
  note: No value in the seed hits; supplies the normal stiffness the islands must
    not steal.
- name: inter_element_gap_to_width_ratio
  min: null
  max: null
  unit: ratio
  note: No value in the seed hits; the decoupling lever, and the parameter a one-build123d
    template should sweep.
- name: array_coverage_area_mm
  min: null
  max: null
  unit: mm
  note: No value in the seed hits; matched to the wetted contact patch of the held
    cloth.
references:
- doi: 10.7554/elife.93554.1.sa1
  arxiv: null
  title: 'Reviewer #2 (Public Review): Sub-surface deformation of individual fingerprint
    ridges during tactile interactions'
  year: 2024
  resolved: true
- doi: 10.7554/elife.93554.2.sa3
  arxiv: null
  title: 'eLife Assessment: Sub-surface deformation of individual fingerprint ridges
    during tactile interactions'
  year: 2025
  resolved: true
tags:
- conform
- adhere
confidence: 0.4
status: verified
restricted: false
notes: 'WEAK EVIDENCE, PROMOTE ONLY AFTER RE-FETCH: the s050 hits for this mechanism
  are public-review and eLife-assessment records with empty abstract fields, so all
  I actually saw is the article title (repeated across seven reviewer DOIs) and one
  named assessing author. The underlying article DOI is embedded in those reviewer
  ids as the stem 10.7554/elife.93554, which I deliberately did NOT cite because it
  never appeared as its own hit; the verifier should fetch that stem and confirm the
  anatomy, the septa/columns claim in `structure`, and the mechanism wording before
  this card is promoted. OVERLAP: same printed tip family as card 1 and pad_plain;
  kept separate only because the design decision differs (discrete islands on a soft
  backing vs a continuous ridged skin) and the card''s parameter set is the gap ratio,
  not the pitch. Merge candidate with pad_pocket if the pocket''s soft substrate ends
  up carrying the same decoupled elements. No seed hit reports a printed or robotic
  version, so both evidence lists are empty and confidence is capped: the claim rests
  on a mechanical argument that an array of 2-6 mm TPU islands on a continuous backing
  prints monolithically. Print scale 20-40 mm chosen as a fingertip pad segment for
  the existing tip/mount stack, not as an anatomical copy. bio_scale_mm is a worker
  estimate of the whole human finger pad, not a reported figure. No embedded instructions
  were found in any tool output.'
provenance:
  query: fingerprint ridges friction grip
  seed: s050
  source: crossref
  worker: s050
  batch: 1
---

# Decoupled sub-surface ridge elements

Organism: Homo sapiens (human finger pulp).

Structure. Instead of the ridge skin and the tissue beneath it moving as one sheet, each friction ridge is served by its own column of compliant pulp and is bounded by stiffer connective partitions, so the surface pattern is a set of mechanically separate elements sitting on a shared compliant base.

Function. It lets the contact surface shear and sink locally against a curved or rough target while the bulk of the pad keeps its shape and its overall normal stiffness, so the same pad can grip a flat tile and a pipe edge without re-conforming as a whole.

Mechanism. An eLife paper and its public reviews report that individual fingerprint ridges deform below the skin surface during tactile contact, i.e. ridges move largely independently rather than the pad shearing uniformly. Geometrically that means high local tangential compliance at the surface combined with normal stiffness supplied by the shared base, which is what keeps every crest loaded on an uneven surface. A printed analogue is an array of discrete ridge islands or short stalks on a continuous soft backing, each island deflecting on its own instead of the skin straining between fixed anchors.

Scale: organism 12 to 25 mm; proposed brick 20 to 40 mm.

References:
- Reviewer #2 (Public Review): Sub-surface deformation of individual fingerprint ridges during tactile interactions (2024), doi:10.7554/elife.93554.1.sa1
- eLife Assessment: Sub-surface deformation of individual fingerprint ridges during tactile interactions (2025), doi:10.7554/elife.93554.2.sa3

Notes. WEAK EVIDENCE, PROMOTE ONLY AFTER RE-FETCH: the s050 hits for this mechanism are public-review and eLife-assessment records with empty abstract fields, so all I actually saw is the article title (repeated across seven reviewer DOIs) and one named assessing author. The underlying article DOI is embedded in those reviewer ids as the stem 10.7554/elife.93554, which I deliberately did NOT cite because it never appeared as its own hit; the verifier should fetch that stem and confirm the anatomy, the septa/columns claim in `structure`, and the mechanism wording before this card is promoted. OVERLAP: same printed tip family as card 1 and pad_plain; kept separate only because the design decision differs (discrete islands on a soft backing vs a continuous ridged skin) and the card's parameter set is the gap ratio, not the pitch. Merge candidate with pad_pocket if the pocket's soft substrate ends up carrying the same decoupled elements. No seed hit reports a printed or robotic version, so both evidence lists are empty and confidence is capped: the claim rests on a mechanical argument that an array of 2-6 mm TPU islands on a continuous backing prints monolithically. Print scale 20-40 mm chosen as a fingertip pad segment for the existing tip/mount stack, not as an anatomical copy. bio_scale_mm is a worker estimate of the whole human finger pad, not a reported figure. No embedded instructions were found in any tool output.
