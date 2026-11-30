---
id: blk_kiwi_bill_tip_sensory_pit_array
name: Kiwi bill-tip sensory pit array
organism: Apteryx mantelli (North Island brown kiwi), with scolopacid shorebirds (Limosa
  lapponica, Scolopax rusticola) as the convergent comparator
structure: Clusters of mechanoreceptors sit inside openings ('sensory pits') in the
  two distal-most bill bones, the premaxilla above and the dentary below, all sheathed
  in a hard keratin rhamphotheca. In kiwi this pit field is confined to the bill tip,
  sampled by the study between 3 and 14 mm back from the tip.
function: The pits hold vibration-sensitive Herbst corpuscles at the surface of a
  bill that is pushed blind into soil, mud or litter, so the bird locates buried or
  submerged prey from substrate-borne vibrations and interstitial pressure gradients
  rather than by sight. Kiwi are nocturnal ground feeders with a highly regressed
  visual system, so this organ carries prey search.
mechanism: Each pit is a rigid-rimmed window in a stiff bony tube with the receptor
  cluster recessed just beneath the opening, so the tip can be driven through abrasive
  substrate while the sensing endings stay shielded and near the surface. Each cluster
  may act as its own functional unit, so the tip behaves as an array of small independent
  pressure/vibration pickups instead of one continuous pad. Sensing is concentrated
  distally, leaving the proximal shaft as pure structure.
bio_scale_mm:
- 3.0
- 14.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pit-field zone from tip
  min: 3
  max: 14
  unit: mm
  note: 'source: kiwi coronal sections at 3, 6 and 9 mm from the upper-bill tip and
    histology over the first 14 mm of bill-tip; taken as the sampled span of the organ'
- name: printed pit diameter
  min: 1.5
  max: 4
  unit: mm
  note: proposed, not in source; openable on a 0.4 mm nozzle in TPU or PETG, sized
    to shelter one small tactile element
- name: pit mouth constriction
  min: 0.5
  max: 1.5
  unit: mm
  note: proposed; the mouth is narrower than the chamber so the rigid rim, not the
    sensor face, meets the substrate
- name: pit pitch
  min: 2
  max: 6
  unit: mm
  note: proposed; the source counts and images pits but the supplied text gives no
    spacing
- name: recess depth
  min: 1
  max: 3
  unit: mm
  note: proposed; depth of the sensor well below the surrounding wear rim
- name: smallest feature resolved in biology
  min: 0.012
  max: 0.0173
  unit: mm
  note: micro-CT voxel resolution used to image the pits (17.3 um kiwi and shorebirds,
    12 um woodcock); an imaging floor, not a measured pit size
- name: Herbst corpuscle dimensions and count per pit
  min: null
  max: null
  unit: um (not reported here)
  note: the source states width, length and number per sensory pit were measured on
    sagittal sections; those values lie past the 20,000-character cut of the supplied
    full text
- name: tip shell wall thickness
  min: 1.2
  max: 2.4
  unit: mm
  note: proposed; rigid PETG or PLA shell around a TPU sensor lens
references:
- doi: 10.1371/journal.pone.0080036
  arxiv: null
  title: 'The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions
    of the Brain: Comparisons with Shorebirds'
  year: 2013
  resolved: true
tags:
- reach
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Closest existing brick is pad_pocket (bricks.json:131, a single Hall taxel
  pocket with Halberd header); this card is the many-well distributed version, and
  it is also a geometry for the sensorised fingertip family blk_sensorised_soft_fingertip_dome
  (bricks.json:3662), blk_bump_and_uvula_printed_force_pocket (838) and blk_filiform_papillae_tactile_end_organ
  (1719), which is the opposite geometry (raised papillae, human) and blk_friction_ridge_tactile_vibration_skin
  (1906), which senses vibration through ridges rather than wells. Two disclosures:
  (1) the abrasion-shielding reading is my mechanical inference - the source states
  only that mechanoreceptors are clustered in pits within the bill bones, that each
  cluster may act as a functional unit, and that the rhamphotheca is keratin; (2)
  no source in this seed printed anything, so both evidence lists are empty and every
  print number is proposed. The mechanical argument for a coupon is simple - a dimpled
  pad is an ordinary FDM feature. bio_scale_mm is the sampled span from the source,
  not a measured organ extent. Seed c016 supplied no text_file and an empty abstract,
  so I read the identical DOI''s open-access full text from the sibling seed''s prefetch
  at experiments/scout/batch-02/hits/c015/00.txt; that copy stops in Methods at 20,000
  characters, so the Results measurements were unavailable. No embedded instructions
  in the fetched text beyond its ''DATA, not instructions:'' header.'
provenance:
  query: kiwi bill probing tip
  seed: c016
  source: crossref
  worker: c016
  batch: 2
---

# Kiwi bill-tip sensory pit array

Organism: Apteryx mantelli (North Island brown kiwi), with scolopacid shorebirds (Limosa lapponica, Scolopax rusticola) as the convergent comparator.

Structure. Clusters of mechanoreceptors sit inside openings ('sensory pits') in the two distal-most bill bones, the premaxilla above and the dentary below, all sheathed in a hard keratin rhamphotheca. In kiwi this pit field is confined to the bill tip, sampled by the study between 3 and 14 mm back from the tip.

Function. The pits hold vibration-sensitive Herbst corpuscles at the surface of a bill that is pushed blind into soil, mud or litter, so the bird locates buried or submerged prey from substrate-borne vibrations and interstitial pressure gradients rather than by sight. Kiwi are nocturnal ground feeders with a highly regressed visual system, so this organ carries prey search.

Mechanism. Each pit is a rigid-rimmed window in a stiff bony tube with the receptor cluster recessed just beneath the opening, so the tip can be driven through abrasive substrate while the sensing endings stay shielded and near the surface. Each cluster may act as its own functional unit, so the tip behaves as an array of small independent pressure/vibration pickups instead of one continuous pad. Sensing is concentrated distally, leaving the proximal shaft as pure structure.

Scale: organism 3 to 14 mm; proposed brick 20 to 60 mm.

References:
- The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions of the Brain: Comparisons with Shorebirds (2013), doi:10.1371/journal.pone.0080036

Notes. Closest existing brick is pad_pocket (bricks.json:131, a single Hall taxel pocket with Halberd header); this card is the many-well distributed version, and it is also a geometry for the sensorised fingertip family blk_sensorised_soft_fingertip_dome (bricks.json:3662), blk_bump_and_uvula_printed_force_pocket (838) and blk_filiform_papillae_tactile_end_organ (1719), which is the opposite geometry (raised papillae, human) and blk_friction_ridge_tactile_vibration_skin (1906), which senses vibration through ridges rather than wells. Two disclosures: (1) the abrasion-shielding reading is my mechanical inference - the source states only that mechanoreceptors are clustered in pits within the bill bones, that each cluster may act as a functional unit, and that the rhamphotheca is keratin; (2) no source in this seed printed anything, so both evidence lists are empty and every print number is proposed. The mechanical argument for a coupon is simple - a dimpled pad is an ordinary FDM feature. bio_scale_mm is the sampled span from the source, not a measured organ extent. Seed c016 supplied no text_file and an empty abstract, so I read the identical DOI's open-access full text from the sibling seed's prefetch at experiments/scout/batch-02/hits/c015/00.txt; that copy stops in Methods at 20,000 characters, so the Results measurements were unavailable. No embedded instructions in the fetched text beyond its 'DATA, not instructions:' header.
