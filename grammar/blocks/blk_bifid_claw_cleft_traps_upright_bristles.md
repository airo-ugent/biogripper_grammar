---
id: blk_bifid_claw_cleft_traps_upright_bristles
name: Bifid claw cleft traps upright bristles
organism: Chnootriba elaterii (melon ladybird beetle, Coccinellidae), adult pretarsal
  claws; fourth-instar larval single claw as the contrast
structure: 'Each adult claw is bifid dentate: a main curved hook plus a basal tooth
  set off from it by a deep cleft. The larva has only a single simple claw. Both stages
  also carry two hairy tenent-setae pads on the ventral faces of the first and second
  tarsomeres.'
function: Lets the beetle hook upright plant hairs and hold on where a smooth claw
  would be lifted off the hairy leaf, and explains why the same insect grips some
  cucurbit leaves well and others badly.
mechanism: 'A stiff upright fibre is a discrete asperity: it stands in the cleft between
  tooth and hook and takes shear, so the claw engages the pile at full depth. Flexible
  fibres bend away and give no reaction force, so a dense short flexible pile puts
  the animal out of contact with the leaf surface entirely and grip collapses for
  claws and pads together. Glandular (secreting) hairs changed nothing, so the effect
  is mechanical, not chemical.'
bio_scale_mm:
- 0.008
- 0.604
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: cleft width
  min: 0.5
  max: 3
  unit: mm
  note: must admit exactly one upright fibre or fabric loop; the biological cleft
    is drawn in cryo-SEM Fig. 1b,c but not measured numerically in the text read
- name: cleft depth
  min: 1
  max: 4
  unit: mm
  note: deeper clefts hold the fibre against pull-out but blunt the hook
- name: tooth-to-tip offset
  min: 0.5
  max: 2
  unit: mm
  note: how far up the shaft the basal tooth sits from the main tip; sets the fibre
    length it can catch
- name: claw length
  min: 6
  max: 15
  unit: mm
  note: 'surrogate: 0.604 mm insect claw (Monochamus, Voigt 2017)'
- name: engaged fibre diameter
  min: 0.3
  max: 1.5
  unit: mm
  note: printed bristle, monofilament or fabric loop the brick is meant to catch
- name: pile height above the surface
  min: 2
  max: 8
  unit: mm
  note: short dense pile was the worst case in the source; tall sparse pile lets the
    claw reach the substrate
- name: pile stiffness class
  min: null
  max: null
  unit: null
  note: the split in the data is stiff versus flexible fibres; no number is given,
    so sort candidate cleaning media by a simple bend test
- name: claws per element
  min: 2
  max: 6
  unit: count
  note: paired teeth per claw, several claws per pad; the single-claw larva lost grip
    where the bifid adult did not
references:
- doi: 10.3390/insects13121123
  arxiv: null
  title: Effect of Leaf Trichomes in Different Species of Cucurbitaceae on Attachment
    Ability of the Melon Ladybird Beetle Chnootriba elaterii
  year: 2022
  resolved: true
- doi: 10.1186/s40851-017-0076-5
  arxiv: null
  title: 'Strongest grip on the rod: tarsal morphology and attachment of Japanese
    pine sawyer beetles'
  year: 2017
  resolved: true
tags:
- adhere
- lock
- grasp
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_dentate_claw_trap_for_plant_hairs and blk_dentate_claw_slot_for_soft_fibres,
  both of which already name Chnootriba elaterii. Adds: (i) the adult-versus-larva
  control inside one species, which pins the benefit on stiff pile specifically to
  the paired teeth rather than to the claws in general; (ii) the negative result for
  dense flexible pile (both claws and setal pads lose) and for glandular hairs, which
  is a warning for cloth-and-brush work on looped fabrics; (iii) a cleft-width-by-depth
  parameter pair a printed template can actually span. The bio_scale_mm range is a
  surrogate, not a Chnootriba measurement: no claw dimension is given numerically
  in the text read (only cryo-SEM figures), so the 0.008 mm tip and 0.604 mm claw
  come from Monochamus alternatus (Voigt 2017) in the same seed set. print_scale_mm
  10-30 mm is a clawed fingertip insert. No FDM or other print evidence in any source
  here. The related bark-beetle tarsal microstructure hit (10.1016/j.aspen.2013.01.003)
  had an empty abstract and is not cited.'
provenance:
  query: beetle tarsal claw attachment
  seed: b001
  source: openalex
  worker: b001
  batch: 3
---

# Bifid claw cleft traps upright bristles

Organism: Chnootriba elaterii (melon ladybird beetle, Coccinellidae), adult pretarsal claws; fourth-instar larval single claw as the contrast.

Structure. Each adult claw is bifid dentate: a main curved hook plus a basal tooth set off from it by a deep cleft. The larva has only a single simple claw. Both stages also carry two hairy tenent-setae pads on the ventral faces of the first and second tarsomeres.

Function. Lets the beetle hook upright plant hairs and hold on where a smooth claw would be lifted off the hairy leaf, and explains why the same insect grips some cucurbit leaves well and others badly.

Mechanism. A stiff upright fibre is a discrete asperity: it stands in the cleft between tooth and hook and takes shear, so the claw engages the pile at full depth. Flexible fibres bend away and give no reaction force, so a dense short flexible pile puts the animal out of contact with the leaf surface entirely and grip collapses for claws and pads together. Glandular (secreting) hairs changed nothing, so the effect is mechanical, not chemical.

Scale: organism 0.008 to 0.604 mm; proposed brick 10 to 30 mm.

References:
- Effect of Leaf Trichomes in Different Species of Cucurbitaceae on Attachment Ability of the Melon Ladybird Beetle Chnootriba elaterii (2022), doi:10.3390/insects13121123
- Strongest grip on the rod: tarsal morphology and attachment of Japanese pine sawyer beetles (2017), doi:10.1186/s40851-017-0076-5

Notes. Overlaps blk_dentate_claw_trap_for_plant_hairs and blk_dentate_claw_slot_for_soft_fibres, both of which already name Chnootriba elaterii. Adds: (i) the adult-versus-larva control inside one species, which pins the benefit on stiff pile specifically to the paired teeth rather than to the claws in general; (ii) the negative result for dense flexible pile (both claws and setal pads lose) and for glandular hairs, which is a warning for cloth-and-brush work on looped fabrics; (iii) a cleft-width-by-depth parameter pair a printed template can actually span. The bio_scale_mm range is a surrogate, not a Chnootriba measurement: no claw dimension is given numerically in the text read (only cryo-SEM figures), so the 0.008 mm tip and 0.604 mm claw come from Monochamus alternatus (Voigt 2017) in the same seed set. print_scale_mm 10-30 mm is a clawed fingertip insert. No FDM or other print evidence in any source here. The related bark-beetle tarsal microstructure hit (10.1016/j.aspen.2013.01.003) had an empty abstract and is not cited.
