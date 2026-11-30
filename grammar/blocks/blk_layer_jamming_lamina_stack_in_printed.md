---
id: blk_layer_jamming_lamina_stack_in_printed
name: Layer-jamming lamina stack in printed finger
organism: No organism in source (engineered layer jamming); nearest biological analogue
  is the overlapping osteoderm/laminate armour of Dasypus novemcinctus (nine-banded
  armadillo), already carried as blk_armadillo_osteoderm_layer_jamming
structure: A finger wall made of a stack of thin overlapping laminae laid side by
  side inside a printed sleeve, on the bending face of the finger, so that the sheets
  slide over one another while the finger curls and bind together once they are pressed
  into contact.
function: 'It gives the same finger two very different states: a soft, easily curled
  state for wrapping and conforming, and a stiff state that resists the external load
  of a grasp or a wipe without any fluid being held under pressure in the structure.'
mechanism: Bending (or any load that squeezes the stack) increases the normal force
  between the laminae, so friction between the mating faces stops further relative
  sliding and the stack turns into a single thicker beam whose bending stiffness rises
  roughly with the cube of the engaged thickness. Unlocking only requires releasing
  that compression, so the switching element is solid-to-solid friction rather than
  vacuum. The source reports that stiffness rises with the aid of the layer-jamming
  mechanism built into each actuator of a two-DoF finger.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Two-DoF soft finger with an integrated layer-jamming unit per actuator, printed
  as one multimaterial part on an Objet350 Connex (photopolymer jet, rigid and rubber-like
  materials), Zhu 2018
actuation:
- pneumatic
parameters:
- name: lamina thickness
  min: 0.2
  max: 1.0
  unit: mm
  note: proposed, not from source (abstract gives no dimensions); ~1-4 FDM perimeters
    of PETG or a TPU sheet
- name: number of laminae in stack
  min: 3
  max: 20
  unit: count
  note: proposed; source not read beyond the abstract
- name: lamina overlap (engaged) fraction
  min: 0.2
  max: 1.0
  unit: fraction of stack length
  note: proposed; sets how much of the finger locks per unit compression
- name: stack thickness across finger
  min: 4
  max: 16
  unit: mm
  note: proposed, fingertip-scale
- name: sleeve wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: proposed; must confine the stack without adding its own bending stiffness
- name: bend angle before lock
  min: 0
  max: 90
  unit: degrees
  note: source reports four achievable finger motions and higher stiffness with jamming,
    no angle values in the abstract
- name: lamina face friction pairing
  min: null
  max: null
  unit: null
  note: not reported; the mechanism depends on it (printed PETG-on-PETG or TPU-on-PETG
    are the FDM candidates)
- name: in-plane clearance between laminae
  min: 0.0
  max: 0.4
  unit: mm
  note: proposed; print-in-place gap needed so the sheets can slide when free
references:
- doi: 10.1109/mecatronics.2018.8495838
  arxiv: null
  title: A 3D printed Two DoF Soft Robotic Finger With Variable Stiffness
  year: 2018
  resolved: true
tags:
- stiffen
- lock
- grasp
- wipe
- scrape
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: same mechanism family as blk_overlapping_laminate_layer_jamming,
  blk_cross_layer_jamming_finger_body, blk_rotational_layer_jamming_printed_finger,
  blk_armadillo_osteoderm_layer_jamming and blk_particle_fibre_jamming_self_lock.
  What this card adds is a jamming stack integrated inside a printed (not cast) two-DoF
  finger, i.e. evidence that the sleeve, the laminae and the actuator can be one printed
  part. GAP FOR THIS SEED: the query asked for TENDON-driven jamming WITHOUT VACUUM.
  The only thing I could read is the abstract, and it does not say how the jamming
  unit is consolidated, so I cannot claim it is vacuum-free; treat the vacuum-free
  claim as unverified. No FDM/filament print in any hit for this seed, so fdm_evidence
  is empty and the print evidence is PolyJet. print_scale_mm: the abstract reports
  no prototype dimensions, so 40-90 mm is my proposal for a cobot fingertip-to-intermediate-phalanx
  brick, and bio_scale_mm is set to the same range because the source names no organism
  or anatomical unit (flagged rather than invented). Confidence 0.5: stacked printed
  laminae in a sleeve are trivially FDM-able in PETG/TPU, but the source''s own demonstration
  is a jetted-resin part and the locking input is pneumatic.'
provenance:
  query: tendon-actuated mechanical layer jamming without vacuum 3D printed
  seed: j011
  source: s2
  worker: j011
  batch: 3
---

# Layer-jamming lamina stack in printed finger

Organism: No organism in source (engineered layer jamming); nearest biological analogue is the overlapping osteoderm/laminate armour of Dasypus novemcinctus (nine-banded armadillo), already carried as blk_armadillo_osteoderm_layer_jamming.

Structure. A finger wall made of a stack of thin overlapping laminae laid side by side inside a printed sleeve, on the bending face of the finger, so that the sheets slide over one another while the finger curls and bind together once they are pressed into contact.

Function. It gives the same finger two very different states: a soft, easily curled state for wrapping and conforming, and a stiff state that resists the external load of a grasp or a wipe without any fluid being held under pressure in the structure.

Mechanism. Bending (or any load that squeezes the stack) increases the normal force between the laminae, so friction between the mating faces stops further relative sliding and the stack turns into a single thicker beam whose bending stiffness rises roughly with the cube of the engaged thickness. Unlocking only requires releasing that compression, so the switching element is solid-to-solid friction rather than vacuum. The source reports that stiffness rises with the aid of the layer-jamming mechanism built into each actuator of a two-DoF finger.

Scale: organism 40 to 90 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Two-DoF soft finger with an integrated layer-jamming unit per actuator, printed as one multimaterial part on an Objet350 Connex (photopolymer jet, rigid and rubber-like materials), Zhu 2018

References:
- A 3D printed Two DoF Soft Robotic Finger With Variable Stiffness (2018), doi:10.1109/mecatronics.2018.8495838

Notes. OVERLAP: same mechanism family as blk_overlapping_laminate_layer_jamming, blk_cross_layer_jamming_finger_body, blk_rotational_layer_jamming_printed_finger, blk_armadillo_osteoderm_layer_jamming and blk_particle_fibre_jamming_self_lock. What this card adds is a jamming stack integrated inside a printed (not cast) two-DoF finger, i.e. evidence that the sleeve, the laminae and the actuator can be one printed part. GAP FOR THIS SEED: the query asked for TENDON-driven jamming WITHOUT VACUUM. The only thing I could read is the abstract, and it does not say how the jamming unit is consolidated, so I cannot claim it is vacuum-free; treat the vacuum-free claim as unverified. No FDM/filament print in any hit for this seed, so fdm_evidence is empty and the print evidence is PolyJet. print_scale_mm: the abstract reports no prototype dimensions, so 40-90 mm is my proposal for a cobot fingertip-to-intermediate-phalanx brick, and bio_scale_mm is set to the same range because the source names no organism or anatomical unit (flagged rather than invented). Confidence 0.5: stacked printed laminae in a sleeve are trivially FDM-able in PETG/TPU, but the source's own demonstration is a jetted-resin part and the locking input is pneumatic.
