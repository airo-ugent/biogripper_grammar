---
id: blk_origami_variable_friction_finger
name: Origami variable-friction finger epidermis
organism: Homo sapiens (glabrous fingertip pulp and fingerprint ridges)
structure: 'A thin skin for the front of a finger: a parametric accordion of mountain/valley
  folds with hard low-friction facets (sanded ABS/PLA/PETG, mu ~ 0.08), soft TPU living
  hinges at the fold roots, and small ''limiting faces'' that stop the fold over-travelling;
  the high-friction face (moulded Ecoflex 00-10 with a checkered micro-relief, mu
  0.52-0.77) sits recessed between them.'
function: 'A human finger pad grips firmly when the soft pulp is loaded and slides
  on its surface when contact is light, letting the hand reorient an object without
  losing hold. The printed version gives the same two states on demand: high friction
  to hold, low friction to slide or pivot the grasped part.'
mechanism: Folding the accordion changes which material is outermost. Flat = the high-friction
  silicone face carries the contact load; a tendon pull folds it up to a preset angle
  so the low-friction thermoplastic facets become the contact face and the high-friction
  layer is lifted clear. The limiting faces make the switch binary and repeatable,
  and the change in overall thickness between modes must exceed the accidental-contact
  margin (they chose the largest fold angle partly for this). A two-finger 2-DoF Yale-OpenHand-derived
  gripper with these surfaces beat the same hand with fixed friction in translation
  and rotation tasks; pattern density and valley gap were the dominant parameters,
  with denser patterns giving a smaller gap and smaller height change and therefore
  more stable manipulation.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- O-VF surfaces printed ABS with TPU flexible hinges on a CraftBot Plus filament printer;
  hand fingers also printed in ABS on the same machine (Lu 2024)
other_print_evidence:
- Hand/finger structure printed on Stratasys Objet 260/500 in VeroClear (jetted photopolymer)
  alongside the ABS CraftBot parts (Lu 2024)
- High-friction contact face moulded separately in Ecoflex 10 silicone with a checkered
  relief and glued to the printed surface - consumer printers cannot print silicone
  (Lu 2024)
actuation:
- tendon
- servo
- passive
parameters:
- name: low-friction facet length l
  min: 3
  max: 10
  unit: mm
  note: constrained by print capability and total surface length
- name: pattern density n (fold units per surface)
  min: null
  max: null
  unit: '-'
  note: the two dominant parameters with valley gap; higher density gave smaller valley
    gap and smaller height change and the most stable in-hand manipulation
- name: folding angle beta
  min: 10
  max: 30
  unit: deg
  note: selected 30 deg so the alternate friction face can never be touched by accident;
    higher beta = more compression and more force
- name: fold layer (living hinge) thickness t
  min: 0.3
  max: 0.3
  unit: mm
  note: held constant; minimum set by printer resolution. TPU at the hinge - all-ABS
    hit 540 MPa von Mises and yielded, TPU peaked at 4.6 MPa under an 8.6 MPa yield
- name: limiting face length a
  min: 2
  max: 2
  unit: mm
  note: held constant; these faces contact each other when folded and cap the over-fold,
    which is what makes the state change repeatable
- name: unit fold angle
  min: 0.175
  max: 0.785
  unit: rad
  note: constrained range stated in the source; the Greek symbol was lost in the extracted
    text, so the exact variable name should be re-checked against the figure
- name: inter-mode compression stroke (height change)
  min: 1.9
  max: 16.8
  unit: mm
  note: 1.9 mm at beta 10 deg, 7.5 mm at 20 deg, 16.8 mm at 30 deg; the pad is thinnest
    in one mode and thickens in the other
- name: friction contrast (low face vs high face)
  min: 0.08
  max: 0.77
  unit: COF
  note: sanded PETG/ABS/PLA all measured 0.08; Ecoflex 00-10/00-20/00-30 measured
    0.52-0.77 by surface finish, best being checkered 00-10
references:
- doi: 10.1109/lra.2020.2972833
  arxiv: '2404.09644'
  title: An Origami-Inspired Variable Friction Surface for Increasing the Dexterity
    of Robotic Grippers
  year: 2024
  resolved: true
tags:
- grasp
- wipe
- conform
- clean
confidence: 0.8
status: parked
restricted: false
notes: 'OVERLAP: pad_scales (blk_snake_scale) also engineers friction at the pad,
  but passively and anisotropically (direction-dependent), whereas this switches the
  exposed material with one on/off pull - same target, different control authority;
  pad_plain is the unstructured baseline this replaces. print_scale_mm [40,120] mm
  is a fingertip-patch share of the source''s 173 x 51 x 16.3 mm finger (its own printed
  skin), thickened to ~16 mm. bio_scale_mm [10,20] mm is an ESTIMATE of human finger-pad
  contact width; the source cites the finger-pad/fingerprint-ridge literature but
  gives no anatomical dimension. Two caveats for our library: (a) the high-friction
  face was cast silicone bonded on, so an all-FDM brick must substitute a printed
  soft TPU face and will lose some of the 0.08 -> 0.63 COF jump; (b) the published
  pair is ABS/TPU, while our target set is TPU/PETG/PLA - the source measured sanded
  PETG and PLA at the same 0.08 COF as ABS, so the low-friction face is fine in PETG
  or PLA. Date mismatch to resolve during verification: the hits file gives year 2024
  (arXiv posting) but the DOI is RA-L 2020 and the manuscript dates in the header
  are 2019-2020. The actuation detail worth stealing: a DC geared motor holds the
  folded state with gearbox resistance and a tension spring returns it, i.e. no brake
  and no sensor.'
provenance:
  query: origami gripper
  seed: s193
  source: arxiv
  worker: s193
  batch: 1
---

# Origami variable-friction finger epidermis

Organism: Homo sapiens (glabrous fingertip pulp and fingerprint ridges).

Structure. A thin skin for the front of a finger: a parametric accordion of mountain/valley folds with hard low-friction facets (sanded ABS/PLA/PETG, mu ~ 0.08), soft TPU living hinges at the fold roots, and small 'limiting faces' that stop the fold over-travelling; the high-friction face (moulded Ecoflex 00-10 with a checkered micro-relief, mu 0.52-0.77) sits recessed between them.

Function. A human finger pad grips firmly when the soft pulp is loaded and slides on its surface when contact is light, letting the hand reorient an object without losing hold. The printed version gives the same two states on demand: high friction to hold, low friction to slide or pivot the grasped part.

Mechanism. Folding the accordion changes which material is outermost. Flat = the high-friction silicone face carries the contact load; a tendon pull folds it up to a preset angle so the low-friction thermoplastic facets become the contact face and the high-friction layer is lifted clear. The limiting faces make the switch binary and repeatable, and the change in overall thickness between modes must exceed the accidental-contact margin (they chose the largest fold angle partly for this). A two-finger 2-DoF Yale-OpenHand-derived gripper with these surfaces beat the same hand with fixed friction in translation and rotation tasks; pattern density and valley gap were the dominant parameters, with denser patterns giving a smaller gap and smaller height change and therefore more stable manipulation.

Scale: organism 10 to 20 mm; proposed brick 40 to 120 mm.

FDM evidence:
- O-VF surfaces printed ABS with TPU flexible hinges on a CraftBot Plus filament printer; hand fingers also printed in ABS on the same machine (Lu 2024)

Other print evidence (not FDM):
- Hand/finger structure printed on Stratasys Objet 260/500 in VeroClear (jetted photopolymer) alongside the ABS CraftBot parts (Lu 2024)
- High-friction contact face moulded separately in Ecoflex 10 silicone with a checkered relief and glued to the printed surface - consumer printers cannot print silicone (Lu 2024)

References:
- An Origami-Inspired Variable Friction Surface for Increasing the Dexterity of Robotic Grippers (2024), doi:10.1109/lra.2020.2972833

Notes. OVERLAP: pad_scales (blk_snake_scale) also engineers friction at the pad, but passively and anisotropically (direction-dependent), whereas this switches the exposed material with one on/off pull - same target, different control authority; pad_plain is the unstructured baseline this replaces. print_scale_mm [40,120] mm is a fingertip-patch share of the source's 173 x 51 x 16.3 mm finger (its own printed skin), thickened to ~16 mm. bio_scale_mm [10,20] mm is an ESTIMATE of human finger-pad contact width; the source cites the finger-pad/fingerprint-ridge literature but gives no anatomical dimension. Two caveats for our library: (a) the high-friction face was cast silicone bonded on, so an all-FDM brick must substitute a printed soft TPU face and will lose some of the 0.08 -> 0.63 COF jump; (b) the published pair is ABS/TPU, while our target set is TPU/PETG/PLA - the source measured sanded PETG and PLA at the same 0.08 COF as ABS, so the low-friction face is fine in PETG or PLA. Date mismatch to resolve during verification: the hits file gives year 2024 (arXiv posting) but the DOI is RA-L 2020 and the manuscript dates in the header are 2019-2020. The actuation detail worth stealing: a DC geared motor holds the folded state with gearbox resistance and a tension spring returns it, i.e. no brake and no sensor.
