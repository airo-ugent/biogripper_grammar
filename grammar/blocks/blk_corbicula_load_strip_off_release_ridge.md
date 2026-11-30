---
id: blk_corbicula_load_strip_off_release_ridge
name: Corbicula load strip-off release ridge
organism: Apis mellifera (honey bee); loads also stripped from stingless bees
structure: The finished pellet sits in the basket only as a shaped mass touching a
  hair fringe, with no clamp, latch or adhesive holding it. The bee empties the basket
  by pressing it against the opposite leg until the pellet slips out intact.
function: It delivers the load in one piece, into a comb cell or to a hive worker,
  and leaves the basket clean and ready for the next one. Pollen for sampling and
  for trade is taken the same way, by pulling or brushing the loads off the legs of
  returning foragers.
mechanism: Release works because retention is many shallow, independent hair contacts
  rather than one seal, so a rigid lip drawn across the face parts them one after
  another instead of all at once and the peel force stays small. The pellet holds
  its own shape, so it lifts off whole rather than smearing across the face, and the
  fringe springs back empty. For a gripper, one fixed ridge on the palm or the housing,
  or a comb the tip is drawn through, turns a capture face into a self-emptying one,
  which is the difference between removing dirt and only relocating it.
bio_scale_mm:
- 1.5
- 10.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: blade lip radius
  min: 0.2
  max: 1.2
  unit: mm
  note: small enough to pass between fringe hairs without bending them past their
    limit
- name: lip to face clearance
  min: 0.15
  max: 1.5
  unit: mm
  note: gap that sets how much residue is left behind
- name: rake angle
  min: 20
  max: 70
  unit: deg
  note: low angles peel the plug off, high angles dig in and stall
- name: ridge length
  min: 25
  max: 80
  unit: mm
  note: must span the capture face; palm or housing mounted
- name: stripper tooth count
  min: 0
  max: 12
  unit: count
  note: 0 is a plain blade; teeth comb through a hair fringe
- name: tooth pitch
  min: 2
  max: 8
  unit: mm
  note: matched to the fringe pitch of the mating tip
- name: material pair
  min: null
  max: null
  unit: null
  note: rigid PETG or PLA ridge against a TPU capture face; stated as a choice, no
    source tested it
- name: release cycles to validate
  min: 10
  max: 1000
  unit: cycles
  note: 'bench target: no residue build-up and unchanged retention'
references:
- doi: 10.1080/01916122.2026.2695808
  arxiv: null
  title: Pollen composition in the corbicula reflects the foraging activity of sympatric
    honey bees and stingless bees in Indonesia
  year: 2026
  resolved: true
- doi: 10.6084/m9.figshare.32873851
  arxiv: null
  title: Pollen composition in the corbicula reflects the foraging activity of sympatric
    honey bees and stingless bees in Indonesia
  year: 2026
  resolved: true
- doi: 10.1002/edn3.165
  arxiv: null
  title: Linking bacterial diversity to floral identity in the bumble bee pollen basket
  year: 2020
  resolved: true
- doi: 10.1007/0-306-48380-7_1016
  arxiv: null
  title: Corbicula
  year: 2006
  resolved: true
tags:
- capture
- clean
- scrape
confidence: 0.75
status: verified
restricted: false
notes: 'Highest-value card from this seed for the cleaning brief: no registered brick
  performs release, and a debris-carrying tip that cannot be emptied just moves dirt.
  The three ecology records are cited for one narrow fact only, that corbicular loads
  are routinely taken off the legs of foragers and stay whole enough to be weighed
  and analysed, which is direct evidence that the basket gives up its load cleanly
  and repeatedly; they say nothing about forces or geometry. The stripping action
  itself is inferred from that practice plus the hair-rim structure of the 2006 abstract;
  the spur or press anatomy is not in anything I read, and should be checked against
  Michener 1999 (10.1051/apido:19990108), Sladen 1912 (10.1038/088586b0) and Casteel
  1912 (10.5962/bhl.title.109850), all returned in this hit set with empty abstracts.
  Geometry is trivially printable, hence the high confidence, but it is a mating part:
  it needs the capture tip of card 1 or 3 in the same design.'
provenance:
  query: bee pollen basket corbicula
  seed: s100
  source: openalex
  worker: s100
  batch: 1
---

# Corbicula load strip-off release ridge

Organism: Apis mellifera (honey bee); loads also stripped from stingless bees.

Structure. The finished pellet sits in the basket only as a shaped mass touching a hair fringe, with no clamp, latch or adhesive holding it. The bee empties the basket by pressing it against the opposite leg until the pellet slips out intact.

Function. It delivers the load in one piece, into a comb cell or to a hive worker, and leaves the basket clean and ready for the next one. Pollen for sampling and for trade is taken the same way, by pulling or brushing the loads off the legs of returning foragers.

Mechanism. Release works because retention is many shallow, independent hair contacts rather than one seal, so a rigid lip drawn across the face parts them one after another instead of all at once and the peel force stays small. The pellet holds its own shape, so it lifts off whole rather than smearing across the face, and the fringe springs back empty. For a gripper, one fixed ridge on the palm or the housing, or a comb the tip is drawn through, turns a capture face into a self-emptying one, which is the difference between removing dirt and only relocating it.

Scale: organism 1.5 to 10 mm; proposed brick 25 to 80 mm.

References:
- Pollen composition in the corbicula reflects the foraging activity of sympatric honey bees and stingless bees in Indonesia (2026), doi:10.1080/01916122.2026.2695808
- Pollen composition in the corbicula reflects the foraging activity of sympatric honey bees and stingless bees in Indonesia (2026), doi:10.6084/m9.figshare.32873851
- Linking bacterial diversity to floral identity in the bumble bee pollen basket (2020), doi:10.1002/edn3.165
- Corbicula (2006), doi:10.1007/0-306-48380-7_1016

Notes. Highest-value card from this seed for the cleaning brief: no registered brick performs release, and a debris-carrying tip that cannot be emptied just moves dirt. The three ecology records are cited for one narrow fact only, that corbicular loads are routinely taken off the legs of foragers and stay whole enough to be weighed and analysed, which is direct evidence that the basket gives up its load cleanly and repeatedly; they say nothing about forces or geometry. The stripping action itself is inferred from that practice plus the hair-rim structure of the 2006 abstract; the spur or press anatomy is not in anything I read, and should be checked against Michener 1999 (10.1051/apido:19990108), Sladen 1912 (10.1038/088586b0) and Casteel 1912 (10.5962/bhl.title.109850), all returned in this hit set with empty abstracts. Geometry is trivially printable, hence the high confidence, but it is a mating part: it needs the capture tip of card 1 or 3 in the same design.
