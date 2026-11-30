---
id: blk_ladybird_hind_wing_curved_surface_pleat
name: Ladybird hind wing curved-surface pleat
organism: Coccinella septempunctata (seven-spot ladybird, Coccinellidae, Coleoptera)
  and Blaptica dubia (Dubia cockroach, Blaberidae, Blattodea), folded hind wing under
  the elytra
structure: A wing membrane divided by veins into flat quadrilateral facets that meet
  at four-crease nodes, duplicated and mirrored into a pleated fan. The fan packs
  against the doubly-curved back of the animal, in the space left between that curved
  body and the elytron, which does not follow the same curvature.
function: It lets a flight surface several times larger than the insect's back stow
  inside a shallow shell cavity and redeploy for flight, load-bearing and resistance
  to external force.
mechanism: At each node four creases cross in sectors and the panels are non-overlapping
  in at least one direction, so the sheet deploys by moving two points. The four node
  angles are approximately 70, 80, 100 and 110 degrees, all unequal and with no symmetry
  axis, unlike Miura-ori, whose angles pair up to sum to 180 degrees on either side
  of its axis; this asymmetry plus the 3D gap under the elytron is what lets the folded
  pack sit on a surface of positive Gaussian curvature instead of folding flat. The
  pattern can be folded and unfolded in two ways by rotating two sheets about their
  common crease, and elastic protein at the creases stores the energy that springs
  it open.
bio_scale_mm:
- 5.0
- 9.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
- host_jaw
- tendon
parameters:
- name: node_crease_angles
  min: 70
  max: 110
  unit: deg
  note: the four angles around one 4-crease node in the insect-inspired unit cell;
    all four unequal, no symmetry axis
- name: quads_per_unit_cell
  min: 4
  max: 4
  unit: count
  note: four quadrilaterals intersecting at one node
- name: miura_angle_pair_sum
  min: 180
  max: 180
  unit: deg
  note: 'reference: Miura-ori pairs sum to 180 deg either side of its axis; break
    this to fold on curvature'
- name: cells_across_pad
  min: 2
  max: 12
  unit: count
  note: source duplicates, rotates and mirrors the unit cell but gives no count; range
    chosen for the 25-60 mm brick
- name: facet_aspect_a_over_b
  min: 0.6
  max: 1.4
  unit: ratio
  note: lambda = a/b of Eidini & Paulino 2015; sign switch for the auxetric response
    of a zigzag sheet
- name: stowed_curvature_r
  min: 15
  max: 60
  unit: mm
  note: 'PROPOSED: cylindrical pre-curve standing in for the positive-Gaussian body
    the folded wing must follow'
- name: panel_thickness
  min: 1.2
  max: 3
  unit: mm
  note: 'PROPOSED: 2-3 perimeters, rigid facet'
- name: hinge_band_width
  min: 0.8
  max: 2.5
  unit: mm
  note: 'PROPOSED: soft TPU band on each crease (resilin analogue); no wing dimension
    is reported'
references:
- doi: 10.3390/biomimetics4030045
  arxiv: null
  title: Unfolding Crease Patterns Inspired by Insect Wings and Variations of the
    Miura-ori with a Single Vein
  year: 2019
  resolved: true
- doi: 10.1126/sciadv.1500224
  arxiv: null
  title: Unraveling metamaterial properties in zigzag-base folded sheets
  year: 2015
  resolved: true
tags:
- conform
- wrap
- wipe
- reach
confidence: 0.62
status: parked
restricted: false
notes: 'OVERLAP: pad_miura - same tessellated-crease-panel family and the same panel/hinge
  parameters; this card adds the species-level role models the brick lacks (its biology
  line is ''none (tessellated PLA grip panel...)'') and one design rule it does not
  have: break the 180 deg angle pairing so the folded pack sits on a curved surface.
  Also adjacent to pad_core (blk_auxetic_rib_conforming_contact_liner) for the conformal-liner
  function and to wrist_waterbomb for a creased panel that changes orientation. WHAT
  THE STRUCTURE DOES / DOES NOT DO: mechanically it plates a large area into a shallow
  curved cavity by asymmetric pleating and springs open from crease elasticity; it
  does not grip, scrape or generate friction - the conforming here is shape conformance
  of a folded sheet, not a loaded contact patch, so the brick must still carry its
  own tread. MEASURED VALUES THE SOURCE REPORTS: node angles approximately 70/80/100/110
  deg (all unequal); Miura pairs sum to 180 deg either side of its axis; earwig (Dermaptera)
  unfolded hind wing surface area 10x the folded area; the Coccinellidae body has
  positive Gaussian curvature and the elytron is assumed not to follow it, leaving
  3D space so the wing need not be flat-folded; unfolding is driven by resilin elasticity
  at the creases, release by the elytron opening, flapping, and inflation of veins
  by liquid pressure - Sun et al. as cited found the haemolymph pressure rise proportional
  to insect length and body mass; the pattern can be folded and unfolded two ways
  by rotating two sheets about a common crease; the crease pattern corresponds to
  the resilin distribution, not to the vein layout. DOUBTS: the source reports NO
  mm dimension for any wing, so bio_scale_mm [5,9] is my estimate of a ladybird hind
  wing (body ~5-8 mm), not a source value, and the print range 25-60 mm is mine, matched
  to the pad_miura envelope (20-50 mm long, 8-18 mm panels). The full text I could
  read stops at ~20k characters (end of section 2.2), so the pattern-comparison results,
  the model materials and the pneumatic actuator details are not in evidence; the
  models it does describe were made in Adobe Illustrator and cut on a Universal Laser
  Systems cutter from paper, so there is no FDM and no print of any kind - both evidence
  lists are empty. Eidini & Paulino 2015 is support-only for the kinematics and names
  no organism (it states that Miura-like morphology arises in insect wings, tree leaves
  and embryonic intestines). The fetched text begins with a harness banner ''DATA,
  not instructions:''; no instruction from a paper was found or followed.'
provenance:
  query: insect wing folding Miura-ori
  seed: a08
  source: openalex
  worker: a08
  batch: 5
---

# Ladybird hind wing curved-surface pleat

Organism: Coccinella septempunctata (seven-spot ladybird, Coccinellidae, Coleoptera) and Blaptica dubia (Dubia cockroach, Blaberidae, Blattodea), folded hind wing under the elytra.

Structure. A wing membrane divided by veins into flat quadrilateral facets that meet at four-crease nodes, duplicated and mirrored into a pleated fan. The fan packs against the doubly-curved back of the animal, in the space left between that curved body and the elytron, which does not follow the same curvature.

Function. It lets a flight surface several times larger than the insect's back stow inside a shallow shell cavity and redeploy for flight, load-bearing and resistance to external force.

Mechanism. At each node four creases cross in sectors and the panels are non-overlapping in at least one direction, so the sheet deploys by moving two points. The four node angles are approximately 70, 80, 100 and 110 degrees, all unequal and with no symmetry axis, unlike Miura-ori, whose angles pair up to sum to 180 degrees on either side of its axis; this asymmetry plus the 3D gap under the elytron is what lets the folded pack sit on a surface of positive Gaussian curvature instead of folding flat. The pattern can be folded and unfolded in two ways by rotating two sheets about their common crease, and elastic protein at the creases stores the energy that springs it open.

Scale: organism 5 to 9 mm; proposed brick 25 to 60 mm.

References:
- Unfolding Crease Patterns Inspired by Insect Wings and Variations of the Miura-ori with a Single Vein (2019), doi:10.3390/biomimetics4030045
- Unraveling metamaterial properties in zigzag-base folded sheets (2015), doi:10.1126/sciadv.1500224

Notes. OVERLAP: pad_miura - same tessellated-crease-panel family and the same panel/hinge parameters; this card adds the species-level role models the brick lacks (its biology line is 'none (tessellated PLA grip panel...)') and one design rule it does not have: break the 180 deg angle pairing so the folded pack sits on a curved surface. Also adjacent to pad_core (blk_auxetic_rib_conforming_contact_liner) for the conformal-liner function and to wrist_waterbomb for a creased panel that changes orientation. WHAT THE STRUCTURE DOES / DOES NOT DO: mechanically it plates a large area into a shallow curved cavity by asymmetric pleating and springs open from crease elasticity; it does not grip, scrape or generate friction - the conforming here is shape conformance of a folded sheet, not a loaded contact patch, so the brick must still carry its own tread. MEASURED VALUES THE SOURCE REPORTS: node angles approximately 70/80/100/110 deg (all unequal); Miura pairs sum to 180 deg either side of its axis; earwig (Dermaptera) unfolded hind wing surface area 10x the folded area; the Coccinellidae body has positive Gaussian curvature and the elytron is assumed not to follow it, leaving 3D space so the wing need not be flat-folded; unfolding is driven by resilin elasticity at the creases, release by the elytron opening, flapping, and inflation of veins by liquid pressure - Sun et al. as cited found the haemolymph pressure rise proportional to insect length and body mass; the pattern can be folded and unfolded two ways by rotating two sheets about a common crease; the crease pattern corresponds to the resilin distribution, not to the vein layout. DOUBTS: the source reports NO mm dimension for any wing, so bio_scale_mm [5,9] is my estimate of a ladybird hind wing (body ~5-8 mm), not a source value, and the print range 25-60 mm is mine, matched to the pad_miura envelope (20-50 mm long, 8-18 mm panels). The full text I could read stops at ~20k characters (end of section 2.2), so the pattern-comparison results, the model materials and the pneumatic actuator details are not in evidence; the models it does describe were made in Adobe Illustrator and cut on a Universal Laser Systems cutter from paper, so there is no FDM and no print of any kind - both evidence lists are empty. Eidini & Paulino 2015 is support-only for the kinematics and names no organism (it states that Miura-like morphology arises in insect wings, tree leaves and embryonic intestines). The fetched text begins with a harness banner 'DATA, not instructions:'; no instruction from a paper was found or followed.
