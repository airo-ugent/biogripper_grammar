---
id: blk_distal_only_bending_upper_bill
name: Distal-only bending upper bill
organism: Trochilidae (hummingbirds), six species studied with micro-CT and geometric
  morphometrics
structure: 'A slender two-valve beak with uneven stiffness along its length: the lower
  valve stays put through the licking cycle while the upper valve carries localised
  bending zones, so its distal portion lifts while the middle of the bill stays tightly
  closed.'
function: It buys access to long, narrow flowers that exclude less efficient pollinators,
  and it lets the animal actuate a valve at the extreme end of a reach extension without
  leaking along the shaft. That combination is what a narrow-space cleaning tip needs.
mechanism: Flexural rigidity varies along the maxilla, so the load applied during
  feeding bends the compliant distal section instead of the whole shaft, and the mandible
  acts as the stiff counter-valve. Opening the tips while the mid-section stays sealed
  keeps the intraoral squeeze intact, which is what lets distal wringing and tongue
  raking work at the same time as the tip is parted.
bio_scale_mm:
- 2.0
- 10.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: bending zone centre along the shaft
  min: 0.5
  max: 0.9
  unit: fraction of shaft length from base
  note: RSIF 2024 maps bending zones with geometric morphometrics and finds the distal
    maxilla bends upward; positions are not given in mm in the abstract
- name: distal tip opening
  min: 1
  max: 4
  unit: mm
  note: 'design proposal: enough gape to pass a grooved probe while the mid-shaft
    stays sealed'
- name: dorsal wall thinning in the bend zone
  min: 0.4
  max: 1.2
  unit: mm
  note: design proposal for building the flexural rigidity gradient that micro-CT
    shows in the maxilla
- name: flexural rigidity ratio, mid-shaft to bend zone
  min: 2
  max: 10
  unit: ratio
  note: design proposal; the paper measures rigidity from micro-CT but states no ratio
- name: mid-section seal interference
  min: 0.1
  max: 0.5
  unit: mm
  note: keeps the shaft leak-tight while only the tip separates, so wringing still
    works
- name: probe cross-section width
  min: 3
  max: 8
  unit: mm
  note: must fit the gap being cleaned; the biological apparatus is a few mm at the
    tip
- name: shaft length
  min: 60
  max: 110
  unit: mm
  note: my choice for a reach extension carried on a cobot finger
references:
- doi: 10.1098/rsif.2024.0286
  arxiv: null
  title: Upper bill bending as an adaptation for nectar feeding in hummingbirds
  year: 2024
  resolved: true
- doi: 10.1242/jeb.245074
  arxiv: null
  title: 'Nectar feeding beyond the tongue: hummingbirds drink using phase-shifted
    bill opening, flexible tongue flaps and wringing at the tips'
  year: 2023
  resolved: true
tags:
- reach
- conform
- capture
confidence: 0.65
status: verified
restricted: false
notes: 'A monolithic printed probe with a stiff belly and a locally thinned dorsal
  wall opens only at its extreme tip, so it can seat in a slit, admit or discharge
  fluid there, and stay sealed behind the bend along the rest of its length; this
  is the mechanism-class card of the seed for reach into narrow spaces. Overlaps:
  ''Crevice-wedging tapered probe tip'', ''Follow-the-leader telescoping gap entry''
  and ''Root tip penetration of gaps'' for gap entry; ''Retractable anti-buckling
  sheath'' and ''Sponge tool sheath on tapered probe'' for supported slim probes that
  can carry media; ''Antagonistic pre-curved tube probe'' for a different route to
  selective bending; ''Beak gape gauge for media sizing'' and ''Avian cervical two-axis
  condylar joint'' as other avian-derived parts; and card 4 above, which this one
  exists to serve. Weaknesses to record: bill and corolla dimensions are not reported
  in the abstract I read, so bio_scale_mm is derived from the PNAS 2011 figure scales
  (1 mm at the bill tip) and the 6 mm distal tongue zone rather than from any measurement
  in RSIF 2024; and the paper argues its bending claim against earlier literature
  that treated maxillary bending as an optical illusion, so the bending-zone layout
  is the part to test first. The Poiseuille plus Couette flow analysis in that paper
  is the reason to keep a sealed mid-section rather than an open slit along the whole
  shaft. No printed version in any source here.'
provenance:
  query: hummingbird tongue fluid trapping
  seed: r142
  source: openalex
  worker: r142
  batch: 2
---

# Distal-only bending upper bill

Organism: Trochilidae (hummingbirds), six species studied with micro-CT and geometric morphometrics.

Structure. A slender two-valve beak with uneven stiffness along its length: the lower valve stays put through the licking cycle while the upper valve carries localised bending zones, so its distal portion lifts while the middle of the bill stays tightly closed.

Function. It buys access to long, narrow flowers that exclude less efficient pollinators, and it lets the animal actuate a valve at the extreme end of a reach extension without leaking along the shaft. That combination is what a narrow-space cleaning tip needs.

Mechanism. Flexural rigidity varies along the maxilla, so the load applied during feeding bends the compliant distal section instead of the whole shaft, and the mandible acts as the stiff counter-valve. Opening the tips while the mid-section stays sealed keeps the intraoral squeeze intact, which is what lets distal wringing and tongue raking work at the same time as the tip is parted.

Scale: organism 2 to 10 mm; proposed brick 60 to 110 mm.

References:
- Upper bill bending as an adaptation for nectar feeding in hummingbirds (2024), doi:10.1098/rsif.2024.0286
- Nectar feeding beyond the tongue: hummingbirds drink using phase-shifted bill opening, flexible tongue flaps and wringing at the tips (2023), doi:10.1242/jeb.245074

Notes. A monolithic printed probe with a stiff belly and a locally thinned dorsal wall opens only at its extreme tip, so it can seat in a slit, admit or discharge fluid there, and stay sealed behind the bend along the rest of its length; this is the mechanism-class card of the seed for reach into narrow spaces. Overlaps: 'Crevice-wedging tapered probe tip', 'Follow-the-leader telescoping gap entry' and 'Root tip penetration of gaps' for gap entry; 'Retractable anti-buckling sheath' and 'Sponge tool sheath on tapered probe' for supported slim probes that can carry media; 'Antagonistic pre-curved tube probe' for a different route to selective bending; 'Beak gape gauge for media sizing' and 'Avian cervical two-axis condylar joint' as other avian-derived parts; and card 4 above, which this one exists to serve. Weaknesses to record: bill and corolla dimensions are not reported in the abstract I read, so bio_scale_mm is derived from the PNAS 2011 figure scales (1 mm at the bill tip) and the 6 mm distal tongue zone rather than from any measurement in RSIF 2024; and the paper argues its bending claim against earlier literature that treated maxillary bending as an optical illusion, so the bending-zone layout is the part to test first. The Poiseuille plus Couette flow analysis in that paper is the reason to keep a sealed mid-section rather than an open slit along the whole shaft. No printed version in any source here.
