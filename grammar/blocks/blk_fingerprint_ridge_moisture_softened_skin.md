---
id: blk_fingerprint_ridge_moisture_softened_skin
name: Fingerprint ridge moisture-softened skin
organism: Homo sapiens (human finger-pad friction-ridge skin)
structure: 'The bearing face of the pad is a field of raised epidermal ridges: about
  0.4 mm of stratum corneum over a 0.1 mm epidermis and a 1.5 mm dermis, on a pad
  whose centre is ground into a flat patch rather than a spherical crown. That flat
  patch is the part that meets the object in most tip-to-tip precision grips.'
function: The ridges make the pad grip like an ordinary rough solid, with friction
  that hardly changes with load, until sweat is trapped against a smooth surface and
  the softened ridges flatten into near-total contact. The flattened state is the
  one that gives a very grippy pad at a light normal force.
mechanism: Against smooth impermeable glass, once the contact lasts beyond about 10
  s, occluded sweat plasticises the ridge tops, their compliance rises and they flatten,
  so the interface stops behaving as a rough one and starts behaving like a smooth
  curved elastic body. Its real contact area then grows faster than the applied load,
  and the friction coefficient rises by roughly a factor of five as the normal force
  falls across the load range tested. Dzidek et al. also point out that with the commonly
  reported stratum-corneum modulus the ridges should barely flatten at all, so the
  effect probably rests on gross pad deformation as much as on ridge-scale squashing.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 20.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: patch_length_mm
  min: 20.0
  max: 35.0
  unit: mm
  note: proposed brick size; the sources do not measure the human bearing patch
- name: flat_patch_fraction
  min: 0.4
  max: 0.8
  unit: fraction of patch length
  note: the pad centre is a flat zone, not a spherical cap; fraction is my estimate
    from the described geometry
- name: ridge_pitch_mm
  min: 1.2
  max: 3.0
  unit: mm
  note: human ridge spacing is not given by these sources; kept at three nozzle diameters
    or more so FDM ridges survive
- name: ridge_height_mm
  min: 0.3
  max: 1.0
  unit: mm
  note: proposal, same reason; must stay below the printable skin thickness
- name: skin_thickness_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: bio stratum corneum 0.4 mm to dermis 1.5 mm
- name: dwell_time_s
  min: 10.0
  max: 60.0
  unit: s
  note: the load-dependent friction appears only beyond ~10 s of contact
- name: normal_force_n
  min: 0.5
  max: 5.0
  unit: N
  note: 0.2 N background contact up to 4-5 N plateaus across these sources
- name: skin_to_core_modulus_ratio
  min: 10.0
  max: 30.0
  unit: ratio
  note: 1.0 MPa skin over 0.034 MPa pulp in the layered fingertip model
references:
- doi: 10.1098/rsif.2016.0935
  arxiv: null
  title: Contact mechanics of the human finger pad under compressive loads
  year: 2017
  resolved: true
- doi: 10.1523/jneurosci.21-20-08222.2001
  arxiv: null
  title: Encoding of Direction of Fingertip Forces by Human Tactile Afferents
  year: 2001
  resolved: true
- doi: 10.3390/app11125709
  arxiv: null
  title: Free and Forced Vibration Modes of the Human Fingertip
  year: 2021
  resolved: true
tags:
- conform
- grasp
- wipe
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Overlap: `pad_scales` is directional friction from sawtooth geometry, this
  is load-dependent friction from a soft skin, so a sibling rather than a duplicate;
  expect genuine duplicates from seed s050 (fingerprint ridges friction grip) and
  s057 (primate palm ridged skin) and merge there. Nothing printed in these sources,
  so both evidence lists are empty. Ridge pitch and height are proposals because no
  source measured them; the one real surface scale is the 50-100 um abrasive grain
  of the afferent stimulator, which is far below FDM resolution. Honest weakness:
  the biological half is sweat softening of keratin and a robot pad has no sweat supply,
  so the printable analogue is only a deliberately thin soft skin that flattens at
  light load, optionally wetted by the cleaning medium. Relevant to targets S1 and
  S2 (flat tile, concave bowl), which are glazed and impermeable, the exact surface
  class the effect needs; needs a friction coupon on glass at 0.5-2 N with a 10 s
  dwell.'
provenance:
  query: human fingertip pulp mechanics contact
  seed: s049
  source: openalex
  worker: s049
  batch: 1
---

# Fingerprint ridge moisture-softened skin

Organism: Homo sapiens (human finger-pad friction-ridge skin).

Structure. The bearing face of the pad is a field of raised epidermal ridges: about 0.4 mm of stratum corneum over a 0.1 mm epidermis and a 1.5 mm dermis, on a pad whose centre is ground into a flat patch rather than a spherical crown. That flat patch is the part that meets the object in most tip-to-tip precision grips.

Function. The ridges make the pad grip like an ordinary rough solid, with friction that hardly changes with load, until sweat is trapped against a smooth surface and the softened ridges flatten into near-total contact. The flattened state is the one that gives a very grippy pad at a light normal force.

Mechanism. Against smooth impermeable glass, once the contact lasts beyond about 10 s, occluded sweat plasticises the ridge tops, their compliance rises and they flatten, so the interface stops behaving as a rough one and starts behaving like a smooth curved elastic body. Its real contact area then grows faster than the applied load, and the friction coefficient rises by roughly a factor of five as the normal force falls across the load range tested. Dzidek et al. also point out that with the commonly reported stratum-corneum modulus the ridges should barely flatten at all, so the effect probably rests on gross pad deformation as much as on ridge-scale squashing.

Scale: organism 10 to 20 mm; proposed brick 20 to 35 mm.

References:
- Contact mechanics of the human finger pad under compressive loads (2017), doi:10.1098/rsif.2016.0935
- Encoding of Direction of Fingertip Forces by Human Tactile Afferents (2001), doi:10.1523/jneurosci.21-20-08222.2001
- Free and Forced Vibration Modes of the Human Fingertip (2021), doi:10.3390/app11125709

Notes. Overlap: `pad_scales` is directional friction from sawtooth geometry, this is load-dependent friction from a soft skin, so a sibling rather than a duplicate; expect genuine duplicates from seed s050 (fingerprint ridges friction grip) and s057 (primate palm ridged skin) and merge there. Nothing printed in these sources, so both evidence lists are empty. Ridge pitch and height are proposals because no source measured them; the one real surface scale is the 50-100 um abrasive grain of the afferent stimulator, which is far below FDM resolution. Honest weakness: the biological half is sweat softening of keratin and a robot pad has no sweat supply, so the printable analogue is only a deliberately thin soft skin that flattens at light load, optionally wetted by the cleaning medium. Relevant to targets S1 and S2 (flat tile, concave bowl), which are glazed and impermeable, the exact surface class the effect needs; needs a friction coupon on glass at 0.5-2 N with a 10 s dwell.
