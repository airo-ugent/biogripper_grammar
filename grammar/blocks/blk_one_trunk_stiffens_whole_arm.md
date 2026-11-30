---
id: blk_one_trunk_stiffens_whole_arm
name: One trunk stiffens whole arm
organism: Octopus vulgaris (common octopus) axial nerve cord
structure: A few thousand efferent axons run from the brain down the cerebrobrachial
  tracts of the central axial nerve cord and branch off en passant to very large motor
  pools spread along the arm, some 380,000 motor neurons with roughly 1500 per millimetre
  of a 250 mm arm; about 50 roots serve a 10 mm by 2 mm strip of intrinsic muscle.
function: It lets one command raise the stiffness of a long stretch of arm in one
  go, which is how the arm becomes a load-bearing support, while the site of bending
  is still settled locally by the arm's own sensory circuits.
mechanism: Because every tract branches repeatedly along its length, stimulating it
  at any point and in either direction recruits motor pools on both sides, and the
  threshold does not change over the 30 mm tested. Contraction needs more axons recruited
  than a recordable tract burst does (0.4-0.5 V against 0.2 V), so the number of fibres
  driven acts as one global stiffness gain, and no fibre in the tract addresses a
  particular muscle or position.
bio_scale_mm:
- 10.0
- 250.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: muscle strip served by one trunk
  min: 10
  max: 10
  unit: mm
  note: length of the strand left attached to the isolated cord (Zullo 2019)
- name: muscle strip width
  min: 2
  max: 2
  unit: mm
  note: same preparation (Zullo 2019)
- name: nerve roots into that strip
  min: 50
  max: 50
  unit: count
  note: the en-passant fan-out per segment analogue (Zullo 2019)
- name: distance over which drive threshold is flat
  min: 30
  max: 30
  unit: mm
  note: tested electrode separation range; no position coding found (Zullo 2019)
- name: printed segments sharing one through-tendon
  min: 3
  max: 6
  unit: count
  note: 'proposal: one line that docks at every segment rather than one line per joint'
references:
- doi: 10.1007/s00359-019-01332-6
  arxiv: null
  title: Motor control pathways in the nervous system of Octopus vulgaris arm
  year: 2019
  resolved: true
tags:
- stiffen
- lock
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: blk_balanced_two_tendon_stiffness_control and the blk_route cable-guide
  family, and the vertebrate co-contraction cards (blk_antagonist_muscle_co_contraction).
  Difference worth keeping: addressing. Here ONE line loads every segment simultaneously
  through repeated side docks (roots off a trunk), and which segment actually bends
  is decided passively by local compliance and reflexes, not by the driver. Brick
  idea: a single tendon running through a printed spine with an anchor tab at each
  segment, so one servo pre-compresses the whole column against a reaction shell and
  the bend always forms at the softest segment; good for a wrist that must go rigid
  under push load with no extra actuator. Print scale 80-150 mm is a full finger plus
  wrist served by one line; pitch taken from the 10 mm strip-per-50-roots ratio scaled
  up to printable segment size. Evidence is physiological, no printed version in this
  seed, so the mechanical reading is mine. I read the full text of Zullo 2019 (hits/j028/04.txt);
  it contained no embedded instructions beyond the pipeline''s data notice.'
provenance:
  query: octopus arm stiffening reaching
  seed: j028
  source: openalex
  worker: j028
  batch: 3
---

# One trunk stiffens whole arm

Organism: Octopus vulgaris (common octopus) axial nerve cord.

Structure. A few thousand efferent axons run from the brain down the cerebrobrachial tracts of the central axial nerve cord and branch off en passant to very large motor pools spread along the arm, some 380,000 motor neurons with roughly 1500 per millimetre of a 250 mm arm; about 50 roots serve a 10 mm by 2 mm strip of intrinsic muscle.

Function. It lets one command raise the stiffness of a long stretch of arm in one go, which is how the arm becomes a load-bearing support, while the site of bending is still settled locally by the arm's own sensory circuits.

Mechanism. Because every tract branches repeatedly along its length, stimulating it at any point and in either direction recruits motor pools on both sides, and the threshold does not change over the 30 mm tested. Contraction needs more axons recruited than a recordable tract burst does (0.4-0.5 V against 0.2 V), so the number of fibres driven acts as one global stiffness gain, and no fibre in the tract addresses a particular muscle or position.

Scale: organism 10 to 250 mm; proposed brick 80 to 150 mm.

References:
- Motor control pathways in the nervous system of Octopus vulgaris arm (2019), doi:10.1007/s00359-019-01332-6

Notes. Overlap: blk_balanced_two_tendon_stiffness_control and the blk_route cable-guide family, and the vertebrate co-contraction cards (blk_antagonist_muscle_co_contraction). Difference worth keeping: addressing. Here ONE line loads every segment simultaneously through repeated side docks (roots off a trunk), and which segment actually bends is decided passively by local compliance and reflexes, not by the driver. Brick idea: a single tendon running through a printed spine with an anchor tab at each segment, so one servo pre-compresses the whole column against a reaction shell and the bend always forms at the softest segment; good for a wrist that must go rigid under push load with no extra actuator. Print scale 80-150 mm is a full finger plus wrist served by one line; pitch taken from the 10 mm strip-per-50-roots ratio scaled up to printable segment size. Evidence is physiological, no printed version in this seed, so the mechanical reading is mine. I read the full text of Zullo 2019 (hits/j028/04.txt); it contained no embedded instructions beyond the pipeline's data notice.
