---
id: blk_hard_backed_deformable_scraper_lip
name: Hard-backed deformable scraper lip
organism: 'none — laboratory cleaning tool: an elastically deformable Pt wedge lip
  carried on a rigid silicon cantilever backing'
structure: 'A two-material edge: a brittle, rigid support (a 450 µm tipless Si cantilever,
  k ~0.7 N/m, or a conventional contact-mode cantilever, k ~4 N/m, whose own apex
  is milled away) finished with a wedge of elastically deformable Pt, 8 µm wide and
  300 nm tall, deposited across its underside.'
function: It scrapes and sweeps repeatedly without destroying either itself or the
  surface it travels over. The source's blade survived more than 100 contact-mode
  cleaning scans with its geometry intact, cleaning as well at the end as at the start,
  where a bare silicon apex would chip and a pointy tip would tear the sheet.
mechanism: 'Compliance is bought from two independent places: the backing bends in
  cantilever deflection to hold a set normal load, and the lip itself flattens under
  pressure instead of gouging because the wedge spreads the load over a line contact.
  The hard brittle backing keeps the lip positioned while the soft ductile metal does
  the touching, which is why the recipe is repeated on clipped commercial cantilevers
  by trading a stiffer backing for the same soft wedge, and why the lip can be milled
  off and rebuilt on a used backing. The failure mode the source flags is chemical
  rather than mechanical: Pt''s very low affinity for hydrocarbons makes it poor at
  lifting adventitious carbon, and carbide-forming Cr, Ti or W are proposed instead,
  though they are harder to deposit as a wedge.'
bio_scale_mm:
- 0.0003
- 0.45
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence:
- Conventional contact-mode Si cantilevers converted by milling the apex off with
  a focused ion beam and depositing a new 8 µm Pt wedge in its place (Yegin, Pehlivanoğlu,
  Kasırga 2026). FIB milling plus FIB induced deposition, not a polymer 3-D print;
  it is the seed's only evidence of a replaceable, reworkable scraper head.
actuation:
- passive
- host_jaw
parameters:
- name: backing_stiffness_N_per_m
  min: 0.7
  max: 4
  unit: N/m
  note: 'source: 450 µm tipless Si cantilever ~0.7 N/m, clipped conventional contact-mode
    cantilever ~4 N/m; stiffer backing for stiffer coatings'
- name: lip_protrusion_mm
  min: 0.0003
  max: 0.4
  unit: mm
  note: source wedge stands 300 nm off the backing; lower bound is the source value,
    upper bound is the thinnest printable TPU lip
- name: lip_width_mm
  min: 0.008
  max: 30
  unit: mm
  note: source 8 µm; printed squeegee lip spanning a fingertip
- name: material_pair
  min: null
  max: null
  unit: null
  note: hard backing (Si, printed PETG or PLA) plus an elastically deformable lip
    (Pt, printed TPU 95A); the paper itself only proves the Pt version
- name: scans_before_wear
  min: 1
  max: 100
  unit: cleaning scans
  note: source observed geometry retained after more than 100 contact-mode scans,
    so >100 is a floor, not a limit
- name: normal_force_uN
  min: 0.0272
  max: 1.84
  unit: µN
  note: the forces the intact lip was driven at in the source's cleaning runs
- name: line_load_N_per_m
  min: 3.4
  max: 230
  unit: N/m
  note: my derivation from those forces over the 8 µm lip, the scale-invariant way
    to match a printed blade to this soft-lip regime
- name: lip_replacement
  min: null
  max: null
  unit: null
  note: 'reworkable head: the source rebuilds the lip on a used backing by stripping
    the old apex and depositing a new wedge, the printed equivalent being a snap-in
    TPU lip on a PETG body'
references:
- doi: null
  arxiv: '2604.11595'
  title: Pt-wedge squeegee cleaning of two-dimensional materials and heterostructures
  year: 2026
  resolved: true
tags:
- scrape
- wipe
- clean
- conform
confidence: 0.65
status: rejected
restricted: false
notes: 'Third separable mechanism from the one usable hit; organism is none by the
  application-paper rule. NO FDM EVIDENCE: the seed''s two hits never say FDM, FFF,
  fused filament or filament printer, so fdm_evidence is empty and the class gate
  ''printed scrapers, squeegees and inside-corner wedge tips (FDM evidence decides)''
  is not met. FIB is recorded in other_print_evidence as an additive, non-polymer
  build, and labelled as such so nobody mistakes it for a print of the brick. Measurements
  carried by this card: k ~0.7 N/m tipless versus ~4 N/m clipped conventional cantilevers;
  8 µm wide, 300 nm tall Pt wedge; cleaning at 27.2, 89.7 and 102.5 nN, and 1.84 µN
  on the stiffer encapsulated stack; geometry retained and cleaning still effective
  after more than 100 scans, with only scraped-off contaminant adhering to the lip.
  Durability is demonstrated for Pt only - no polymer, no printed blade is tested
  in the source - which is why confidence sits at 0.65 rather than with the geometry-only
  card. Maintenance implication worth carrying into the template: the lip collects
  what it scrapes, so a printed squeegee tip needs a purge or a wipe-off stroke against
  a counter-edge to hold its rate over 100 cycles. Overlap: this is the same hard-backing-plus-soft-lip
  architecture that tip_nail_scoop already lists (''duck lingual nail hard-backed
  soft tip'', ''soft TPU fingertip with embedded nail'', ''fingernail-backed soft
  fingertip pad''); what it adds for that brick is a measured wear count (>100 cycles)
  and two cantilever stiffnesses, neither of which tip_nail_scoop has a parameter
  for. Not carded from this paper: the passing mention of elastomer flake pickup and
  deterministic micromanipulator transfer, which carries no geometry or measurement.'
provenance:
  query: squeegee
  seed: k004
  source: arxiv
  worker: k004
  batch: 4
---

# Hard-backed deformable scraper lip

Organism: none — laboratory cleaning tool: an elastically deformable Pt wedge lip carried on a rigid silicon cantilever backing.

Structure. A two-material edge: a brittle, rigid support (a 450 µm tipless Si cantilever, k ~0.7 N/m, or a conventional contact-mode cantilever, k ~4 N/m, whose own apex is milled away) finished with a wedge of elastically deformable Pt, 8 µm wide and 300 nm tall, deposited across its underside.

Function. It scrapes and sweeps repeatedly without destroying either itself or the surface it travels over. The source's blade survived more than 100 contact-mode cleaning scans with its geometry intact, cleaning as well at the end as at the start, where a bare silicon apex would chip and a pointy tip would tear the sheet.

Mechanism. Compliance is bought from two independent places: the backing bends in cantilever deflection to hold a set normal load, and the lip itself flattens under pressure instead of gouging because the wedge spreads the load over a line contact. The hard brittle backing keeps the lip positioned while the soft ductile metal does the touching, which is why the recipe is repeated on clipped commercial cantilevers by trading a stiffer backing for the same soft wedge, and why the lip can be milled off and rebuilt on a used backing. The failure mode the source flags is chemical rather than mechanical: Pt's very low affinity for hydrocarbons makes it poor at lifting adventitious carbon, and carbide-forming Cr, Ti or W are proposed instead, though they are harder to deposit as a wedge.

Scale: organism 0.0003 to 0.45 mm; proposed brick 12 to 35 mm.

Other print evidence (not FDM):
- Conventional contact-mode Si cantilevers converted by milling the apex off with a focused ion beam and depositing a new 8 µm Pt wedge in its place (Yegin, Pehlivanoğlu, Kasırga 2026). FIB milling plus FIB induced deposition, not a polymer 3-D print; it is the seed's only evidence of a replaceable, reworkable scraper head.

References:
- Pt-wedge squeegee cleaning of two-dimensional materials and heterostructures (2026), arXiv:2604.11595

Notes. Third separable mechanism from the one usable hit; organism is none by the application-paper rule. NO FDM EVIDENCE: the seed's two hits never say FDM, FFF, fused filament or filament printer, so fdm_evidence is empty and the class gate 'printed scrapers, squeegees and inside-corner wedge tips (FDM evidence decides)' is not met. FIB is recorded in other_print_evidence as an additive, non-polymer build, and labelled as such so nobody mistakes it for a print of the brick. Measurements carried by this card: k ~0.7 N/m tipless versus ~4 N/m clipped conventional cantilevers; 8 µm wide, 300 nm tall Pt wedge; cleaning at 27.2, 89.7 and 102.5 nN, and 1.84 µN on the stiffer encapsulated stack; geometry retained and cleaning still effective after more than 100 scans, with only scraped-off contaminant adhering to the lip. Durability is demonstrated for Pt only - no polymer, no printed blade is tested in the source - which is why confidence sits at 0.65 rather than with the geometry-only card. Maintenance implication worth carrying into the template: the lip collects what it scrapes, so a printed squeegee tip needs a purge or a wipe-off stroke against a counter-edge to hold its rate over 100 cycles. Overlap: this is the same hard-backing-plus-soft-lip architecture that tip_nail_scoop already lists ('duck lingual nail hard-backed soft tip', 'soft TPU fingertip with embedded nail', 'fingernail-backed soft fingertip pad'); what it adds for that brick is a measured wear count (>100 cycles) and two cantilever stiffnesses, neither of which tip_nail_scoop has a parameter for. Not carded from this paper: the passing mention of elastomer flake pickup and deterministic micromanipulator transfer, which carries no geometry or measurement.
