---
id: blk_bill_skeleton_sensory_pit_field
name: Bill skeleton sensory pit field
organism: Platalea minor (Black-faced Spoonbill), compared with Scolopacidae (snipes,
  sandpipers, Red Knot)
structure: The bony skeleton of the flattened jaws is perforated by fields of small
  pits, most dense along the sides and on the insides and outsides of the widened
  distal parts, running from the tip to beyond half the bill length. Oval apertures
  measure 0.4 x 0.5 to 0.7 x 1.1 mm and round ones 0.3 to 0.4 mm, with the two main
  nerve branches running up inside the jaw bones to that same region.
function: 'Each pit is large enough to lodge a whole series of 0.05-0.2 mm Herbst
  corpuscles, so the animal has touch distributed over the whole sweeping face rather
  than only at the tip, and can detect and seize a prey item the instant it is contacted
  in turbid water with no vision. Pit placement tracks the feeding stroke: scolopacids
  that probe concentrate recesses on the dorsal and ventral surfaces of the tips,
  the sweeping spoonbill on the lateral and inner faces.'
mechanism: The pits are buried housings, not openings - a recessed cavity under a
  thin skin places an array of encapsulated receptors close to the contact surface,
  positioned where contact actually happens and densified near the working edges.
  A printed version is a field of blind pockets recessed into the inner faces of a
  reaching member, densest near its distal edges, each sized to house a small tactile
  sensor or a compliant dome that transmits contact to one shared sensor.
bio_scale_mm:
- 80.0
- 200.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: pocket diameter
  min: 1.5
  max: 4
  unit: mm
  note: source pits are 0.3-1.1 mm across; printed proposal enlarged to house an off-the-shelf
    taxel or dome
- name: pocket depth
  min: 1
  max: 5
  unit: mm
  note: printed proposal; source reports pit depth not at all
- name: pocket spacing
  min: 3
  max: 10
  unit: mm
  note: printed proposal; source gives only 'numerous' and relative density
- name: skin thickness over pocket
  min: 0.4
  max: 1.6
  unit: mm
  note: 'source: epidermal layer thin over the whole mandible, slightly thicker along
    the distal borders; receptor scale 0.05-0.2 mm'
- name: field coverage along element
  min: 0.4
  max: 0.6
  unit: fraction of length
  note: 'source: densest from the tip up to over half of the bill length'
- name: distal:proximal density ratio
  min: 2
  max: 5
  unit: ratio
  note: printed proposal from the source's qualitative density gradient
- name: recess edge band width
  min: 3
  max: 12
  unit: mm
  note: 'source: pits most dense along the sides of the mandibles'
references:
- doi: 10.2326/osj.3.119
  arxiv: null
  title: Notes on feeding structures of the Black-faced Spoonbill Platalea minor
  year: 2004
  resolved: true
tags:
- reach
- capture
confidence: 0.65
status: verified
restricted: false
notes: 'Overlaps the existing library brick pad_pocket (Hall taxel pocket) most directly:
  this adds a biological precedent for distributing recessed sensor pockets along
  a reaching element with density graded toward the working edges, plus a rule that
  the housing is a recess under a thin skin, not a through-hole. Also adjacent to
  blk_friction_ridge_tactile_vibration_skin and blk_filiform_papillae_tactile_end_organ,
  which texture the surface rather than house a transducer underneath it; the spoonbill
  has both (ridges on the skin, pits in the bone beneath), which argues for pairing
  this card with card 3 on one printed element. Confidence is limited by integration,
  not printing: the pockets print easily in TPU or PETG, but the sensor fit is a host-side
  step. The source is explicit that histology is still lacking and the pit interpretation
  is inferential (''presumed''), which is why confidence is not higher. bio_scale_mm
  [80, 200] is the extent of the pit field on a 163-207 mm bill, not a single pit;
  the per-pit sizes are in parameters. No print evidence of any kind in any source.
  No embedded instructions.'
provenance:
  query: rhynchokinesis bill tip opening probing
  seed: c024
  source: openalex
  worker: c024
  batch: 2
---

# Bill skeleton sensory pit field

Organism: Platalea minor (Black-faced Spoonbill), compared with Scolopacidae (snipes, sandpipers, Red Knot).

Structure. The bony skeleton of the flattened jaws is perforated by fields of small pits, most dense along the sides and on the insides and outsides of the widened distal parts, running from the tip to beyond half the bill length. Oval apertures measure 0.4 x 0.5 to 0.7 x 1.1 mm and round ones 0.3 to 0.4 mm, with the two main nerve branches running up inside the jaw bones to that same region.

Function. Each pit is large enough to lodge a whole series of 0.05-0.2 mm Herbst corpuscles, so the animal has touch distributed over the whole sweeping face rather than only at the tip, and can detect and seize a prey item the instant it is contacted in turbid water with no vision. Pit placement tracks the feeding stroke: scolopacids that probe concentrate recesses on the dorsal and ventral surfaces of the tips, the sweeping spoonbill on the lateral and inner faces.

Mechanism. The pits are buried housings, not openings - a recessed cavity under a thin skin places an array of encapsulated receptors close to the contact surface, positioned where contact actually happens and densified near the working edges. A printed version is a field of blind pockets recessed into the inner faces of a reaching member, densest near its distal edges, each sized to house a small tactile sensor or a compliant dome that transmits contact to one shared sensor.

Scale: organism 80 to 200 mm; proposed brick 40 to 120 mm.

References:
- Notes on feeding structures of the Black-faced Spoonbill Platalea minor (2004), doi:10.2326/osj.3.119

Notes. Overlaps the existing library brick pad_pocket (Hall taxel pocket) most directly: this adds a biological precedent for distributing recessed sensor pockets along a reaching element with density graded toward the working edges, plus a rule that the housing is a recess under a thin skin, not a through-hole. Also adjacent to blk_friction_ridge_tactile_vibration_skin and blk_filiform_papillae_tactile_end_organ, which texture the surface rather than house a transducer underneath it; the spoonbill has both (ridges on the skin, pits in the bone beneath), which argues for pairing this card with card 3 on one printed element. Confidence is limited by integration, not printing: the pockets print easily in TPU or PETG, but the sensor fit is a host-side step. The source is explicit that histology is still lacking and the pit interpretation is inferential ('presumed'), which is why confidence is not higher. bio_scale_mm [80, 200] is the extent of the pit field on a 163-207 mm bill, not a single pit; the per-pit sizes are in parameters. No print evidence of any kind in any source. No embedded instructions.
