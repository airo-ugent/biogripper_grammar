---
id: blk_self_cleaning_beetle_hairy_pad
name: Self-cleaning beetle hairy pad
organism: Gastrophysa viridula (green dock leaf beetle); compared with Carausius morosus
  (stick insect) smooth pad
structure: The tarsal attachment pad is a dense array of slender, individually backswept
  setae rather than one smooth soft membrane, each seta ending in its own small free
  tip.
function: 'It attaches the beetle to smooth vertical surfaces and, as a second measured
  benefit, stays working: in the thesis the hairy pad removed contaminating particles
  more rapidly and more efficiently than the smooth pad of stick insects, a self-cleaning
  ability not previously documented for insect adhesive organs.'
mechanism: Each seta is an independent small contact, so a particle loads only a few
  tips instead of bridging and lifting a whole pad, and the rest of the array keeps
  conforming. Because individual setae are asymmetric, friction is direction-dependent,
  which gives effortless detachment - and that easy release is what carries contamination
  out instead of pressing it into the pad. Attachment was reduced at every roughness
  tested, and worst where surface asperities were smaller than a seta tip diameter,
  so the array only self-maintains above a certain particle size.
bio_scale_mm:
- 0.3
- 1.2
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: peg diameter
  min: 1.2
  max: 3.0
  unit: mm
  note: proposed FDM-scale stand-in for a seta; source gives no absolute size, only
    a ratio to surface asperity
- name: peg height
  min: 2.0
  max: 5.0
  unit: mm
  note: proposed; aspect ratio 1.5-2 for a self-supporting printed peg
- name: peg pitch
  min: 2.5
  max: 6.0
  unit: mm
  note: proposed; particles must reach between pegs to be shed
- name: peg tilt (backsweep)
  min: 15
  max: 30
  unit: deg
  note: from the reported asymmetry of individual setae, which sets the direction-dependent
    friction
- name: pad backing thickness
  min: 2.0
  max: 4.0
  unit: mm
  note: proposed; lets the array conform locally
- name: patch size on fingertip
  min: 15
  max: 35
  unit: mm
  note: proposed
- name: smallest debris the array sheds
  min: 3.0
  max: 8.0
  unit: mm
  note: 'proposed, and the weak point: scales with the printed peg, not the biological
    seta tip'
references:
- doi: 10.17863/cam.16395
  arxiv: null
  title: Biomechanics of the fibrillar adhesive system in insects
  year: 2010
  resolved: true
- doi: 10.1016/j.porgcoat.2019.05.013
  arxiv: null
  title: 'Coatings preventing insect adhesion: An overview'
  year: 2019
  resolved: true
tags:
- conform
- adhere
- clean
- brush
confidence: 0.42
status: verified
restricted: false
notes: 'Overlap: pad_bristle and pad_scales (blk_snake_scale - the same direction-dependent
  friction trick at scale), and adhesion-without-vacuum seeds s115 (beetle tarsal
  setae), s127 (mushroom microstructures) and s106 (self-cleaning insect-leg surfaces),
  which is nearly this seed''s twin question. Both references are ABSTRACT ONLY -
  no text_file was fetched for them - so the mechanism here is the abstract''s own
  comparative claims and no geometry or dimension came through. The transferable result
  is comparative (hairy beats smooth for contamination removal), which survives a
  scale-up; the seta-tip-to-asperity argument does not, because real seta tips are
  micrometres and a printed peg is 1-3 mm, so a printed patch will only shed mm-scale
  fluff, not dust. That mismatch is why confidence is 0.42 and why this card is a
  candidate for the coarse-bristle merge rather than a microseta brick. Mechanical
  printability argument (criterion 1, no printed reference exists in these sources):
  a 1.5-3 mm conical peg array on a 2-4 mm TPU 95A backing prints as one part, self-supporting.
  The coating review is cited only for the abstract-level claim that multi-scale rough
  and particle-transferring surfaces defeat insect adhesion.'
provenance:
  query: dust removal insect cuticle grooming efficiency
  seed: s112
  source: openalex
  worker: s112
  batch: 1
---

# Self-cleaning beetle hairy pad

Organism: Gastrophysa viridula (green dock leaf beetle); compared with Carausius morosus (stick insect) smooth pad.

Structure. The tarsal attachment pad is a dense array of slender, individually backswept setae rather than one smooth soft membrane, each seta ending in its own small free tip.

Function. It attaches the beetle to smooth vertical surfaces and, as a second measured benefit, stays working: in the thesis the hairy pad removed contaminating particles more rapidly and more efficiently than the smooth pad of stick insects, a self-cleaning ability not previously documented for insect adhesive organs.

Mechanism. Each seta is an independent small contact, so a particle loads only a few tips instead of bridging and lifting a whole pad, and the rest of the array keeps conforming. Because individual setae are asymmetric, friction is direction-dependent, which gives effortless detachment - and that easy release is what carries contamination out instead of pressing it into the pad. Attachment was reduced at every roughness tested, and worst where surface asperities were smaller than a seta tip diameter, so the array only self-maintains above a certain particle size.

Scale: organism 0.3 to 1.2 mm; proposed brick 15 to 35 mm.

References:
- Biomechanics of the fibrillar adhesive system in insects (2010), doi:10.17863/cam.16395
- Coatings preventing insect adhesion: An overview (2019), doi:10.1016/j.porgcoat.2019.05.013

Notes. Overlap: pad_bristle and pad_scales (blk_snake_scale - the same direction-dependent friction trick at scale), and adhesion-without-vacuum seeds s115 (beetle tarsal setae), s127 (mushroom microstructures) and s106 (self-cleaning insect-leg surfaces), which is nearly this seed's twin question. Both references are ABSTRACT ONLY - no text_file was fetched for them - so the mechanism here is the abstract's own comparative claims and no geometry or dimension came through. The transferable result is comparative (hairy beats smooth for contamination removal), which survives a scale-up; the seta-tip-to-asperity argument does not, because real seta tips are micrometres and a printed peg is 1-3 mm, so a printed patch will only shed mm-scale fluff, not dust. That mismatch is why confidence is 0.42 and why this card is a candidate for the coarse-bristle merge rather than a microseta brick. Mechanical printability argument (criterion 1, no printed reference exists in these sources): a 1.5-3 mm conical peg array on a 2-4 mm TPU 95A backing prints as one part, self-supporting. The coating review is cited only for the abstract-level claim that multi-scale rough and particle-transferring surfaces defeat insect adhesion.
