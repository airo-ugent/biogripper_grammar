---
id: blk_resilin_biased_one_way_vein_hinge
name: Resilin-biased one-way vein hinge
organism: Dermaptera (earwig hindwing veins)
structure: Broadened vein patches where the radial and the intercalary veins cross
  the ring fold. Radial veins carry 'closed' patches with the elastic protein resilin
  on the dorsal face; intercalary veins carry 'open' patches with resilin on the ventral
  face.
function: These patches store the elastic energy that makes the wing self-fold and
  stay stably folded although the wing has no muscle in it. Their alternating dorsal/ventral
  placement decides which crease may become a mountain and which a valley, so incorrect
  folding is prevented.
mechanism: 'A soft layer on one face of an otherwise stiff crease makes bending strongly
  asymmetric: folding toward the soft side stretches it, folding the other way fights
  the stiff face, giving the joint a preferred direction plus a restoring moment toward
  its stored state (resilin modulus 0.4-1.5 MPa). Alternating which face carries the
  soft layer from vein to vein propagates a single folding order through the whole
  fan. The printed equivalent is a stiff PETG/PLA panel whose crease line carries
  a TPU band on one face only, i.e. an off-neutral-axis soft strip that both sets
  fold direction and returns the fold.'
bio_scale_mm:
- 0.5
- 4.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- pneumatic
parameters:
- name: soft_layer_youngs_modulus
  min: 0.4
  max: 1.5
  unit: MPa
  note: resilin of the wing hinge (Binder 2025); sets the soft filament to pair with
    a 1-3 GPa PETG/PLA panel
- name: patch_face_alternation
  min: null
  max: null
  unit: dorsal/ventral
  note: closed patches dorsal on radial veins, open patches ventral on intercalary
    veins - the rule to copy (Binder 2025)
- name: hinge_position_along_rib
  min: 0.45
  max: 0.55
  unit: fraction of rib length
  note: oval bending point 'at the middle of the fan' (Saito 2020); fraction derived
    from that wording
- name: soft_band_width
  min: 2
  max: 5
  unit: mm
  note: PROPOSED, not from source - a printed crease band at fingertip scale
- name: panel_to_soft_thickness_ratio
  min: 3
  max: 10
  unit: '-'
  note: 'PROPOSED: directional asymmetry of a bilayer crease grows with the stiffness
    x thickness contrast'
- name: crease_fold_angle
  min: 150
  max: 180
  unit: deg
  note: PROPOSED flat-fold target implied by the origami models; no value published
    in the texts read
references:
- doi: 10.3390/biomimetics11010009
  arxiv: null
  title: 'Quantifying Nature’s Bistability: Simulation of Earwig Fan Folding'
  year: 2025
  resolved: true
- doi: 10.1073/pnas.2005769117
  arxiv: null
  title: 'Earwig fan designing: Biomimetic and evolutionary biology applications'
  year: 2020
  resolved: true
tags:
- conform
- wrap
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: this is the direction-biased, energy-storing sibling of the existing
  flexure brick (which is a symmetric hinge), and it does the return job that return_strip
  currently does with an external antagonist strip - here the return is inside the
  crease. Conceptually the bending analogue of pad_scales (anisotropic friction) -
  anisotropic bending. No source in the seed printed this hinge, so both evidence
  lists are empty. Doubt: needs dual-material or IDEX printing, or a bonded/overmoulded
  TPU strip, for the one-face soft band; no source gives patch dimensions in mm, so
  bio_scale_mm (hinge zone of a single vein, estimated) and three of six parameters
  are proposals flagged as such. Haas, Gorb and Wootton 2000 ''Elastic joints in dermapteran
  hind wings'' is the primary source for these joints but its hit carried an empty
  abstract and no full text, so it is deliberately NOT cited - fetch it before promoting
  this card.'
provenance:
  query: earwig wing folding
  seed: s198
  source: openalex
  worker: s198
  batch: 1
---

# Resilin-biased one-way vein hinge

Organism: Dermaptera (earwig hindwing veins).

Structure. Broadened vein patches where the radial and the intercalary veins cross the ring fold. Radial veins carry 'closed' patches with the elastic protein resilin on the dorsal face; intercalary veins carry 'open' patches with resilin on the ventral face.

Function. These patches store the elastic energy that makes the wing self-fold and stay stably folded although the wing has no muscle in it. Their alternating dorsal/ventral placement decides which crease may become a mountain and which a valley, so incorrect folding is prevented.

Mechanism. A soft layer on one face of an otherwise stiff crease makes bending strongly asymmetric: folding toward the soft side stretches it, folding the other way fights the stiff face, giving the joint a preferred direction plus a restoring moment toward its stored state (resilin modulus 0.4-1.5 MPa). Alternating which face carries the soft layer from vein to vein propagates a single folding order through the whole fan. The printed equivalent is a stiff PETG/PLA panel whose crease line carries a TPU band on one face only, i.e. an off-neutral-axis soft strip that both sets fold direction and returns the fold.

Scale: organism 0.5 to 4 mm; proposed brick 15 to 60 mm.

References:
- Quantifying Nature’s Bistability: Simulation of Earwig Fan Folding (2025), doi:10.3390/biomimetics11010009
- Earwig fan designing: Biomimetic and evolutionary biology applications (2020), doi:10.1073/pnas.2005769117

Notes. Overlap: this is the direction-biased, energy-storing sibling of the existing flexure brick (which is a symmetric hinge), and it does the return job that return_strip currently does with an external antagonist strip - here the return is inside the crease. Conceptually the bending analogue of pad_scales (anisotropic friction) - anisotropic bending. No source in the seed printed this hinge, so both evidence lists are empty. Doubt: needs dual-material or IDEX printing, or a bonded/overmoulded TPU strip, for the one-face soft band; no source gives patch dimensions in mm, so bio_scale_mm (hinge zone of a single vein, estimated) and three of six parameters are proposals flagged as such. Haas, Gorb and Wootton 2000 'Elastic joints in dermapteran hind wings' is the primary source for these joints but its hit carried an empty abstract and no full text, so it is deliberately NOT cited - fetch it before promoting this card.
