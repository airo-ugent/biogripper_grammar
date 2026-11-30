---
id: blk_allogrooming_pick_up_and_carry
name: Allogrooming pick-up and carry
organism: Apis mellifera (honey bee) and other eusocial insects (ants, termites)
structure: 'Mouthparts used as forceps during allogrooming: mandibles and maxillae
  close on a debris item, a parasitic mite or a contaminated larva sitting on another
  individual''s cuticle. Nothing is swallowed - the item is held and moved.'
function: It removes what brushing cannot dislodge, including ectoparasitic mites
  and material bound to the cuticle, and takes it off the body of a nestmate; ants
  and bees in a contaminated environment groom more often and also remove infected
  larvae from the brood.
mechanism: Capture is a small-area pinch on the item itself rather than on the surface
  under it, so the grip does not have to out-compete the adhesion holding the particle
  down. The item is retained in the closed tips during transport and released away
  from the cleaned individual, which is how the same insect strips a pathogen without
  ingesting it. Temporary retention between passes is exactly what a comb or a brush
  cannot do.
bio_scale_mm:
- 0.5
- 2.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- host_jaw
parameters:
- name: tip contact diameter
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed; small contact so pinch pressure goes into the item, not the surface
- name: capture pocket width
  min: 2.0
  max: 6.0
  unit: mm
  note: proposed; sized to hold a picked particle or a crust without spillage
- name: capture pocket depth
  min: 2.0
  max: 5.0
  unit: mm
  note: proposed
- name: release lip travel
  min: 0.5
  max: 2.0
  unit: mm
  note: proposed; the flexure opening that dumps the load clear of the pad
- name: tip taper angle
  min: 10
  max: 25
  unit: deg
  note: proposed
- name: number of capture pockets per tip
  min: 1
  max: 4
  unit: count
  note: proposed
references:
- doi: 10.3390/insects4040609
  arxiv: null
  title: Grooming Behavior as a Mechanism of Insect Disease Defense
  year: 2013
  resolved: true
tags:
- grasp
- capture
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: this is the retention half of debris capture and sits closer to media
  handling and the pad_pocket tip brick (which already has a pocket, but for Hall
  taxels, not debris) than to pad_bristle; curator may want a new tip_capture variant
  or a merge with pad_pocket as a dual-use pocket. Honest limit: the source gives
  a behaviour, not a morphology - the sentence I relied on says honeybee allogrooming
  uses the mouthparts to remove debris and parasitic mites from a nestmate''s body
  without ingesting them - so structure and mechanism here are my reading of that,
  and every parameter is a proposed print range. 0.5-2.0 mm is my estimate for a bee''s
  cleaning mouthpart span. No printed version in any source read; a printed brick
  is a soft TPU pinch tip with a shallow pocket and a flexure release lip, drivable
  by the host jaw or a tendon.'
provenance:
  query: dust removal insect cuticle grooming efficiency
  seed: s112
  source: openalex
  worker: s112
  batch: 1
---

# Allogrooming pick-up and carry

Organism: Apis mellifera (honey bee) and other eusocial insects (ants, termites).

Structure. Mouthparts used as forceps during allogrooming: mandibles and maxillae close on a debris item, a parasitic mite or a contaminated larva sitting on another individual's cuticle. Nothing is swallowed - the item is held and moved.

Function. It removes what brushing cannot dislodge, including ectoparasitic mites and material bound to the cuticle, and takes it off the body of a nestmate; ants and bees in a contaminated environment groom more often and also remove infected larvae from the brood.

Mechanism. Capture is a small-area pinch on the item itself rather than on the surface under it, so the grip does not have to out-compete the adhesion holding the particle down. The item is retained in the closed tips during transport and released away from the cleaned individual, which is how the same insect strips a pathogen without ingesting it. Temporary retention between passes is exactly what a comb or a brush cannot do.

Scale: organism 0.5 to 2 mm; proposed brick 15 to 30 mm.

References:
- Grooming Behavior as a Mechanism of Insect Disease Defense (2013), doi:10.3390/insects4040609

Notes. Overlap: this is the retention half of debris capture and sits closer to media handling and the pad_pocket tip brick (which already has a pocket, but for Hall taxels, not debris) than to pad_bristle; curator may want a new tip_capture variant or a merge with pad_pocket as a dual-use pocket. Honest limit: the source gives a behaviour, not a morphology - the sentence I relied on says honeybee allogrooming uses the mouthparts to remove debris and parasitic mites from a nestmate's body without ingesting them - so structure and mechanism here are my reading of that, and every parameter is a proposed print range. 0.5-2.0 mm is my estimate for a bee's cleaning mouthpart span. No printed version in any source read; a printed brick is a soft TPU pinch tip with a shallow pocket and a flexure release lip, drivable by the host jaw or a tendon.
