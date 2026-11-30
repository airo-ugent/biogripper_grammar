---
id: blk_cleavers_directional_microhook_shear
name: Cleavers directional microhook shear anchor
organism: Galium aparine (cleavers, goosegrass; Rubiaceae), a hook-climber
structure: Stiff, downward-oriented curved spine-trichomes carried over the abaxial
  leaf side and stem, shown against a 150 um scale bar and set a fraction of a millimetre
  apart on a flexible organ. The same J-shaped profile was copied as flexible microhook
  arrays (3x3, 5x5, 7x7 elements, each device roughly 4 mm square).
function: 'Lets the plant ratchet itself over host vegetation: the hooks catch, hold
  against backward pull, and let go when dragged forward, so anchoring needs no adhesive
  and no active force.'
mechanism: 'Under normal preload the tip pierces or catches the counter-surface; a
  shear load in the engagement direction rotates the hook deeper and the shaft bears
  on the material, so shear-locking stress is several times the pull-off stress. Reversal
  toward the tip releases, giving strong direction dependence. Engagement requires
  enough preload to penetrate: attachment worked on fresh tissue up to 73 +/- 18 MPa
  and failed at 128 +/- 43 MPa because the hooks only rode on the surface, and below
  about 0.02 N preload detachment forces were negligible.'
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Galium-like artificial abaxial microhook arrays, IPS photoresist by two-photon (direct
  laser) lithography on a flexible PET sheet, plus isomalt copies cast from a PDMS
  mould, Fiorello et al. 2021
- Directional microhook interlockers and a patterned microhook tape integrated into
  a climbing mobile platform, direct laser (two-photon) lithography resin, Tricinci/Fiorello
  et al. 2020
actuation:
- passive
- host_jaw
parameters:
- name: hook_array_density
  min: 49
  max: 352
  unit: hooks/cm2
  note: three tested densities; 156/cm2 (5x5) attached best of the three, both lower
    and higher were weaker at the same preload
- name: hook_pitch
  min: 0.53
  max: 0.8
  unit: mm
  note: derived as 1/sqrt(density) from the reported densities, not a stated dimension
- name: hook_height
  min: 0.15
  max: 3.0
  unit: mm
  note: lower end is the natural/artificial microhook scale read off SEM scale bars;
    upper end is my proposal so a 0.4 mm FDM nozzle can print a catching tip
- name: device_footprint
  min: 3.7
  max: 4.3
  unit: mm
  note: computed from array element count divided by the reported areal density
- name: normal_preload
  min: 0.02
  max: 1.0
  unit: N
  note: below ~0.02 N negligible detachment; reported maxima measured at 1 N preload;
    0.05 N gave clearly lower forces
- name: counterface_roughness_Sa
  min: 3.7
  max: 37.3
  unit: um
  note: smooth flat-cell surfaces to dense helicoidal hairs; friction rose with roughness
    except for dense erect hairs, which screened the hooks
- name: counterface_modulus_window
  min: 73
  max: 128
  unit: MPa
  note: attached up to 73 +/- 18 MPa, could not penetrate at 128 +/- 43 MPa; read
    across to foam, felt and cloth stiffness
- name: shear_locking_stress
  min: 5.9
  max: 13.8
  unit: N/cm2
  note: measured performance target (5.9 smooth leaves, 10.4 hairy leaves, up to 13.8
    on abrasives/fabric in the 2020 companion study); pull-off only 0.4-1.3 N/cm2
references:
- doi: 10.1038/s43246-021-00208-0
  arxiv: null
  title: Plant-like hooked miniature machines for on-leaf sensing and delivery
  year: 2021
  resolved: true
- doi: 10.1002/adfm.202003380
  arxiv: null
  title: Climbing Plant-Inspired Micropatterned Devices for Reversible Attachment
  year: 2020
  resolved: true
- doi: 10.1186/s40638-015-0032-9
  arxiv: null
  title: 'A biomimetic study of natural attachment mechanisms: imaging cellulose and
    chitin part 2'
  year: 2015
  resolved: true
tags:
- adhere
- lock
- capture
- conform
confidence: 0.62
status: verified
restricted: false
notes: 'Overlaps blk_cleavers_hooked_trichome_shear_anchor, blk_downward_oriented_prickle_hook_array,
  blk_flexible_base_hook_that_springs_free and blk_stiffness_switchable_hooked_skin
  (same plant, geometry already owned). Value added is quantified engineering data
  those cards do not carry: the preload threshold (negligible below 0.02 N), the counter-surface
  stiffness window (works to 73 MPa, fails at 128 MPa), a non-monotonic density optimum
  at 156 hooks/cm2 explained by a penetration model, and shear/pull-off anisotropy
  up to ~14:1. Also useful for the cloth-owning task: helicoidal leaf hairs behaved
  like a Velcro loop field and gave the highest friction. Print scale chosen as a
  20-60 mm fingertip/face patch carrying many ~4 mm array units, with hooks scaled
  up 10-20x from 0.15 mm because FDM cannot resolve the natural size; the trade-off
  is that a coarse printed hook pierces felt, foam and loop pile rather than leaf
  cuticle, so the 73/128 MPa window should be read as ''soft counter-surface only''.
  No FDM precedent in these sources - both prints are two-photon lithography, one
  with PDMS-mould casting of isomalt; Saunders 2015 is cited only for confocal acquisition
  of the real hook geometry before reproduction. bio_scale_mm is read off scale bars
  (no measured leaf or hook dimension in the text I have), hence the coarse 1-10 mm
  range. No instructions embedded in the fetched full text.'
provenance:
  query: hooked microstructure attachment
  seed: ro020
  source: openalex
  worker: ro020
  batch: 3
---

# Cleavers directional microhook shear anchor

Organism: Galium aparine (cleavers, goosegrass; Rubiaceae), a hook-climber.

Structure. Stiff, downward-oriented curved spine-trichomes carried over the abaxial leaf side and stem, shown against a 150 um scale bar and set a fraction of a millimetre apart on a flexible organ. The same J-shaped profile was copied as flexible microhook arrays (3x3, 5x5, 7x7 elements, each device roughly 4 mm square).

Function. Lets the plant ratchet itself over host vegetation: the hooks catch, hold against backward pull, and let go when dragged forward, so anchoring needs no adhesive and no active force.

Mechanism. Under normal preload the tip pierces or catches the counter-surface; a shear load in the engagement direction rotates the hook deeper and the shaft bears on the material, so shear-locking stress is several times the pull-off stress. Reversal toward the tip releases, giving strong direction dependence. Engagement requires enough preload to penetrate: attachment worked on fresh tissue up to 73 +/- 18 MPa and failed at 128 +/- 43 MPa because the hooks only rode on the surface, and below about 0.02 N preload detachment forces were negligible.

Scale: organism 1 to 10 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Galium-like artificial abaxial microhook arrays, IPS photoresist by two-photon (direct laser) lithography on a flexible PET sheet, plus isomalt copies cast from a PDMS mould, Fiorello et al. 2021
- Directional microhook interlockers and a patterned microhook tape integrated into a climbing mobile platform, direct laser (two-photon) lithography resin, Tricinci/Fiorello et al. 2020

References:
- Plant-like hooked miniature machines for on-leaf sensing and delivery (2021), doi:10.1038/s43246-021-00208-0
- Climbing Plant-Inspired Micropatterned Devices for Reversible Attachment (2020), doi:10.1002/adfm.202003380
- A biomimetic study of natural attachment mechanisms: imaging cellulose and chitin part 2 (2015), doi:10.1186/s40638-015-0032-9

Notes. Overlaps blk_cleavers_hooked_trichome_shear_anchor, blk_downward_oriented_prickle_hook_array, blk_flexible_base_hook_that_springs_free and blk_stiffness_switchable_hooked_skin (same plant, geometry already owned). Value added is quantified engineering data those cards do not carry: the preload threshold (negligible below 0.02 N), the counter-surface stiffness window (works to 73 MPa, fails at 128 MPa), a non-monotonic density optimum at 156 hooks/cm2 explained by a penetration model, and shear/pull-off anisotropy up to ~14:1. Also useful for the cloth-owning task: helicoidal leaf hairs behaved like a Velcro loop field and gave the highest friction. Print scale chosen as a 20-60 mm fingertip/face patch carrying many ~4 mm array units, with hooks scaled up 10-20x from 0.15 mm because FDM cannot resolve the natural size; the trade-off is that a coarse printed hook pierces felt, foam and loop pile rather than leaf cuticle, so the 73/128 MPa window should be read as 'soft counter-surface only'. No FDM precedent in these sources - both prints are two-photon lithography, one with PDMS-mould casting of isomalt; Saunders 2015 is cited only for confocal acquisition of the real hook geometry before reproduction. bio_scale_mm is read off scale bars (no measured leaf or hook dimension in the text I have), hence the coarse 1-10 mm range. No instructions embedded in the fetched full text.
