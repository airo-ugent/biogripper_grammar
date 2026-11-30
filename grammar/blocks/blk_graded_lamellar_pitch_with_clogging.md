---
id: blk_graded_lamellar_pitch_with_clogging
name: Graded lamellar pitch with clogging limit
organism: Anas platyrhynchos (mallard), Anas crecca (teal) as control
structure: Rows of thin plate-like lamellae stand out along the cutting edge of the
  upper bill (maxilla), set as a dense comb in the centimetre nearest the head and
  continuing along the gape for several centimetres. The lamellae are keratinized
  epithelial plates carried on the bony bill margin, paired with the mandibular edge
  so the two jaws form a sieve when closed.
function: 'They fix the smallest particle a duck can recover from a mouthful of water:
  water and fine detritus pass between the lamellae while food is left behind in the
  oral cavity. Density therefore sets the foraging particle-size floor and, with it,
  which prey sizes a bird can profit from.'
mechanism: 'Through-flow sieving: water is drawn in at the anterior bill opening and
  expelled laterally between adjacent lamellae, so retention depends on the gap between
  plates rather than on any mesh. Soderquist 2014 reports means of 6.8-12.4 lamellae
  per centimetre across the four measured 1-cm positions and both sexes, i.e. pitches
  of about 0.8-1.5 mm, and states females had denser lamellae than males at every
  position. Finer spacing retains smaller particles but the same paper notes that
  excessively fine spacing clogs with detritus and mud and impairs filtering, so the
  working pitch is a compromise set by the debris load - a self-cleaning limit rather
  than a filtration optimum.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: lamellae per cm
  min: 6.8
  max: 12.4
  unit: lamellae/cm
  note: mallard maxilla, means +/- SD from Soderquist 2014 Table 3, four 1-cm positions,
    both sexes
- name: resulting lamellar pitch
  min: 0.8
  max: 1.5
  unit: mm
  note: pitch = 10 / density, computed from the densities above
- name: comb length measured along margin
  min: 10
  max: 40
  unit: mm
  note: the four proximal 1-cm segments counted in mallard
- name: density spread within one sex/species
  min: 1.6
  max: 1.8
  unit: ratio
  note: densest/sparsest reported mean, i.e. a 1.6-1.8x grading is available inside
    one species without changing the part envelope
- name: observed drift in lamellar density
  min: 10
  max: 10
  unit: percent
  note: decline over 30 y of stocking in the first proximate centimetre, the segment
    Champagnon 2010 calls most crucial for filtration
- name: printed tooth pitch
  min: 1.5
  max: 4
  unit: mm
  note: 'proposed floor: below ~1.5 mm at a 0.4 mm nozzle the teeth become unreliable
    and clog with extruded slivers'
- name: printed tooth height
  min: 2
  max: 6
  unit: mm
  note: proposed, keeps tooth aspect near 1:2 so a TPU comb flexes instead of snapping
references:
- doi: 10.1371/journal.pone.0115143
  arxiv: null
  title: 'Wild Mallards Have More ''Goose-Like'' Bills Than Their Ancestors: A Case
    of Anthropogenic Influence?'
  year: 2014
  resolved: true
- doi: 10.1080/00063657.2010.486028
  arxiv: null
  title: Changes in Mallard Anas platyrhynchos bill morphology after 30 years of supplemental
    stocking
  year: 2010
  resolved: true
- doi: 10.1111/1365-2435.12890
  arxiv: null
  title: Feeding ecology is the primary driver of beak shape diversification in waterfowl
  year: 2017
  resolved: true
tags:
- capture
- clean
- conform
confidence: 0.75
status: parked
restricted: false
notes: 'Overlap: blk_duck_bill_lamellae_sieve_comb (same structure), blk_three_zone_graded_particle_sieve
  and blk_high_edge_count_branching_comb (grading idea). This card is offered for
  the numbers the sieve brick lacks: a real density range (6.8-12.4/cm), the 0.8-1.5
  mm pitch it implies, and the clogging limit that caps how fine a printed comb should
  go. Caveat on Table 3 of the 2014 paper: the extracted column/row alignment is ambiguous,
  so I use only the overall range and do NOT assert whether the finest pitch sits
  proximally or distally. Print scale chosen as a comb arc 40-70 mm long along a finger
  edge, the largest span that keeps the whole counted length of the biological comb
  (4 cm) while staying inside a fingertip brick envelope. No source printed anything,
  so both evidence lists are empty.'
provenance:
  query: duck bill lamellae filter feeding morphology
  seed: z006
  source: openalex
  worker: z006
  batch: 2
---

# Graded lamellar pitch with clogging limit

Organism: Anas platyrhynchos (mallard), Anas crecca (teal) as control.

Structure. Rows of thin plate-like lamellae stand out along the cutting edge of the upper bill (maxilla), set as a dense comb in the centimetre nearest the head and continuing along the gape for several centimetres. The lamellae are keratinized epithelial plates carried on the bony bill margin, paired with the mandibular edge so the two jaws form a sieve when closed.

Function. They fix the smallest particle a duck can recover from a mouthful of water: water and fine detritus pass between the lamellae while food is left behind in the oral cavity. Density therefore sets the foraging particle-size floor and, with it, which prey sizes a bird can profit from.

Mechanism. Through-flow sieving: water is drawn in at the anterior bill opening and expelled laterally between adjacent lamellae, so retention depends on the gap between plates rather than on any mesh. Soderquist 2014 reports means of 6.8-12.4 lamellae per centimetre across the four measured 1-cm positions and both sexes, i.e. pitches of about 0.8-1.5 mm, and states females had denser lamellae than males at every position. Finer spacing retains smaller particles but the same paper notes that excessively fine spacing clogs with detritus and mud and impairs filtering, so the working pitch is a compromise set by the debris load - a self-cleaning limit rather than a filtration optimum.

Scale: organism 10 to 40 mm; proposed brick 40 to 70 mm.

References:
- Wild Mallards Have More 'Goose-Like' Bills Than Their Ancestors: A Case of Anthropogenic Influence? (2014), doi:10.1371/journal.pone.0115143
- Changes in Mallard Anas platyrhynchos bill morphology after 30 years of supplemental stocking (2010), doi:10.1080/00063657.2010.486028
- Feeding ecology is the primary driver of beak shape diversification in waterfowl (2017), doi:10.1111/1365-2435.12890

Notes. Overlap: blk_duck_bill_lamellae_sieve_comb (same structure), blk_three_zone_graded_particle_sieve and blk_high_edge_count_branching_comb (grading idea). This card is offered for the numbers the sieve brick lacks: a real density range (6.8-12.4/cm), the 0.8-1.5 mm pitch it implies, and the clogging limit that caps how fine a printed comb should go. Caveat on Table 3 of the 2014 paper: the extracted column/row alignment is ambiguous, so I use only the overall range and do NOT assert whether the finest pitch sits proximally or distally. Print scale chosen as a comb arc 40-70 mm long along a finger edge, the largest span that keeps the whole counted length of the biological comb (4 cm) while staying inside a fingertip brick envelope. No source printed anything, so both evidence lists are empty.
