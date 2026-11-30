---
id: blk_otter_plantar_felt_pad_wet_grip
name: Otter plantar felt pad wet grip
organism: Lontra canadensis (North American river otter), hind-paw plantar pads
structure: Each rear paw carries a series of soft, circular, keratinised plantar pads
  with a felt-like fibrous surface, ringed by a textured epidermal layer; the front
  paws are not the subject of the finding.
function: It gives the animal grip on water-flooded, algae-coated river-bed rocks,
  which is the reason the species can navigate the surfaces that defeat smoother pads.
mechanism: The compliant circular pads sink into the substrate and the fibrous pile
  plus the textured surrounding epidermis evacuate the water film from the contact;
  the authors combine filmed otter gait, materials testing and histology of preserved
  paws with numerical modelling of the water evacuation. The comparison drawn in the
  source is the felt pad of a fly-fishing boot, i.e. a non-conforming pile that drains
  underfoot.
bio_scale_mm:
- 20.0
- 70.0
print_scale_mm:
- 25.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad dome diameter
  min: 3
  max: 12
  unit: mm
  note: proposed; the source reports 'a series of soft circular pads' but no dimensions
- name: number of discrete pads per contact patch
  min: 3
  max: 9
  unit: '-'
  note: proposed, read off the description of the pad series
- name: dome height to diameter
  min: 0.15
  max: 0.5
  unit: ratio
  note: proposed so a dome conforms without the face bottoming out on the backing
- name: margin texture feature size
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed for the textured epidermal ring, at the FDM resolution floor
- name: normal force
  min: 2
  max: 30
  unit: N
  note: proposed; nothing in the source is force-controlled at gripper scale
- name: surface filament or pile density
  min: 20
  max: 100
  unit: features per cm2
  note: proposed to emulate the felt-like keratinised surface
references:
- doi: 10.1111/nyas.15263
  arxiv: null
  title: Enhanced wet grip with North American river otter paws
  year: 2024
  resolved: true
tags:
- adhere
- grasp
- conform
- wipe
- clean
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: as a mammalian pad it sits with blk_bear_paw_pad_friction_papillae,
  blk_mammalian_plantar_pad_cushion, blk_paw_pad_trilayer_hydrostatic_cushion, blk_cat_paw_pad_two_layer_lattice_cushion,
  blk_squirrel_paw_pad_conforming_array and blk_body_mass_scaled_plantar_pad_depth,
  all of which are dry-contact cushions; this is the only hit in the seed with a wet,
  algae-coated, water-evacuating pad, so it adds a species and a wet-grip reference.
  Its real FDM route is the pad_bristle family rather than pad_plain: a felt-like
  keratinised pile is closest to a printed TPU fuzz or an unsupported printed lattice
  (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft), which
  is why confidence is 0.5 - reproducing a compliant circular pad ringed by micro-textured
  epidermis in one TPU print is not demonstrated anywhere in this seed. No print evidence
  at all: the study films a live animal and tests preserved tissue, and the fly-fishing
  felt it invokes is a commercial product, not a print. Scale caveat: the animal works
  at body-mass contact pressures, so the printed dome array must be re-tuned for a
  cobot jaw rather than scaled directly. bio_scale_mm is an estimate from the size
  of an otter hind paw; the source reports no pad dimensions.'
provenance:
  query: fingerprint ridges friction wet grip
  seed: g023
  source: openalex
  worker: g023
  batch: 3
---

# Otter plantar felt pad wet grip

Organism: Lontra canadensis (North American river otter), hind-paw plantar pads.

Structure. Each rear paw carries a series of soft, circular, keratinised plantar pads with a felt-like fibrous surface, ringed by a textured epidermal layer; the front paws are not the subject of the finding.

Function. It gives the animal grip on water-flooded, algae-coated river-bed rocks, which is the reason the species can navigate the surfaces that defeat smoother pads.

Mechanism. The compliant circular pads sink into the substrate and the fibrous pile plus the textured surrounding epidermis evacuate the water film from the contact; the authors combine filmed otter gait, materials testing and histology of preserved paws with numerical modelling of the water evacuation. The comparison drawn in the source is the felt pad of a fly-fishing boot, i.e. a non-conforming pile that drains underfoot.

Scale: organism 20 to 70 mm; proposed brick 25 to 50 mm.

References:
- Enhanced wet grip with North American river otter paws (2024), doi:10.1111/nyas.15263

Notes. OVERLAP: as a mammalian pad it sits with blk_bear_paw_pad_friction_papillae, blk_mammalian_plantar_pad_cushion, blk_paw_pad_trilayer_hydrostatic_cushion, blk_cat_paw_pad_two_layer_lattice_cushion, blk_squirrel_paw_pad_conforming_array and blk_body_mass_scaled_plantar_pad_depth, all of which are dry-contact cushions; this is the only hit in the seed with a wet, algae-coated, water-evacuating pad, so it adds a species and a wet-grip reference. Its real FDM route is the pad_bristle family rather than pad_plain: a felt-like keratinised pile is closest to a printed TPU fuzz or an unsupported printed lattice (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft), which is why confidence is 0.5 - reproducing a compliant circular pad ringed by micro-textured epidermis in one TPU print is not demonstrated anywhere in this seed. No print evidence at all: the study films a live animal and tests preserved tissue, and the fly-fishing felt it invokes is a commercial product, not a print. Scale caveat: the animal works at body-mass contact pressures, so the printed dome array must be re-tuned for a cobot jaw rather than scaled directly. bio_scale_mm is an estimate from the size of an otter hind paw; the source reports no pad dimensions.
