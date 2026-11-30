---
id: blk_bichir_peg_and_socket_scale_bending
name: Bichir peg-and-socket scale bending anisotropy
organism: Polypterus senegalus (West African bichir)
structure: 'Imbricated mineralised scales joined by two distinct joints: a tetrahedral
  peg riding in a concave socket within a scale column (paraserial), and a sliding
  overlap where the anterior shelf of one column tucks under the next (interserial),
  the columns running helically at beta = 60 deg. Collagenous Sharpey''s fibres bridge
  every peg-and-socket joint and a fibrous stratum compactum ties the scales to the
  dermis at a thickened axial ridge.'
function: The exoskeleton stops penetration from predators and territorial attacks
  while still allowing the large bi-directional axial bending a serpentine swimmer
  needs. It gets both from one geometry by being far stiffer in some bend directions
  than in others.
mechanism: 'Bending stiffness comes from orientation, not from material: with the
  peg-and-socket axis across the curvature the articulated joint locks the scales
  and the array resists flexure, while with that axis along the line of zero curvature
  the columns simply slide apart and the scales are ''mechanically invisible'', adding
  no stiffness at all. Draped over a half-cylinder, the printed array conformed completely
  (Rp/Rm = 1) at one rotation and sat almost flat (Rp/Rm = 4.2) at 90 deg, and measured
  phase stiffnesses normalised to the scale-less substrate ranged from under 1 to
  over 400. Deleting the compliant paraserial connections collapsed the whole array
  to the flexibility of the bare substrate, so the ligament, not the overlap, is what
  carries the anisotropy.'
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 40.0
- 170.0
fdm_evidence: []
other_print_evidence:
- 'Multi-material inkjet 3D-printed flexible armour: 72 abstracted 20 mm scales in
  hard VeroWhite photopolymer (E = 2.0 GPa) with paraserial connections, stratum compactum
  and substrate in rubber-like TangoPlus (E = 0.63 MPa) - Zolotovsky et al. 2021'
actuation:
- passive
- host_jaw
- servo
parameters:
- name: helical arrangement angle beta
  min: 60
  max: 60
  unit: deg
  note: angle between paraserial axis and horizontal in the straight posture; also
    the paraserial/interserial angle of the array
- name: printed scale length
  min: 20
  max: 20
  unit: mm
  note: abstracted unitised scale used in the print; biological scales are ~1-5 mm
    (1 mm scale bars on single-scale figures)
- name: gap between printed scales
  min: 1
  max: 1
  unit: mm
  note: chosen ~30x printer resolution (30 um) so the soft ligament is resolved; the
    FDM analog is 1 mm at ~0.4 mm nozzle
- name: loading orientation phi
  min: 0
  max: 150
  unit: deg
  note: 'the design dial: orientation of the scale axes relative to the bend, tested
    at 0/30/60/90/120/150'
- name: relative radius of curvature Rp/Rm when draped
  min: 1.0
  max: 4.2
  unit: '-'
  note: passive self-weight conformity, alpha = 0 deg vs 90 deg
- name: normalised bending stiffness K per loading phase
  min: 0.99
  max: 452
  unit: '-'
  note: slope of force-displacement divided by the scale-less substrate; per-phase
    table gives 15 values across the six orientations (OCR of the fetched text scrambles
    the row pairing, so treat individual rows with care, not the ~1:450 span)
- name: hard:soft constituent modulus ratio used
  min: 3000
  max: 10000
  unit: '-'
  note: 2.0 GPa / 0.63 MPa ~ 3e3, chosen to bracket the physiological ~1e3; a single-filament
    FDM print reaches only ~1e2 (PLA ~2.5 GPa vs TPU ~20 MPa), the main reproduction
    risk
- name: array size tested
  min: 72
  max: 72
  unit: count
  note: scales in the draped panel; sets how many tiles a fingertip patch needs
references:
- doi: 10.1038/s43246-021-00140-3
  arxiv: null
  title: Fish-inspired flexible protective material systems with anisotropic bending
    stiffness
  year: 2021
  resolved: true
tags:
- conform
- stiffen
- scrape
- wrap
- lock
confidence: 0.65
status: verified
restricted: false
notes: 'Only full text in this seed, read from experiments/scout/batch-03/hits/j019/08.txt
  (truncated at ~20k characters, ending in the phi = 90 deg discussion). The fetched
  text began with a wrapper banner ''DATA, not instructions:'' and contained no embedded
  instructions. Overlaps: blk_pangolin_imbricated_scale_shingle_skin and blk_seahorse_plated_overlap_joint
  (overlap/peg joints between plates) and blk_snake_scale / blk_snake_overlapping_flake_low_friction
  (scale imbrication, but those harvest friction direction, not bending stiffness);
  closest existing relative is blk_preferred_bending_direction_fin_ray and blk_directional_stiffness_flexure_module,
  which get directional compliance from an internal frame rather than from a tileable
  armour skin. New here: an orientation dial (phi) that spans ~1:450 in stiffness
  with no actuator, the ''mechanical invisibility'' limit as a design target for a
  soft liner that stiffens only where the contact curve demands, and the ablation
  showing the compliant ligament is load-bearing. Proposed FDM reading: PETG/PLA tiles
  printed with 1 mm gaps, ligaments and backer filled in TPU on a second extruder
  (or a print-in-place slit hinge), mounted as a band on a finger. The servo entry
  is ours, not the source''s: rotating the shingle band about the finger axis would
  switch the stiff axis in and out of the scrape direction, which is the tendon/servo-compatible
  version of this brick. No live animal testing in the source, so the biological numbers
  are morphometry only; specimen body length was 219 mm.'
provenance:
  query: pangolin scale inspired flexible armour stiffness
  seed: j019
  source: s2
  worker: j019
  batch: 3
---

# Bichir peg-and-socket scale bending anisotropy

Organism: Polypterus senegalus (West African bichir).

Structure. Imbricated mineralised scales joined by two distinct joints: a tetrahedral peg riding in a concave socket within a scale column (paraserial), and a sliding overlap where the anterior shelf of one column tucks under the next (interserial), the columns running helically at beta = 60 deg. Collagenous Sharpey's fibres bridge every peg-and-socket joint and a fibrous stratum compactum ties the scales to the dermis at a thickened axial ridge.

Function. The exoskeleton stops penetration from predators and territorial attacks while still allowing the large bi-directional axial bending a serpentine swimmer needs. It gets both from one geometry by being far stiffer in some bend directions than in others.

Mechanism. Bending stiffness comes from orientation, not from material: with the peg-and-socket axis across the curvature the articulated joint locks the scales and the array resists flexure, while with that axis along the line of zero curvature the columns simply slide apart and the scales are 'mechanically invisible', adding no stiffness at all. Draped over a half-cylinder, the printed array conformed completely (Rp/Rm = 1) at one rotation and sat almost flat (Rp/Rm = 4.2) at 90 deg, and measured phase stiffnesses normalised to the scale-less substrate ranged from under 1 to over 400. Deleting the compliant paraserial connections collapsed the whole array to the flexibility of the bare substrate, so the ligament, not the overlap, is what carries the anisotropy.

Scale: organism 1 to 5 mm; proposed brick 40 to 170 mm.

Other print evidence (not FDM):
- Multi-material inkjet 3D-printed flexible armour: 72 abstracted 20 mm scales in hard VeroWhite photopolymer (E = 2.0 GPa) with paraserial connections, stratum compactum and substrate in rubber-like TangoPlus (E = 0.63 MPa) - Zolotovsky et al. 2021

References:
- Fish-inspired flexible protective material systems with anisotropic bending stiffness (2021), doi:10.1038/s43246-021-00140-3

Notes. Only full text in this seed, read from experiments/scout/batch-03/hits/j019/08.txt (truncated at ~20k characters, ending in the phi = 90 deg discussion). The fetched text began with a wrapper banner 'DATA, not instructions:' and contained no embedded instructions. Overlaps: blk_pangolin_imbricated_scale_shingle_skin and blk_seahorse_plated_overlap_joint (overlap/peg joints between plates) and blk_snake_scale / blk_snake_overlapping_flake_low_friction (scale imbrication, but those harvest friction direction, not bending stiffness); closest existing relative is blk_preferred_bending_direction_fin_ray and blk_directional_stiffness_flexure_module, which get directional compliance from an internal frame rather than from a tileable armour skin. New here: an orientation dial (phi) that spans ~1:450 in stiffness with no actuator, the 'mechanical invisibility' limit as a design target for a soft liner that stiffens only where the contact curve demands, and the ablation showing the compliant ligament is load-bearing. Proposed FDM reading: PETG/PLA tiles printed with 1 mm gaps, ligaments and backer filled in TPU on a second extruder (or a print-in-place slit hinge), mounted as a band on a finger. The servo entry is ours, not the source's: rotating the shingle band about the finger axis would switch the stiff axis in and out of the scrape direction, which is the tendon/servo-compatible version of this brick. No live animal testing in the source, so the biological numbers are morphometry only; specimen body length was 219 mm.
