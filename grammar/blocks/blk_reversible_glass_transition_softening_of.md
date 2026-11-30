---
id: blk_reversible_glass_transition_softening_of
name: Reversible glass-transition softening of sucker teeth
organism: Loligo vulgaris (European common squid) sucker ring teeth; same thermoplastic
  behaviour reported for Dosidicus gigas
structure: 'The toothed sucker ring is a semicrystalline protein assembly: hydrogen-bonded
  β-sheet nanodomains acting as physical cross-links, dispersed in an amorphous protein
  phase that carries the glass transition. There is no mineral and no covalent cross-linking.'
function: It keeps the grappling teeth hard enough to penetrate and hold prey at habitat
  temperature, and lets the whole ring soften reversibly - and be re-shaped - when
  it is warmed, with no muscle or valve doing the switching.
mechanism: 'Stiffness is set by whether the amorphous phase is below or above its
  glass transition, measured at about 35 C in this material: crossing it drops the
  modulus from the GPa range to the MPa range, and even small excursions above habitat
  temperature cost up to 40 percent of the modulus. The transition is reversible on
  cooling because the load-bearing network is held by physical bonds that re-form.
  The same physical bonding makes the material thermoplastic - it can be melted and
  re-shaped repeatedly, and reconstituted below 100 C in water, with little loss of
  mechanical performance afterwards.'
bio_scale_mm:
- 1.0
- 30.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: glass transition of the working element
  min: 35
  max: 35
  unit: degC
  note: source-reported for L. vulgaris sucker ring teeth (Helft 2024)
- name: modulus loss across the transition
  min: 40
  max: 40
  unit: '%'
  note: 'source: up to 40% modulus loss for small deviations above habitat temperature'
- name: modulus state below/above transition
  min: null
  max: null
  unit: GPa then MPa
  note: source gives ranges only (GPa-range softening to MPa-range modulus), no numbers
- name: reset/re-shape temperature
  min: null
  max: 100
  unit: degC
  note: 'source: reconstituted by processing in water below 100 C; also melt-and-reshape
    repeatedly (Hiew 2016 review)'
- name: service window for a printed PLA/PETG version
  min: 20
  max: 70
  unit: degC
  note: 'proposed: PLA/PETG glass transitions sit higher than 35 C, so hot water or
    a warm surface is the switch; not from the sources'
- name: blade/pad thickness
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; thin enough to heat through in seconds, thick enough to scrape
- name: switching cycles without loss
  min: null
  max: null
  unit: count
  note: sources say repeated melting/reshaping gives no or only minimal loss but do
    not count cycles
references:
- doi: 10.1093/icb/icae005
  arxiv: null
  title: Thermomechanical and Morphological Properties of Loligo vulgaris Squid Sucker
    Ring Teeth
  year: 2024
  resolved: true
- doi: 10.1088/1748-3190/11/5/055003
  arxiv: null
  title: The role of water on the structure and mechanical properties of a thermoplastic
    natural block co-polymer from squid sucker ring teeth
  year: 2016
  resolved: true
- doi: 10.1021/acsbiomaterials.6b00284
  arxiv: null
  title: 'Squid Sucker Ring Teeth: Multiscale Structure-Property Relationships, Sequencing,
    and Protein Engineering of a Thermoplastic Biopolymer'
  year: 2016
  resolved: true
- doi: 10.32657/10356/66023
  arxiv: null
  title: Preparation and characterization of biomimetic materials inspired by jumbo
    squid sucker ring teeth
  year: 2016
  resolved: true
tags:
- stiffen
- conform
- scrape
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'Fit for this batch: a stiffness switch with no tendon and no servo - the stimulus
  is temperature, which suits a wiping/scraping gripper that dips in hot water. Overlaps:
  blk_joule_heated_pla_stiffness_switching (''Joule-heated PLA stiffness-switching
  finger'') is the same physical principle with an engineering source and no organism,
  so this card''s contribution is the biological grounding plus the wet-heat/reset
  route and the measured numbers (35 C transition, MPa/GPa state change, up to 40%
  loss); blk_thermally_re_settable_printed_hook overlaps the ''melt and re-shape repeatedly''
  side. Do not duplicate the Joule-heated brick''s coil design - the difference to
  test here is switching by warm water/contact heat instead of embedded heater current.
  CAVEATS: no source printed a FDM version (empty evidence lists); bio_scale_mm is
  inferred, not source-reported (the thesis full text truncated in the front matter
  before any dimension); the three-decade modulus swing of the protein is NOT reproducible
  with PLA/PETG/TPU in a 20-70 C window, so a printed brick gets a partial, gradient
  switch - that is why confidence is 0.5, not higher. ''other'' in actuation means
  thermal (hot water or Joule heating), ''passive'' that the switch needs no dedicated
  actuator.'
provenance:
  query: squid sucker ring teeth
  seed: b034
  source: openalex
  worker: b034
  batch: 3
---

# Reversible glass-transition softening of sucker teeth

Organism: Loligo vulgaris (European common squid) sucker ring teeth; same thermoplastic behaviour reported for Dosidicus gigas.

Structure. The toothed sucker ring is a semicrystalline protein assembly: hydrogen-bonded β-sheet nanodomains acting as physical cross-links, dispersed in an amorphous protein phase that carries the glass transition. There is no mineral and no covalent cross-linking.

Function. It keeps the grappling teeth hard enough to penetrate and hold prey at habitat temperature, and lets the whole ring soften reversibly - and be re-shaped - when it is warmed, with no muscle or valve doing the switching.

Mechanism. Stiffness is set by whether the amorphous phase is below or above its glass transition, measured at about 35 C in this material: crossing it drops the modulus from the GPa range to the MPa range, and even small excursions above habitat temperature cost up to 40 percent of the modulus. The transition is reversible on cooling because the load-bearing network is held by physical bonds that re-form. The same physical bonding makes the material thermoplastic - it can be melted and re-shaped repeatedly, and reconstituted below 100 C in water, with little loss of mechanical performance afterwards.

Scale: organism 1 to 30 mm; proposed brick 30 to 90 mm.

References:
- Thermomechanical and Morphological Properties of Loligo vulgaris Squid Sucker Ring Teeth (2024), doi:10.1093/icb/icae005
- The role of water on the structure and mechanical properties of a thermoplastic natural block co-polymer from squid sucker ring teeth (2016), doi:10.1088/1748-3190/11/5/055003
- Squid Sucker Ring Teeth: Multiscale Structure-Property Relationships, Sequencing, and Protein Engineering of a Thermoplastic Biopolymer (2016), doi:10.1021/acsbiomaterials.6b00284
- Preparation and characterization of biomimetic materials inspired by jumbo squid sucker ring teeth (2016), doi:10.32657/10356/66023

Notes. Fit for this batch: a stiffness switch with no tendon and no servo - the stimulus is temperature, which suits a wiping/scraping gripper that dips in hot water. Overlaps: blk_joule_heated_pla_stiffness_switching ('Joule-heated PLA stiffness-switching finger') is the same physical principle with an engineering source and no organism, so this card's contribution is the biological grounding plus the wet-heat/reset route and the measured numbers (35 C transition, MPa/GPa state change, up to 40% loss); blk_thermally_re_settable_printed_hook overlaps the 'melt and re-shape repeatedly' side. Do not duplicate the Joule-heated brick's coil design - the difference to test here is switching by warm water/contact heat instead of embedded heater current. CAVEATS: no source printed a FDM version (empty evidence lists); bio_scale_mm is inferred, not source-reported (the thesis full text truncated in the front matter before any dimension); the three-decade modulus swing of the protein is NOT reproducible with PLA/PETG/TPU in a 20-70 C window, so a printed brick gets a partial, gradient switch - that is why confidence is 0.5, not higher. 'other' in actuation means thermal (hot water or Joule heating), 'passive' that the switch needs no dedicated actuator.
