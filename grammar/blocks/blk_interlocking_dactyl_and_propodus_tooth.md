---
id: blk_interlocking_dactyl_and_propodus_tooth
name: Interlocking dactyl and propodus tooth rows
organism: 'Decapoda chelae: Necora puber (velvet swimming crab) and Homarus americanus
  (Boston lobster)'
structure: A chela closes two separate tooth rows onto each other, one on the dactylus
  and one on the propodus, and the two rows are deliberately not mirror images. On
  a lobster cutter the dactylar serration is finer and more regular than the propodal
  row and the teeth are spine-like; on a crusher the rounded propodal tubercles are
  far larger than the dactylar teeth, and because the dactylus is curved the two rows
  meet along an angled line.
function: The engaged rows hold a smooth, wet shell or a soft body along a cutting
  edge without the animal needing to crush it, and let one closure serve as pinch,
  hold or cut.
mechanism: 'Staggered engagement turns a purely normal closing force into shear resistance:
  the object sits in a pocket bounded by four tooth flanks, so pulling it out means
  making the flanks ride over one another. Load is confined to tooth tips, so a small
  total force gives a high local pressure on a cloth loop while the weave itself is
  not cut. The asymmetry between the two rows is what lets a range of object thicknesses
  each find a pocket.'
bio_scale_mm:
- 3.0
- 27.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Seven bionic finger-surface pads carrying cutter and crusher tooth profiles, made
  in soft silicone (Shore 10A) and mounted on a pneumatic soft adaptive finger; forming
  process not stated, Jiang et al. 2021
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: row pitch
  min: 1.5
  max: 6
  unit: mm
  note: proposed for printed TPU; must stay above the weave pitch of the media
- name: tooth height
  min: 1
  max: 4
  unit: mm
  note: proposed
- name: tooth height to pitch
  min: 0.4
  max: 0.8
  unit: ratio
  note: derived from the sources' spine-like versus tubercle profiles
- name: row stagger offset
  min: 0.35
  max: 0.5
  unit: fraction of pitch
  note: proposed; makes the closing rows pass each other
- name: tip radius (bluntness)
  min: 0.4
  max: 2
  unit: mm
  note: printed evidence exists only for soft moulded teeth; blunt to spare fabric
- name: row-pair size asymmetry
  min: 1
  max: 3
  unit: ratio
  note: crusher propodal tubercles much larger than dactylar teeth; lobster cutter
    rows similar
- name: engagement depth
  min: 0.5
  max: 2
  unit: mm
  note: proposed, the media thickness actually captured between flanks
- name: edge included angle
  min: 40
  max: 90
  unit: deg
  note: proposed
references:
- doi: 10.3354/meps025063
  arxiv: null
  title: Handling methods used by the velvet swimming crab Liocarcinus puber when
    feeding on molluscs and shore crabs
  year: 1985
  resolved: true
- doi: 10.3389/frobt.2021.787187
  arxiv: null
  title: Rigid-Soft Interactive Design of a Lobster-Inspired Finger Surface for Enhanced
    Grasping Underwater
  year: 2021
  resolved: true
tags:
- grasp
- lock
- wipe
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Proposed brick: two complementary printed ridge strips facing each other (finger
  pad versus anvil on the mate finger), half-pitch staggered with rounded tips, so
  a cloth loop or thin sponge sheet is trapped in the ridge pockets yet can still
  be fed through under high normal load - a removable-media clamp with no fastener.
  Overlap: pad_bristle family (blk_sawtooth_tip_and_clasping_notch, blk_comb_toothed_mandible_rake);
  the wet-performance half of the idea is split out into the ''Textured skin over
  a conforming pad'' card. Evidence caveat: the only printed version is silicone,
  Shore 10A, process unstated, so nothing here is FDM, and the 14,000-grasp study
  used rigid resin test objects, not cloth. Printing two matched rows within about
  0.5 mm on TPU is the main practical risk.'
provenance:
  query: crab claw grasping soft prey
  seed: m016
  source: openalex
  worker: m016
  batch: 3
---

# Interlocking dactyl and propodus tooth rows

Organism: Decapoda chelae: Necora puber (velvet swimming crab) and Homarus americanus (Boston lobster).

Structure. A chela closes two separate tooth rows onto each other, one on the dactylus and one on the propodus, and the two rows are deliberately not mirror images. On a lobster cutter the dactylar serration is finer and more regular than the propodal row and the teeth are spine-like; on a crusher the rounded propodal tubercles are far larger than the dactylar teeth, and because the dactylus is curved the two rows meet along an angled line.

Function. The engaged rows hold a smooth, wet shell or a soft body along a cutting edge without the animal needing to crush it, and let one closure serve as pinch, hold or cut.

Mechanism. Staggered engagement turns a purely normal closing force into shear resistance: the object sits in a pocket bounded by four tooth flanks, so pulling it out means making the flanks ride over one another. Load is confined to tooth tips, so a small total force gives a high local pressure on a cloth loop while the weave itself is not cut. The asymmetry between the two rows is what lets a range of object thicknesses each find a pocket.

Scale: organism 3 to 27 mm; proposed brick 40 to 70 mm.

Other print evidence (not FDM):
- Seven bionic finger-surface pads carrying cutter and crusher tooth profiles, made in soft silicone (Shore 10A) and mounted on a pneumatic soft adaptive finger; forming process not stated, Jiang et al. 2021

References:
- Handling methods used by the velvet swimming crab Liocarcinus puber when feeding on molluscs and shore crabs (1985), doi:10.3354/meps025063
- Rigid-Soft Interactive Design of a Lobster-Inspired Finger Surface for Enhanced Grasping Underwater (2021), doi:10.3389/frobt.2021.787187

Notes. Proposed brick: two complementary printed ridge strips facing each other (finger pad versus anvil on the mate finger), half-pitch staggered with rounded tips, so a cloth loop or thin sponge sheet is trapped in the ridge pockets yet can still be fed through under high normal load - a removable-media clamp with no fastener. Overlap: pad_bristle family (blk_sawtooth_tip_and_clasping_notch, blk_comb_toothed_mandible_rake); the wet-performance half of the idea is split out into the 'Textured skin over a conforming pad' card. Evidence caveat: the only printed version is silicone, Shore 10A, process unstated, so nothing here is FDM, and the 14,000-grasp study used rigid resin test objects, not cloth. Printing two matched rows within about 0.5 mm on TPU is the main practical risk.
