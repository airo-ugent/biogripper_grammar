---
id: blk_summed_trigger_hair_latching_threshold
name: Summed trigger-hair latching threshold
organism: Aldrovanda vesiculosa and Drosera spp. (Droseraceae; trap trigger hairs
  and snap-tentacle heads, Dionaea comparative)
structure: 'A field of mechanosensitive hairs - about 20 per lobe in Aldrovanda, 3
  in Dionaea, one head per sundew tentacle - wired to a motor zone beside the midrib
  that holds the trap pre-tensioned. Nothing in the structure latches on contact:
  the hairs only gate the release of stored elastic energy once enough action potentials
  have arrived.'
function: 'Stops the plant from spending its fastest, most costly movement on irrelevant
  contacts: an isolated touch does nothing, one touch may give a partial bend, and
  only a train of stimuli closes the trap - while a stronger or continued stimulus
  takes it past closure into the slower narrowing that seals the prey in.'
mechanism: 'Electro-hydraulic integration with two thresholds: receptor potentials
  sum, and above the first one potassium fluxes dump turgor in the motor zone and
  the pre-tensioned midrib bends shut; above a second, larger drive the same tissue
  continues into narrowing, which the 2018 electrical set-up reproduced as 30 V just
  guaranteeing closure while more potential enforced the narrowing movement. The sundew
  version shows the same summation in single bristles - one touch stops the bend at
  45-70 degrees, further touching continues it, and chemical stimulation that fires
  a cascade of action potentials gets a complete 180 degrees. Spontaneous, synchronised
  spike activity is present even in trap-free tissue and is richer in traps, so the
  discrimination lives in the summation and thresholds, not in the hair itself.'
bio_scale_mm:
- 2.0
- 7.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
- tendon
parameters:
- name: trigger elements per lobe
  min: 3
  max: 20
  unit: count
  note: biological range across the three genera in these sources
- name: partial-engage angle
  min: 45
  max: 70
  unit: deg
  note: 'biological: where a single touch leaves a pygmy snap-tentacle'
- name: full-engage angle
  min: 120
  max: 180
  unit: deg
  note: 'biological: fast species reach 120-140 deg from one train, 180 deg with continued
    stimulation'
- name: stimulations to complete
  min: 2
  max: 10
  unit: count
  note: qualitative in the sources - several hits and quite a few action potentials
    are needed, especially in the larger species
- name: response latency
  min: 400
  max: 12000
  unit: ms
  note: biological, from first stimulus to start of bending
- name: reset time
  min: 18
  max: 30
  unit: hours
  note: 'biological: pygmy snap-tentacles extend again within a day; a printed latch
    resets within one stroke'
- name: second-stage engagement pressure
  min: null
  max: null
  unit: kPa
  note: not in the sources - propose a two-set-pressure valve so stage 2 (cinch) only
    engages once the object is already held, the analogue of closure vs narrowing
references:
- doi: 10.1098/rspb.2018.0012
  arxiv: null
  title: How the carnivorous waterwheel plant (Aldrovanda vesiculosa) snaps
  year: 2018
  resolved: true
- doi: 10.1103/physreve.84.041928
  arxiv: null
  title: Different mechanics of snap-trapping in the two closely related carnivorous
    plants Dionaea muscipula and Aldrovanda vesiculosa
  year: 2011
  resolved: true
- doi: 10.55360/cpn444.sh284
  arxiv: null
  title: Several pygmy Sundew species possess catapult-flypaper traps with repetitive
    function, indicating a possible evolutionary change into aquatic snap traps similar
    to Aldrovanda
  year: 2015
  resolved: true
- doi: 10.1038/srep24989
  arxiv: null
  title: Resting electrical network activity in traps of the aquatic carnivorous plants
    of the genera Aldrovanda and Utricularia
  year: 2016
  resolved: true
tags:
- lock
- capture
- grasp
confidence: 0.35
status: verified
restricted: false
notes: 'This is a sensing-and-logic mechanism rather than a structural one, which
  is why the confidence is the lowest of the seed: the printable counterpart is a
  compliant pawl or a two-set-pressure valve that refuses to commit until it sees
  repeated displacement within a window, so a wiping stroke that brushes the surface
  does not trip a full latch. Overlap: closest to blk_multi_stable_kirigami_trigger_segment
  and blk_latch_slip_threshold_from_friction_pairing (threshold to commit), and it
  is the input-side complement of blk_fdm_printed_bistable_compliant_trigger_grasper;
  card 2 above is its output side (the two displacement stages it gates). Doubt to
  carry: the 30 V in Westermeier 2018 is an experimental electrode setting for dissected
  traps, not a measured biological threshold, and the authors note less potential
  did not guarantee closure while more enforced narrowing, so only the ordering of
  thresholds, not the number, is usable. Masi 2016 recorded spontaneous spikes in
  traps and in trap-free tissue alike, so a printed version must integrate stimulus
  rate rather than stimulus count. No print evidence of any kind in this seed.'
provenance:
  query: Aldrovanda snap trap
  seed: b016
  source: openalex
  worker: b016
  batch: 3
---

# Summed trigger-hair latching threshold

Organism: Aldrovanda vesiculosa and Drosera spp. (Droseraceae; trap trigger hairs and snap-tentacle heads, Dionaea comparative).

Structure. A field of mechanosensitive hairs - about 20 per lobe in Aldrovanda, 3 in Dionaea, one head per sundew tentacle - wired to a motor zone beside the midrib that holds the trap pre-tensioned. Nothing in the structure latches on contact: the hairs only gate the release of stored elastic energy once enough action potentials have arrived.

Function. Stops the plant from spending its fastest, most costly movement on irrelevant contacts: an isolated touch does nothing, one touch may give a partial bend, and only a train of stimuli closes the trap - while a stronger or continued stimulus takes it past closure into the slower narrowing that seals the prey in.

Mechanism. Electro-hydraulic integration with two thresholds: receptor potentials sum, and above the first one potassium fluxes dump turgor in the motor zone and the pre-tensioned midrib bends shut; above a second, larger drive the same tissue continues into narrowing, which the 2018 electrical set-up reproduced as 30 V just guaranteeing closure while more potential enforced the narrowing movement. The sundew version shows the same summation in single bristles - one touch stops the bend at 45-70 degrees, further touching continues it, and chemical stimulation that fires a cascade of action potentials gets a complete 180 degrees. Spontaneous, synchronised spike activity is present even in trap-free tissue and is richer in traps, so the discrimination lives in the summation and thresholds, not in the hair itself.

Scale: organism 2 to 7 mm; proposed brick 40 to 90 mm.

References:
- How the carnivorous waterwheel plant (Aldrovanda vesiculosa) snaps (2018), doi:10.1098/rspb.2018.0012
- Different mechanics of snap-trapping in the two closely related carnivorous plants Dionaea muscipula and Aldrovanda vesiculosa (2011), doi:10.1103/physreve.84.041928
- Several pygmy Sundew species possess catapult-flypaper traps with repetitive function, indicating a possible evolutionary change into aquatic snap traps similar to Aldrovanda (2015), doi:10.55360/cpn444.sh284
- Resting electrical network activity in traps of the aquatic carnivorous plants of the genera Aldrovanda and Utricularia (2016), doi:10.1038/srep24989

Notes. This is a sensing-and-logic mechanism rather than a structural one, which is why the confidence is the lowest of the seed: the printable counterpart is a compliant pawl or a two-set-pressure valve that refuses to commit until it sees repeated displacement within a window, so a wiping stroke that brushes the surface does not trip a full latch. Overlap: closest to blk_multi_stable_kirigami_trigger_segment and blk_latch_slip_threshold_from_friction_pairing (threshold to commit), and it is the input-side complement of blk_fdm_printed_bistable_compliant_trigger_grasper; card 2 above is its output side (the two displacement stages it gates). Doubt to carry: the 30 V in Westermeier 2018 is an experimental electrode setting for dissected traps, not a measured biological threshold, and the authors note less potential did not guarantee closure while more enforced narrowing, so only the ordering of thresholds, not the number, is usable. Masi 2016 recorded spontaneous spikes in traps and in trap-free tissue alike, so a printed version must integrate stimulus rate rather than stimulus count. No print evidence of any kind in this seed.
