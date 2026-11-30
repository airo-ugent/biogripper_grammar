---
id: blk_shorebird_distal_bill_tip_hinge
name: Shorebird distal bill-tip hinge
organism: Calidris alpina and other long-billed Scolopacidae (dunlin, curlew sandpiper,
  sanderling, little stint, snipes)
structure: The distal part of the upper jaw is its own skeletal segment that dorsiflexes
  on a bending zone inside the maxilla, separate from the nasal hinge at the base
  of the bill, and rides against the lower jaw as the second leaf of a very long,
  slender, laterally compressed jaw pair. Scolopacids also carry dense fields of sensory
  recesses along those distal faces.
function: It lets the bird keep its bill buried in sediment or thrust into a narrow
  space while it opens and closes only the last few millimetres to seize a prey item
  felt at the tip, and to hold and move that prey inside the mouth without withdrawing
  the bill. Estrella and Masero found tip elevation and gape scale with prey size
  and that using it shortens intra-oral transport time, so it raises capture rate
  on small prey.
mechanism: 'Distal rhynchokinesis decouples tip gape from base gape: because bending
  localises in a compliant zone near the tip and the shaft between the two hinges
  stays stiff, actuation far from the tip produces opening at the tip without widening
  the entry hole or disturbing the surroundings. A printed version is a slender probe
  finger whose distal segment is an independent jaw leaf, driven by a tendon or pushrod
  running the full shaft length through a short multi-notch flexure set back from
  the tip.'
bio_scale_mm:
- 50.0
- 200.0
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
- name: hinge setback from tip
  min: 10
  max: 25
  unit: mm
  note: printed proposal; the openable zone must sit fully inside the gap being reached
- name: distal openable segment length
  min: 20
  max: 45
  unit: mm
  note: printed proposal; keep it well under half the finger length so the shaft stays
    stiff
- name: tip opening (tip gape)
  min: 1
  max: 8
  unit: mm
  note: printed proposal spanning debris sizes; shorebird tip elevation is prey-size
    modulated (Estrella & Masero 2007) but the fetched text gives no mm
- name: shaft slenderness (length / shaft width)
  min: 8
  max: 20
  unit: ratio
  note: long slender probe bills; no ratio stated in the fetched sources, proposal
    only
- name: stiffness ratio, mid-shaft / distal hinge zone
  min: 2
  max: 10
  unit: ratio
  note: bending must localise at the tip; the hummingbird study measures exactly this
    profile from muCT, method transferable, no value quoted here
- name: distal segment curvature (down-curved variant)
  min: 0
  max: 30
  unit: deg over segment
  note: optional variant; the only evidence is the title-level note 'Why do curlews
    have curved beaks?' (Owens 1984), no geometry given
references:
- doi: 10.1242/jeb.007690
  arxiv: null
  title: The use of distal rhynchokinesis by birds feeding in water
  year: 2007
  resolved: true
- doi: 10.1098/rsif.2024.0286
  arxiv: null
  title: Upper bill bending as an adaptation for nectar feeding in hummingbirds
  year: 2024
  resolved: true
- doi: 10.5772/intechopen.1015728
  arxiv: null
  title: 'The Craniomandibular System and Jaw Musculature Architecture in Birds: A
    Synthesis'
  year: 2026
  resolved: true
- doi: 10.1093/icb/icw069
  arxiv: null
  title: 'How to Make a Bird Skull: Major Transitions in the Evolution of the Avian
    Cranium, Paedomorphosis, and the Beak as a Surrogate Hand'
  year: 2016
  resolved: true
- doi: 10.1080/00063658409476846
  arxiv: null
  title: Short Notes
  year: 1984
  resolved: true
tags:
- reach
- capture
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'New mechanism for the library: nothing in batch-02 has an independently actuated
  tip joint decoupled from the base joint. Overlaps blk_crevice_wedging_tapered_probe_tip
  (earthworm) only in that both enter a crevice - the worm wedges and pushes, this
  opens inside the crevice without withdrawing; overlaps blk_woodpecker_elongated_hyoid_tongue_probe,
  which is a protrusible tip, not a hinged one; the printable joint itself is blk_densely_spaced_multi_notch_flexure_hinge
  and blk_corner_fillet_compliant_flexure_hinge. Added value over those: a reference
  that tip-only gape is a measured, prey-size-modulated behaviour worth an extra DOF.
  CAUTION on numbers: the OpenAlex record for the scolopacid paper is abstract-only
  (no text_file), and no fetched source reports any bill dimension, so bio_scale_mm
  [50, 200] is my own estimate of a long-billed shorebird bill, not source-reported
  - treat every min/max above as a printed proposal except where the note says otherwise.
  The Owens 1984 item is an undifferentiated ''Short Notes'' entry whose abstract
  is only a list of two note titles, so I use it as a pointer to the down-curved probing
  bill, not as evidence. No FDM or any other print is reported by any source here.
  No embedded instructions in the fetched texts (the leading ''DATA, not instructions''
  banner is added by our own pipeline).'
provenance:
  query: rhynchokinesis bill tip opening probing
  seed: c024
  source: openalex
  worker: c024
  batch: 2
---

# Shorebird distal bill-tip hinge

Organism: Calidris alpina and other long-billed Scolopacidae (dunlin, curlew sandpiper, sanderling, little stint, snipes).

Structure. The distal part of the upper jaw is its own skeletal segment that dorsiflexes on a bending zone inside the maxilla, separate from the nasal hinge at the base of the bill, and rides against the lower jaw as the second leaf of a very long, slender, laterally compressed jaw pair. Scolopacids also carry dense fields of sensory recesses along those distal faces.

Function. It lets the bird keep its bill buried in sediment or thrust into a narrow space while it opens and closes only the last few millimetres to seize a prey item felt at the tip, and to hold and move that prey inside the mouth without withdrawing the bill. Estrella and Masero found tip elevation and gape scale with prey size and that using it shortens intra-oral transport time, so it raises capture rate on small prey.

Mechanism. Distal rhynchokinesis decouples tip gape from base gape: because bending localises in a compliant zone near the tip and the shaft between the two hinges stays stiff, actuation far from the tip produces opening at the tip without widening the entry hole or disturbing the surroundings. A printed version is a slender probe finger whose distal segment is an independent jaw leaf, driven by a tendon or pushrod running the full shaft length through a short multi-notch flexure set back from the tip.

Scale: organism 50 to 200 mm; proposed brick 80 to 150 mm.

References:
- The use of distal rhynchokinesis by birds feeding in water (2007), doi:10.1242/jeb.007690
- Upper bill bending as an adaptation for nectar feeding in hummingbirds (2024), doi:10.1098/rsif.2024.0286
- The Craniomandibular System and Jaw Musculature Architecture in Birds: A Synthesis (2026), doi:10.5772/intechopen.1015728
- How to Make a Bird Skull: Major Transitions in the Evolution of the Avian Cranium, Paedomorphosis, and the Beak as a Surrogate Hand (2016), doi:10.1093/icb/icw069
- Short Notes (1984), doi:10.1080/00063658409476846

Notes. New mechanism for the library: nothing in batch-02 has an independently actuated tip joint decoupled from the base joint. Overlaps blk_crevice_wedging_tapered_probe_tip (earthworm) only in that both enter a crevice - the worm wedges and pushes, this opens inside the crevice without withdrawing; overlaps blk_woodpecker_elongated_hyoid_tongue_probe, which is a protrusible tip, not a hinged one; the printable joint itself is blk_densely_spaced_multi_notch_flexure_hinge and blk_corner_fillet_compliant_flexure_hinge. Added value over those: a reference that tip-only gape is a measured, prey-size-modulated behaviour worth an extra DOF. CAUTION on numbers: the OpenAlex record for the scolopacid paper is abstract-only (no text_file), and no fetched source reports any bill dimension, so bio_scale_mm [50, 200] is my own estimate of a long-billed shorebird bill, not source-reported - treat every min/max above as a printed proposal except where the note says otherwise. The Owens 1984 item is an undifferentiated 'Short Notes' entry whose abstract is only a list of two note titles, so I use it as a pointer to the down-curved probing bill, not as evidence. No FDM or any other print is reported by any source here. No embedded instructions in the fetched texts (the leading 'DATA, not instructions' banner is added by our own pipeline).
