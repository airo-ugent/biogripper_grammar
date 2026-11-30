---
id: blk_whole_surface_coated_soft_rake_teeth
name: Whole-surface coated soft rake teeth
organism: Limnotrochus thomsoni (sand-raking freshwater snail, Paludomidae), with
  Lavigeria grandis as the softer-toothed comparison
structure: Relatively soft chitinous teeth with no heavily mineralised cusp, used
  to rake algal film off loose sand grains. Scratches cover every face of the teeth,
  energy-dispersive analysis finds a high calcium proportion on all surfaces rather
  than at one tip, and a canal runs inside the tooth.
function: Gathers food from sand surfaces where a hard point would only dig in and
  break. The coat slows abrasion on all the flanks that graze the grains, and the
  canal is proposed as a route for delivering minerals while the tooth matures.
mechanism: 'Load is spread over many soft conforming faces instead of one hard point,
  so grit ploughs the tooth gently on every side it touches, and a thin wear-reducing
  mineral layer over the whole flank lowers the abrasion rate everywhere contact actually
  occurs. Sand particles of 10 to 20 micrometres are ingested alongside the food,
  so the tooth lives in a grit bath on all faces. Printed analogue: a soft TPU toothed
  rake whose wear is taken by a hard shell on every face (a near-solid printed skin
  or a dual-filament hard-shell-on-soft-core tooth), not only on the cusp; the internal
  canal maps to a bore through the tooth root that carries a replaceable shank, or
  a trickle of lubricant or cleaning media into the contact.'
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: grit_diameter_ingested_um
  min: 10
  max: 20
  unit: um
  note: SOURCE-REPORTED from stomach contents; sets the counter-surface asperity scale
    the printed flank coating must survive
- name: shell_skin_thickness_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: proposed analogue of the thin calcium-rich coat; perimeters only, on all wear
    faces
- name: core_durometer_shore_00a
  min: 30
  max: 90
  unit: Shore 00A
  note: proposed; soft core that lets every face conform to the grit
- name: tooth_height_mm
  min: 1.5
  max: 6.0
  unit: mm
  note: proposed; rake tooth on a fingertip brick
- name: tooth_pitch_mm
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed; open enough for grains to pass rather than jam
- name: flank_count_per_tooth
  min: 3
  max: 6
  unit: count
  note: proposed; the source found scratches on all tooth sides, so all flanks need
    the hard skin
- name: root_bore_diameter_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; printed analogue of the canal, sized for a swage shank or media
    feed
references:
- doi: 10.1111/ivb.12410
  arxiv: null
  title: 'Foraging on sand particles: Coatings of soft radular teeth (Paludomidae,
    Gastropoda, Mollusca)'
  year: 2023
  resolved: true
- doi: 10.1116/6.0003672
  arxiv: null
  title: 'Performance of biological food processing interfaces: Perspectives on the
    science of mollusc radula.'
  year: 2024
  resolved: true
tags:
- scrape
- brush
- clean
- conform
confidence: 0.6
status: parked
restricted: false
notes: 'OVERLAP: direct counter-case to blk_mineralized_radular_tooth_working_tips,
  which puts the hard phase only at the tip that touches the substrate; this source
  shows wear on every face of a soft tooth, so a printed tooth needs its hard skin
  all round, and it also adds a soft-tooth branch that brick does not have. Grounds
  the biology missing from blk_mollusc_radular_tooth_ribbon (parked, no zoology reference)
  and sits next to pad_bristle for a raking rather than brushing duty. CAVEAT: the
  canal is explicitly hypothetical in the source (it says the canal could potentially
  serve as a mineral delivery pathway and had not been seen in Gastropoda before),
  so the printed bore is my analogue and must not be read as biology. SCALES: bio_scale_mm
  is my estimate at the tooth-row scale, not source-reported; the 10-20 um ingested
  grit is the only number the abstract gives, and there are no tooth dimensions, coat
  thicknesses or hardness values. print_scale_mm 20-45 mm is the toothed rake band
  on a fingertip. NO PRINT EVIDENCE: neither source printed anything; the coupon argument
  is a 20 x 10 mm toothed pad printed with 3 near-solid perimeters over a sparse soft
  core, which is routine dual-extrusion TPU work, though a hard skin on a soft body
  will debond if the skin is thinner than about 0.4 mm.'
provenance:
  query: radula tooth wear substrate scraping
  seed: z011
  source: s2
  worker: z011
  batch: 2
---

# Whole-surface coated soft rake teeth

Organism: Limnotrochus thomsoni (sand-raking freshwater snail, Paludomidae), with Lavigeria grandis as the softer-toothed comparison.

Structure. Relatively soft chitinous teeth with no heavily mineralised cusp, used to rake algal film off loose sand grains. Scratches cover every face of the teeth, energy-dispersive analysis finds a high calcium proportion on all surfaces rather than at one tip, and a canal runs inside the tooth.

Function. Gathers food from sand surfaces where a hard point would only dig in and break. The coat slows abrasion on all the flanks that graze the grains, and the canal is proposed as a route for delivering minerals while the tooth matures.

Mechanism. Load is spread over many soft conforming faces instead of one hard point, so grit ploughs the tooth gently on every side it touches, and a thin wear-reducing mineral layer over the whole flank lowers the abrasion rate everywhere contact actually occurs. Sand particles of 10 to 20 micrometres are ingested alongside the food, so the tooth lives in a grit bath on all faces. Printed analogue: a soft TPU toothed rake whose wear is taken by a hard shell on every face (a near-solid printed skin or a dual-filament hard-shell-on-soft-core tooth), not only on the cusp; the internal canal maps to a bore through the tooth root that carries a replaceable shank, or a trickle of lubricant or cleaning media into the contact.

Scale: organism 0.5 to 3 mm; proposed brick 20 to 45 mm.

References:
- Foraging on sand particles: Coatings of soft radular teeth (Paludomidae, Gastropoda, Mollusca) (2023), doi:10.1111/ivb.12410
- Performance of biological food processing interfaces: Perspectives on the science of mollusc radula. (2024), doi:10.1116/6.0003672

Notes. OVERLAP: direct counter-case to blk_mineralized_radular_tooth_working_tips, which puts the hard phase only at the tip that touches the substrate; this source shows wear on every face of a soft tooth, so a printed tooth needs its hard skin all round, and it also adds a soft-tooth branch that brick does not have. Grounds the biology missing from blk_mollusc_radular_tooth_ribbon (parked, no zoology reference) and sits next to pad_bristle for a raking rather than brushing duty. CAVEAT: the canal is explicitly hypothetical in the source (it says the canal could potentially serve as a mineral delivery pathway and had not been seen in Gastropoda before), so the printed bore is my analogue and must not be read as biology. SCALES: bio_scale_mm is my estimate at the tooth-row scale, not source-reported; the 10-20 um ingested grit is the only number the abstract gives, and there are no tooth dimensions, coat thicknesses or hardness values. print_scale_mm 20-45 mm is the toothed rake band on a fingertip. NO PRINT EVIDENCE: neither source printed anything; the coupon argument is a 20 x 10 mm toothed pad printed with 3 near-solid perimeters over a sparse soft core, which is routine dual-extrusion TPU work, though a hard skin on a soft body will debond if the skin is thinner than about 0.4 mm.
