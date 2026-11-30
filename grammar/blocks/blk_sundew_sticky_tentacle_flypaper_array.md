---
id: blk_sundew_sticky_tentacle_flypaper_array
name: Sundew sticky tentacle flypaper array
organism: Drosera capensis, D. rotundifolia, D. binata, D. peltata (Droseraceae) —
  stalked glandular tentacles over the trap leaf
structure: 'A dense field of emergent stalked glands covering a metamorphosed leaf:
  each tentacle is a compliant multicellular stalk swelling into a glandular head
  that carries a droplet of sticky mucilage, with up to three anatomically different
  sizes on one leaf (short lamina tentacles, longer peripheral tentacles, snap-tentacles).'
function: 'It is an active flypaper: the droplets pin a small invertebrate on contact
  and eventually seal its spiracles, and the stalks then bend so that more glands
  press onto and engulf the prey while digestive enzymes are released only once the
  plant has confirmed it is nitrogenous food.'
mechanism: Adhesion comes from a viscoelastic fluid bridge rather than from close-packed
  dry fibrils or a sealed vacuum chamber, so the wet contact area — and with it the
  pull-off force — grows as the surrounding tentacles bend inward and load the prey
  down onto the blade. The soft stalks let the array conform locally to a curved,
  hairy or rough body while the fluid dissipates energy on pull, which is why the
  same leaf holds struggling prey.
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
- name: tentacle_height_mm
  min: 3
  max: 12
  unit: mm
  note: printed stalk height; biological stalks are sub-mm to a few mm (0.5 mm figure
    scale bar)
- name: stalk_diameter_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: compliant stalk, set by minimum printable wall
- name: head_droplet_diameter_mm
  min: 1.5
  max: 6
  unit: mm
  note: printed stand-in for the mucilage droplet; the biological gland head is about
    150 um and is not printable in FDM
- name: array_pitch_mm
  min: 2
  max: 6
  unit: mm
  note: must be several times the nozzle to keep the stalks standing
- name: array_density_per_cm2
  min: 3
  max: 25
  unit: 1/cm2
  note: 'first-order lever: tentacle number per leaf predicts capture better than
    plant height'
- name: stalk_taper_ratio
  min: 2
  max: 6
  unit: '-'
  note: swelling into the head; gives the soft-stiff column that bends rather than
    buckles
- name: backing_thickness_mm
  min: 1
  max: 4
  unit: mm
  note: the lamina the array is printed on
- name: shear_to_normal_capture_ratio
  min: null
  max: null
  unit: '-'
  note: not reported in these sources; needs its own measurement before a template
    fixes it
references:
- doi: 10.1111/aec.70187
  arxiv: null
  title: Phenology of Kleptobiotic Sundew Bugs Tracks Peak Stickiness of Their Carnivorous
    Host Plants
  year: 2026
  resolved: true
- doi: 10.54207/bsmps1000-2025-ha6cut
  arxiv: null
  title: Insect predation and its ecological impact on the growth of Drosera peltata
    in the Nilgiris, Western Ghats, India
  year: 2025
  resolved: true
- doi: 10.3390/plants11233212
  arxiv: null
  title: Snatching Sundews—Analysis of Tentacle Movement in Two Species of Drosera
    in Terms of Response Rate, Response Time, and Speed of Movement
  year: 2022
  resolved: true
- doi: 10.3390/plants12091820
  arxiv: null
  title: 'Water Cannot Activate Traps of the Carnivorous Sundew Plant Drosera capensis:
    On the Trail of Darwin’s 150-Years-Old Mystery'
  year: 2023
  resolved: true
- doi: 10.1111/nph.14352
  arxiv: null
  title: The role of electrical and jasmonate signalling in the recognition of captured
    prey in the carnivorous sundew plant Drosera capensis.
  year: 2017
  resolved: true
tags:
- adhere
- capture
- conform
- clean
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps blk_mucilage_wet_tack_on_fur (wet tack of a mucilage), blk_oil_retaining_mushroom_microstructure_adhesion,
  blk_beetle_hairy_tarsal_adhesive_pad and the pad_bristle family, and adds the sundew
  as a second wet-tack reference. Its new parameter is temporal: retention rises as
  the array bends the glue onto the target, so an actuated bristle pad can beat a
  passive tacky pad on a curved surface. Empty evidence lists are honest — none of
  these sources printed anything, and confidence is capped because the functional
  element is a secreted fluid: an FDM TPU/PETG bristle field is trivial, but the tacky
  head must be added as a moulded silicone or pressure-sensitive tip, so this card
  cannot serve the FDM-evidence class by itself. Field stickiness peaks seasonally,
  so the mechanism is humidity-gated. Sizes are figure-scale-bar derived, not stated
  lengths.'
provenance:
  query: sundew tentacle prey capture bending
  seed: b020
  source: s2
  worker: b020
  batch: 3
---

# Sundew sticky tentacle flypaper array

Organism: Drosera capensis, D. rotundifolia, D. binata, D. peltata (Droseraceae) — stalked glandular tentacles over the trap leaf.

Structure. A dense field of emergent stalked glands covering a metamorphosed leaf: each tentacle is a compliant multicellular stalk swelling into a glandular head that carries a droplet of sticky mucilage, with up to three anatomically different sizes on one leaf (short lamina tentacles, longer peripheral tentacles, snap-tentacles).

Function. It is an active flypaper: the droplets pin a small invertebrate on contact and eventually seal its spiracles, and the stalks then bend so that more glands press onto and engulf the prey while digestive enzymes are released only once the plant has confirmed it is nitrogenous food.

Mechanism. Adhesion comes from a viscoelastic fluid bridge rather than from close-packed dry fibrils or a sealed vacuum chamber, so the wet contact area — and with it the pull-off force — grows as the surrounding tentacles bend inward and load the prey down onto the blade. The soft stalks let the array conform locally to a curved, hairy or rough body while the fluid dissipates energy on pull, which is why the same leaf holds struggling prey.

Scale: organism 0.5 to 3 mm; proposed brick 20 to 45 mm.

References:
- Phenology of Kleptobiotic Sundew Bugs Tracks Peak Stickiness of Their Carnivorous Host Plants (2026), doi:10.1111/aec.70187
- Insect predation and its ecological impact on the growth of Drosera peltata in the Nilgiris, Western Ghats, India (2025), doi:10.54207/bsmps1000-2025-ha6cut
- Snatching Sundews—Analysis of Tentacle Movement in Two Species of Drosera in Terms of Response Rate, Response Time, and Speed of Movement (2022), doi:10.3390/plants11233212
- Water Cannot Activate Traps of the Carnivorous Sundew Plant Drosera capensis: On the Trail of Darwin’s 150-Years-Old Mystery (2023), doi:10.3390/plants12091820
- The role of electrical and jasmonate signalling in the recognition of captured prey in the carnivorous sundew plant Drosera capensis. (2017), doi:10.1111/nph.14352

Notes. Overlaps blk_mucilage_wet_tack_on_fur (wet tack of a mucilage), blk_oil_retaining_mushroom_microstructure_adhesion, blk_beetle_hairy_tarsal_adhesive_pad and the pad_bristle family, and adds the sundew as a second wet-tack reference. Its new parameter is temporal: retention rises as the array bends the glue onto the target, so an actuated bristle pad can beat a passive tacky pad on a curved surface. Empty evidence lists are honest — none of these sources printed anything, and confidence is capped because the functional element is a secreted fluid: an FDM TPU/PETG bristle field is trivial, but the tacky head must be added as a moulded silicone or pressure-sensitive tip, so this card cannot serve the FDM-evidence class by itself. Field stickiness peaks seasonally, so the mechanism is humidity-gated. Sizes are figure-scale-bar derived, not stated lengths.
