---
id: blk_lobster_crusher_chela_tooth_face_clamp
name: Lobster crusher chela tooth-face clamp
organism: 'Homarus americanus (American lobster), cheliped chela: opposed tooth faces
  of the dactyl and propodus'
structure: The two chelipeds are asymmetric, one a crusher and one a cutter, and the
  regenerated-claw study identifies general form, size, proportions and the shape
  and arrangement of the teeth as what separates the two types. In the crusher the
  dactyl and propodus bring their tooth rows together over a broad opposed face instead
  of along a narrow shearing edge.
function: The crusher takes hard-shelled food and holds it captive between the two
  toothed faces while its closer builds force, whereas the cutter's slender teeth
  shear. The crushing face therefore has to stop a smooth, hard object from being
  pulled out sideways under a large tangential load.
mechanism: 'Closing presses the two toothed faces over a broad area, so pinch load
  spreads across many crowns while each crown still sinks locally into the surface.
  The rows run across the closing direction, so withdrawing the held object tangentially
  means deflecting the crowns or riding them over the mating row rather than sliding
  off a smooth face: friction grip at low pull, geometric interlock once the crowns
  seat. Blunt crowns rather than sharp cusps are what lets the same face hold a woven
  or folded cloth without cutting a thread.'
bio_scale_mm:
- 11.0
- 92.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- tendon
- passive
parameters:
- name: crushing face length
  min: 25
  max: 60
  unit: mm
  note: proposal sized to the folded 20 x 20 cm microfibre patch (about 50 x 50 mm
    folded in eight per brief-03); no morphometry in the retrieved abstracts
- name: crushing face width
  min: 15
  max: 40
  unit: mm
  note: proposal; broad face is what distributes the pinch
- name: tooth row count across the face
  min: 3
  max: 8
  unit: rows
  note: proposal; sources say only that tooth shape and arrangement distinguish the
    crusher
- name: row pitch
  min: 2
  max: 6
  unit: mm
  note: proposal; matched to the ply spacing of the folded cloth so ribs bite between
    plies
- name: crown apex flat width
  min: 0.8
  max: 2.5
  unit: mm
  note: proposal; blunt enough not to pierce microfibre, printable on a 0.4 mm nozzle
- name: crown height above face
  min: 1
  max: 4
  unit: mm
  note: proposal
- name: rest gap between dactyl and propodus faces
  min: 0
  max: 8
  unit: mm
  note: proposal; sets how much cloth thickness the closed chela can take
references:
- doi: 10.1007/bf02161860
  arxiv: null
  title: The regeneration of two »crusher-claws« following the amputation of the normal
    asymmetrical chelæ of the lobster (homarus americanus)
  year: 1906
  resolved: true
- doi: 10.2307/1540774
  arxiv: null
  title: DEVELOPMENT OF THE DIMORPHIC CLAW CLOSER MUSCLES OF THE LOBSTER HOMARUS AMERICANUS.
    III. TRANSFORMATION TO DIMORPHIC MUSCLES IN JUVENILES.
  year: 1978
  resolved: true
- doi: 10.1002/neu.480231006
  arxiv: null
  title: 'Claw asymmetry in lobsters: case study in developmental neuroethology.'
  year: 1992
  resolved: true
tags:
- grasp
- wipe
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: closest to blk_sawtooth_tip_and_clasping_notch and blk_dentate_claw_slot_for_soft_fibres
  (both saw-tooth engagement of compliant material) and to blk_crab_cheliped_single_finger_grasp
  for the chela framing; adds the opposed broad crushing face as the cloth-holding
  geometry rather than a single-finger or notch grip, so a merge with the sawtooth
  brick is as likely as a new brick. bio_scale_mm is carapace length as reported (11
  to 13 mm three-month juveniles up to 92 mm, Wickins 1986); no chela or tooth dimension
  is given in the retrieved abstracts, so all parameter values are proposals, not
  source values. The blunt-crown tooth detail is standard carcinology inferred from
  the crusher/cutter dichotomy the sources name; the abstracts state only that tooth
  shape and arrangement differ. No FDM or any other print evidence in this seed, so
  this card will not satisfy the class (b)/(d) evidence rule and only weakly the class
  (e) built-gripper target. print_scale_mm chosen as a fingertip clamp face that grips
  the protocol''s eight-folded cloth patch, inside the 5 to 150 mm FDM envelope.'
provenance:
  query: lobster crusher pincer claw morphology
  seed: m024
  source: s2
  worker: m024
  batch: 3
---

# Lobster crusher chela tooth-face clamp

Organism: Homarus americanus (American lobster), cheliped chela: opposed tooth faces of the dactyl and propodus.

Structure. The two chelipeds are asymmetric, one a crusher and one a cutter, and the regenerated-claw study identifies general form, size, proportions and the shape and arrangement of the teeth as what separates the two types. In the crusher the dactyl and propodus bring their tooth rows together over a broad opposed face instead of along a narrow shearing edge.

Function. The crusher takes hard-shelled food and holds it captive between the two toothed faces while its closer builds force, whereas the cutter's slender teeth shear. The crushing face therefore has to stop a smooth, hard object from being pulled out sideways under a large tangential load.

Mechanism. Closing presses the two toothed faces over a broad area, so pinch load spreads across many crowns while each crown still sinks locally into the surface. The rows run across the closing direction, so withdrawing the held object tangentially means deflecting the crowns or riding them over the mating row rather than sliding off a smooth face: friction grip at low pull, geometric interlock once the crowns seat. Blunt crowns rather than sharp cusps are what lets the same face hold a woven or folded cloth without cutting a thread.

Scale: organism 11 to 92 mm; proposed brick 40 to 80 mm.

References:
- The regeneration of two »crusher-claws« following the amputation of the normal asymmetrical chelæ of the lobster (homarus americanus) (1906), doi:10.1007/bf02161860
- DEVELOPMENT OF THE DIMORPHIC CLAW CLOSER MUSCLES OF THE LOBSTER HOMARUS AMERICANUS. III. TRANSFORMATION TO DIMORPHIC MUSCLES IN JUVENILES. (1978), doi:10.2307/1540774
- Claw asymmetry in lobsters: case study in developmental neuroethology. (1992), doi:10.1002/neu.480231006

Notes. Overlap: closest to blk_sawtooth_tip_and_clasping_notch and blk_dentate_claw_slot_for_soft_fibres (both saw-tooth engagement of compliant material) and to blk_crab_cheliped_single_finger_grasp for the chela framing; adds the opposed broad crushing face as the cloth-holding geometry rather than a single-finger or notch grip, so a merge with the sawtooth brick is as likely as a new brick. bio_scale_mm is carapace length as reported (11 to 13 mm three-month juveniles up to 92 mm, Wickins 1986); no chela or tooth dimension is given in the retrieved abstracts, so all parameter values are proposals, not source values. The blunt-crown tooth detail is standard carcinology inferred from the crusher/cutter dichotomy the sources name; the abstracts state only that tooth shape and arrangement differ. No FDM or any other print evidence in this seed, so this card will not satisfy the class (b)/(d) evidence rule and only weakly the class (e) built-gripper target. print_scale_mm chosen as a fingertip clamp face that grips the protocol's eight-folded cloth patch, inside the 5 to 150 mm FDM envelope.
