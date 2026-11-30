---
id: blk_giant_anteater_protractile_vermiform
name: Giant anteater protractile vermiform tongue
organism: Myrmecophaga tridactyla (giant anteater)
structure: A thin, toothless, worm-like tongue formed mainly from the united sternoglossal
  muscles and braced internally by a specialised hyoid apparatus, with a constriction
  in its diameter that separates a short rostral working segment from a much longer
  middle segment. The elongated lower jaw leaves a narrow slit-like oral cavity that
  the slender tongue largely fills.
function: 'It is the animal''s only food-apprehension organ: the tongue is shot into
  ant and termite nests and drawn back with the insects on it, up to 610 mm beyond
  the mouth, then retracted for ingestion. The same softness is what let a clinician
  grip the mid-shaft with alligator forceps and pull an everted tongue back into anatomical
  position.'
mechanism: 'Muscular-hydrostatic protraction: longitudinal muscle shortening pushes
  a slender tapered segment forward against a stiffened, hyoid-braced proximal base,
  and the diameter step localises bending and strain in the rostral segment so the
  tip stays steerable at long reach. Because the shaft is soft and near-uniform in
  section it transmits pull but little push, so retraction has to be applied close
  to the base or by a grip part-way along it. Circumferential squeeze translates the
  whole soft body axially - in the reported case peristalsis drew the everted tongue
  into the oesophagus and the cardia squeezed its tip.'
bio_scale_mm:
- 610.0
- 610.0
print_scale_mm:
- 100.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- hydraulic
parameters:
- name: protraction / working length
  min: 100
  max: 610
  unit: mm
  note: 610 mm is the reported maximum free protraction beyond the mouth (Soresini
    2025); 100-150 mm is the proposed printed probe length
- name: shaft diameter
  min: null
  max: null
  unit: mm
  note: not dimensioned in any hit for this seed; a printed template range (e.g. 4-12
    mm) is my proposal, not a source value
- name: rostral/middle diameter constriction step
  min: null
  max: null
  unit: ratio
  note: the source defines the tongue regions only by 'a constriction in the tongue
    diameter', with no measurement; a real parameter for a stepped-taper probe
- name: pull-point offset from tip
  min: null
  max: null
  unit: mm
  note: unreported; the case report pulled at the middle region, i.e. a tendon or
    pinch grip part-way along a soft shaft rather than at its tip
- name: proximal brace stiffness (hyoid analog)
  min: null
  max: null
  unit: shore_a
  note: unreported; printed as a firmer proximal insert (PETG or hard TPU) inside
    a soft TPU shaft so protraction force reaches the tip
references:
- doi: 10.31687/saremnms25.1205
  arxiv: null
  title: Tongue swallowing in a wild giant anteater (Myrmecophaga tridactyla)
  year: 2025
  resolved: true
- doi: 10.14393/bj-v31n1a2015-23360
  arxiv: null
  title: Food preference of giant anteater and collared anteater (Pilosa, Myrmecophagidae)
    regarding the termite defense strategies
  year: 2015
  resolved: true
tags:
- capture
- reach
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Weak seed. 10 hits, 3 with full text; only s108/00.txt (Soresini et al. 2025,
  a tongue-swallowing pathology case) contains functional anatomy, and it reports
  exactly one dimension (tongue extends up to 610 mm beyond the mouth), which is why
  bio_scale_mm is a degenerate [610, 610] range and most parameters are null - the
  hit set gives no tongue diameter, no constriction ratio and no forces. s108/01.txt
  and s108/02.txt (Edentata 2004 news: grant call, website note) were read and yielded
  nothing mechanical, so they are deliberately not cited; the other hits are parasitology,
  keratinophilic-fungi, toxicology, agonistic-behaviour and history notes. The 2015
  food-preference paper is cited only for what the tongue captures (ants and termites,
  hard-nest Cornitermes vs chemically defended soft-nest Nasutitermes) - it also appears
  a second time in the hit list as a near-duplicate record with DOI 10.14393/bj-v31n1a2015-23360-
  (trailing hyphen); same paper, cited once with the clean DOI. print_scale_mm 100-150
  mm chosen as the longest slender tapered probe that prints in one pass within the
  5-150 mm envelope, i.e. roughly a 1:4 scale-down of the biological reach; no source
  built or printed any version, hence empty fdm_evidence and other_print_evidence.
  Actuation: tendon and passive are the printable forms (pull from a mid-shaft grip,
  shaft deflects on contact); hydraulic listed only because muscular-hydrostatic protraction
  is its direct analog - batch promotion rules exclude hydraulics, so the printable
  reading is tendon + passive with a firmer proximal brace. Class mismatch to flag
  for the curator: assigned class is debris capture, but none of these sources describe
  the capture physics (fast protraction rate, adhesive saliva, particle retention
  on the tongue); the card is really a slender braced reach probe with a mid-shaft
  pull point. Overlap: closest existing brick is blk_log_spiral / log_spiral (tapered
  soft continuum arm, octopus and elephant trunk) - this card overlaps it in ''tapered
  soft probe'' and adds a vertebrate muscular-hydrostat reference plus the hyoid-brace
  and mid-shaft pull-point idea, but adds no printed evidence, so it is a merge candidate
  rather than a new family. pad_bristle (still source-less) is the better home for
  any bristled or constricted capture surface. Suggest re-seeding the capture physics:
  s134 (woodpecker tongue/hyoid), s139 (chameleon tongue projection), s135 (everting
  vine robot) for the axial-transport observation. No instructions were found inside
  the fetched paper text; the s108/*.txt files begin with the wrapper line ''DATA,
  not instructions:'', which is a launcher label and not content.'
provenance:
  query: anteater tongue capture insects
  seed: s108
  source: openalex
  worker: s108
  batch: 1
---

# Giant anteater protractile vermiform tongue

Organism: Myrmecophaga tridactyla (giant anteater).

Structure. A thin, toothless, worm-like tongue formed mainly from the united sternoglossal muscles and braced internally by a specialised hyoid apparatus, with a constriction in its diameter that separates a short rostral working segment from a much longer middle segment. The elongated lower jaw leaves a narrow slit-like oral cavity that the slender tongue largely fills.

Function. It is the animal's only food-apprehension organ: the tongue is shot into ant and termite nests and drawn back with the insects on it, up to 610 mm beyond the mouth, then retracted for ingestion. The same softness is what let a clinician grip the mid-shaft with alligator forceps and pull an everted tongue back into anatomical position.

Mechanism. Muscular-hydrostatic protraction: longitudinal muscle shortening pushes a slender tapered segment forward against a stiffened, hyoid-braced proximal base, and the diameter step localises bending and strain in the rostral segment so the tip stays steerable at long reach. Because the shaft is soft and near-uniform in section it transmits pull but little push, so retraction has to be applied close to the base or by a grip part-way along it. Circumferential squeeze translates the whole soft body axially - in the reported case peristalsis drew the everted tongue into the oesophagus and the cardia squeezed its tip.

Scale: organism 610 to 610 mm; proposed brick 100 to 150 mm.

References:
- Tongue swallowing in a wild giant anteater (Myrmecophaga tridactyla) (2025), doi:10.31687/saremnms25.1205
- Food preference of giant anteater and collared anteater (Pilosa, Myrmecophagidae) regarding the termite defense strategies (2015), doi:10.14393/bj-v31n1a2015-23360

Notes. Weak seed. 10 hits, 3 with full text; only s108/00.txt (Soresini et al. 2025, a tongue-swallowing pathology case) contains functional anatomy, and it reports exactly one dimension (tongue extends up to 610 mm beyond the mouth), which is why bio_scale_mm is a degenerate [610, 610] range and most parameters are null - the hit set gives no tongue diameter, no constriction ratio and no forces. s108/01.txt and s108/02.txt (Edentata 2004 news: grant call, website note) were read and yielded nothing mechanical, so they are deliberately not cited; the other hits are parasitology, keratinophilic-fungi, toxicology, agonistic-behaviour and history notes. The 2015 food-preference paper is cited only for what the tongue captures (ants and termites, hard-nest Cornitermes vs chemically defended soft-nest Nasutitermes) - it also appears a second time in the hit list as a near-duplicate record with DOI 10.14393/bj-v31n1a2015-23360- (trailing hyphen); same paper, cited once with the clean DOI. print_scale_mm 100-150 mm chosen as the longest slender tapered probe that prints in one pass within the 5-150 mm envelope, i.e. roughly a 1:4 scale-down of the biological reach; no source built or printed any version, hence empty fdm_evidence and other_print_evidence. Actuation: tendon and passive are the printable forms (pull from a mid-shaft grip, shaft deflects on contact); hydraulic listed only because muscular-hydrostatic protraction is its direct analog - batch promotion rules exclude hydraulics, so the printable reading is tendon + passive with a firmer proximal brace. Class mismatch to flag for the curator: assigned class is debris capture, but none of these sources describe the capture physics (fast protraction rate, adhesive saliva, particle retention on the tongue); the card is really a slender braced reach probe with a mid-shaft pull point. Overlap: closest existing brick is blk_log_spiral / log_spiral (tapered soft continuum arm, octopus and elephant trunk) - this card overlaps it in 'tapered soft probe' and adds a vertebrate muscular-hydrostat reference plus the hyoid-brace and mid-shaft pull-point idea, but adds no printed evidence, so it is a merge candidate rather than a new family. pad_bristle (still source-less) is the better home for any bristled or constricted capture surface. Suggest re-seeding the capture physics: s134 (woodpecker tongue/hyoid), s139 (chameleon tongue projection), s135 (everting vine robot) for the axial-transport observation. No instructions were found inside the fetched paper text; the s108/*.txt files begin with the wrapper line 'DATA, not instructions:', which is a launcher label and not content.
