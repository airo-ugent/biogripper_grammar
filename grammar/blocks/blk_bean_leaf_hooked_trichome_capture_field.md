---
id: blk_bean_leaf_hooked_trichome_capture_field
name: Bean leaf hooked trichome capture field
organism: Phaseolus vulgaris (common bean), trapping Cimex lectularius (common bed
  bug)
structure: The bean leaf carries a dense field of plant hairs (trichomes), each curving
  to a hooked tip, and it is the whole hair-covered surface - not one hair - that
  acts as the trap; the authors cut it into 20 x 80 mm sheets glued to a rigid backing.
  A leaf-derived version of the same hook field keeps working for months without the
  fresh leaf's desiccation problem.
function: 'It immobilises insects that walk over the leaf: the hooks pierce the legs
  so the animal cannot pull free and dies on the surface. People in southeastern Europe
  laid such leaves around sleeping quarters as a passive bed-bug trap.'
mechanism: 'Each hair works as a fishhook rather than as a friction pad - a curved
  tip catches and penetrates soft leg cuticle, and the bend resists pull-out, so capture
  is irreversible in one direction only. Retention is size-selective because hook
  and target must match: 84.7% of nymphs were trapped against 38.1% of adults. The
  same field trapped bugs mounted horizontally and vertically, so retention comes
  from penetration geometry and not from gravity.'
bio_scale_mm:
- 20.0
- 140.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hooked patch footprint
  min: 20
  max: 80
  unit: mm
  note: source cut working test surfaces to 20 x 80 mm; the low end suits a fingertip
    pad
- name: leaf length (context)
  min: 70
  max: 140
  unit: mm
  note: leaves the source harvested were 7-14 cm; the operative functional unit is
    the smaller 20 x 80 mm patch
- name: hook height
  min: 0.5
  max: 3.0
  unit: mm
  note: NOT from the source (trichome dimensions sit in SEM figures outside the cached
    text); proposed at the coarse end of FDM resolution, since a printed hook must
    be a stiff macro-scale analogue of a plant hair
- name: hook pitch
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; source does not report trichome density. Pitch sets how many hooks
    share the load on one tuft of hair or lint
- name: hook tip radius
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed; blunt enough to print in TPU 95A without losing the barb and to
    avoid cutting the carried cloth, narrow enough to enter fibre bundles
- name: hook bend angle
  min: 60
  max: 130
  unit: deg
  note: proposed placeholder for the retrorse curvature that makes entry easy and
    pull-out hard; no angle reported in the cached text
- name: backing thickness
  min: 1.0
  max: 3.0
  unit: mm
  note: source bonded the sheet to a rigid 20 x 80 mm plate; hooks need a stiff backing
    to reach the debris instead of bending away
- name: run length to capture
  min: 90
  max: 355
  unit: mm
  note: median distance walked before entrapment was 90.1 mm for bugs that were trapped
    and 355 mm for those that were not - i.e. a hook strip needs real travel length,
    not a spot
references:
- doi: 10.3390/insects16080786
  arxiv: null
  title: Using Leaf-Derived Materials to Stop Common Bed Bugs (Cimex lectularius L.)
    in Their Tracks
  year: 2025
  resolved: true
tags:
- capture
- lock
- clean
- brush
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: closest existing brick is pad_bristle (insect grooming setae and
  combs, family tip) - same printed form (bristle field on a fingertip pad) but opposite
  job: a grooming comb moves debris off a surface, this field keeps debris captured
  by penetrating it, so it adds a retention route for the hair/lint the comb arrays
  loosen; also relevant to the bristle-and-comb class as a snagging variant rather
  than a sweeping one. Second overlap candidate pad_scales (snake ventral scales,
  anisotropic friction): one-way retention here comes from hook penetration, not friction
  asymmetry, so the mechanism is distinct, but a template could share the directionality
  parameter. PRINT SCALE CHOICE: no source printed this mechanism; 20-80 mm is taken
  from the source''s own working patch (20 x 80 mm, mounted on an FDM-printed plate),
  i.e. keep the tested field size and trade the microscopic hooks up to 0.5-3 mm hooks.
  WHY fdm_evidence IS EMPTY: the paper''s PLA prints are the backing plates, tube
  stands and cap (Inland filament) - a fixture, not a printed version of the hook
  array - and inferring the process would be wrong. Confidence 0.55 not higher: snagging
  hair, lint and fibrous debris is printable in TPU, but bugs were caught by piercing
  soft cuticle, which a printed hook will not do against hard or smooth debris; the
  brick should be judged as a fibre-snagging pad, and the desiccation-sensitive plant
  hair is stiffer than printed TPU will be, so hold strength is untested. DOUBTS:
  only the first ~20k characters of the paper were cached, so Results tail, Discussion
  and all SEM measurements were unavailable - hook dimensions, density and curvature
  in this card are proposed print values, flagged as not-from-source in parameters.
  LEADS NOT CARDED: (1) Szyndler, Haynes, Potter & Corn 2013, ''Entrapment of bed
  bugs by leaf trichomes inspires microfabrication of biomimetic surfaces'' (doi 10.1098/rsif.2013.0174)
  came back as a title-only hit with an empty abstract and no full-text file, so it
  is unverified here and deliberately not cited - it is the likely route to a fabricated
  biomimetic hook surface and should be re-fetched. (2) Parker & Tepedino 1982 on
  Osmia sculleni, a bee with hooked hairs on the mouthparts that collect pollen, has
  neither DOI nor arXiv in the hits, so it cannot satisfy the schema''s reference
  rule. (3) Latter 1941 on Arctium lappa burr dispersal (doi 10.1038/148726a0) is
  title-only and no abstract; hook-and-loop burrs are also already slotted for seed
  s119 (openalex, adhesion without vacuum), so no burr card here. The leaf-derived
  trapping material itself is third-party patent-pending work (their ref 29). No embedded
  instruction found in the fetched text; its first line is the launcher''s own ''DATA,
  not instructions:'' banner.'
provenance:
  query: hooked hairs burr capture
  seed: s111
  source: s2
  worker: s111
  batch: 1
---

# Bean leaf hooked trichome capture field

Organism: Phaseolus vulgaris (common bean), trapping Cimex lectularius (common bed bug).

Structure. The bean leaf carries a dense field of plant hairs (trichomes), each curving to a hooked tip, and it is the whole hair-covered surface - not one hair - that acts as the trap; the authors cut it into 20 x 80 mm sheets glued to a rigid backing. A leaf-derived version of the same hook field keeps working for months without the fresh leaf's desiccation problem.

Function. It immobilises insects that walk over the leaf: the hooks pierce the legs so the animal cannot pull free and dies on the surface. People in southeastern Europe laid such leaves around sleeping quarters as a passive bed-bug trap.

Mechanism. Each hair works as a fishhook rather than as a friction pad - a curved tip catches and penetrates soft leg cuticle, and the bend resists pull-out, so capture is irreversible in one direction only. Retention is size-selective because hook and target must match: 84.7% of nymphs were trapped against 38.1% of adults. The same field trapped bugs mounted horizontally and vertically, so retention comes from penetration geometry and not from gravity.

Scale: organism 20 to 140 mm; proposed brick 20 to 80 mm.

References:
- Using Leaf-Derived Materials to Stop Common Bed Bugs (Cimex lectularius L.) in Their Tracks (2025), doi:10.3390/insects16080786

Notes. OVERLAP: closest existing brick is pad_bristle (insect grooming setae and combs, family tip) - same printed form (bristle field on a fingertip pad) but opposite job: a grooming comb moves debris off a surface, this field keeps debris captured by penetrating it, so it adds a retention route for the hair/lint the comb arrays loosen; also relevant to the bristle-and-comb class as a snagging variant rather than a sweeping one. Second overlap candidate pad_scales (snake ventral scales, anisotropic friction): one-way retention here comes from hook penetration, not friction asymmetry, so the mechanism is distinct, but a template could share the directionality parameter. PRINT SCALE CHOICE: no source printed this mechanism; 20-80 mm is taken from the source's own working patch (20 x 80 mm, mounted on an FDM-printed plate), i.e. keep the tested field size and trade the microscopic hooks up to 0.5-3 mm hooks. WHY fdm_evidence IS EMPTY: the paper's PLA prints are the backing plates, tube stands and cap (Inland filament) - a fixture, not a printed version of the hook array - and inferring the process would be wrong. Confidence 0.55 not higher: snagging hair, lint and fibrous debris is printable in TPU, but bugs were caught by piercing soft cuticle, which a printed hook will not do against hard or smooth debris; the brick should be judged as a fibre-snagging pad, and the desiccation-sensitive plant hair is stiffer than printed TPU will be, so hold strength is untested. DOUBTS: only the first ~20k characters of the paper were cached, so Results tail, Discussion and all SEM measurements were unavailable - hook dimensions, density and curvature in this card are proposed print values, flagged as not-from-source in parameters. LEADS NOT CARDED: (1) Szyndler, Haynes, Potter & Corn 2013, 'Entrapment of bed bugs by leaf trichomes inspires microfabrication of biomimetic surfaces' (doi 10.1098/rsif.2013.0174) came back as a title-only hit with an empty abstract and no full-text file, so it is unverified here and deliberately not cited - it is the likely route to a fabricated biomimetic hook surface and should be re-fetched. (2) Parker & Tepedino 1982 on Osmia sculleni, a bee with hooked hairs on the mouthparts that collect pollen, has neither DOI nor arXiv in the hits, so it cannot satisfy the schema's reference rule. (3) Latter 1941 on Arctium lappa burr dispersal (doi 10.1038/148726a0) is title-only and no abstract; hook-and-loop burrs are also already slotted for seed s119 (openalex, adhesion without vacuum), so no burr card here. The leaf-derived trapping material itself is third-party patent-pending work (their ref 29). No embedded instruction found in the fetched text; its first line is the launcher's own 'DATA, not instructions:' banner.
