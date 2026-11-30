---
id: blk_autotomy_plane_sacrificial_breakage
name: Autotomy plane sacrificial breakage zones
organism: Asterias rubens (common starfish) and Ophiocomina nigra (brittlestar)
structure: A plane cut across every anatomical component of a detachable arm - dorsolateral
  and ambulacral body wall, mutable collagenous ligaments, muscle, stereom, coelomic
  lining - so that the plane is an assemblage of breakage zones rather than one notch.
  In the starfish it lies at the base of the arm; in brittlestars comparable planes
  traverse the intervertebral ligaments and the autotomy tendons of the intervertebral
  muscle.
function: 'Defensive self-detachment: the animal drops a grabbed arm in seconds and
  escapes, and the plane is designed for rapid detachment in the first place. Autotomy
  is the commonest proximate cause of structural loss in echinoderms, so most regeneration
  starts from the retained side of a clean fracture surface.'
mechanism: Most of the joint's normal tensile strength sits in mutable collagenous
  structures, and at autotomy those are extremely destabilised, so 'potential sites
  of weakness' lose tensile strength only at that moment while 'permanent sites of
  weakness' are always waiting to fracture under external force. The combination turns
  a tough, load-bearing joint into a pre-defined fracture path with no extra hardware.
  Table 1 codes the brittlestar intervertebral ligament, the intervertebral-muscle
  autotomy tendon and the arm-plate ligaments Id (irreversible destiffening), the
  same tissue family that is reversible (R) elsewhere in the same arm.
bio_scale_mm:
- 2.0
- 25.0
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- other
parameters:
- name: breakage zones across the plane
  min: 2
  max: 6
  unit: count
  note: source describes the plane as an assemblage of zones traversing the individual
    anatomical components (dermis, ligament, muscle, stereom); the count is my reading
    of that list, not a measured number
- name: notch depth / shank width
  min: 0.3
  max: 0.8
  unit: ratio
  note: proposal; no geometry in the sources. Print as an array of through-slots leaving
    ligaments of chosen section
- name: share of plane that is permanent weakness
  min: null
  max: null
  unit: '%'
  note: sources state both permanent and potential weak sites exist but give no ratio
- name: plane offset from the hinge axis
  min: 0
  max: 8
  unit: mm
  note: proposal; lets the release sit proximal or distal to the joint so the fracture
    face stays clean
- name: release displacement
  min: 1
  max: 10
  unit: mm
  note: proposal for how far a tendon-pulled wedge or peel must travel to destabilise
    the plane
- name: plane width (neck)
  min: 2
  max: 8
  unit: mm
  note: proposal for the sacrificial neck of a fingertip or tool carrier, sized to
    a 0.4 mm nozzle perimeter path
references:
- doi: 10.1002/jemt.1185
  arxiv: null
  title: Autotomy as a prelude to regeneration in echinoderms
  year: 2001
  resolved: true
- doi: 10.3390/md21030138
  arxiv: null
  title: 'Morphological and Physiological Aspects of Mutable Collagenous Tissue at
    the Autotomy Plane of the Starfish Asterias rubens L. (Echinodermata, Asteroidea):
    An Echinoderm Paradigm'
  year: 2023
  resolved: true
- doi: 10.3390/encyclopedia5040185
  arxiv: null
  title: 'Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms'
  year: 2025
  resolved: true
- doi: 10.1371/journal.pone.0195836
  arxiv: null
  title: 'Molecular mechanisms of fission in echinoderms: Transcriptome analysis'
  year: 2018
  resolved: true
tags:
- lock
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Highest confidence in this seed because the mechanism is purely geometric
  once the switch is removed: an array of pre-set weak zones that carries load normally
  and fractures on a chosen line prints exactly in PLA/PETG. Uses: an overload fuse
  at the finger base so a crash shears a 20-USD tip instead of a gearbox, and a quick-change
  neck for fingertips and carried instruments (media handling). It is one-shot, like
  the biological Id state. Overlaps: ''intervertebral'' and ''ratchet'' both belong
  to the lock family and both hold rather than release, so this is the release-direction
  companion to them; it also gives a printed face to the ''finger_root''/''palm''
  interface. Fission paper cited because it shows strength can be dropped chemically
  too (proteases and their inhibitors in the ECM, tensilins as TIMPs), which maps
  onto a water-soluble PVA bond released by moisture - my proposal, not a source claim.
  No source printed or measured any of this at mm scale: bio_scale 2-25 mm is my estimate
  of an arm-width plane (sources report only um micrographs), print_scale 20-70 mm
  is my choice for a finger shank.'
provenance:
  query: echinoderm catch connective tissue mechanics
  seed: s017
  source: openalex
  worker: s017
  batch: 1
---

# Autotomy plane sacrificial breakage zones

Organism: Asterias rubens (common starfish) and Ophiocomina nigra (brittlestar).

Structure. A plane cut across every anatomical component of a detachable arm - dorsolateral and ambulacral body wall, mutable collagenous ligaments, muscle, stereom, coelomic lining - so that the plane is an assemblage of breakage zones rather than one notch. In the starfish it lies at the base of the arm; in brittlestars comparable planes traverse the intervertebral ligaments and the autotomy tendons of the intervertebral muscle.

Function. Defensive self-detachment: the animal drops a grabbed arm in seconds and escapes, and the plane is designed for rapid detachment in the first place. Autotomy is the commonest proximate cause of structural loss in echinoderms, so most regeneration starts from the retained side of a clean fracture surface.

Mechanism. Most of the joint's normal tensile strength sits in mutable collagenous structures, and at autotomy those are extremely destabilised, so 'potential sites of weakness' lose tensile strength only at that moment while 'permanent sites of weakness' are always waiting to fracture under external force. The combination turns a tough, load-bearing joint into a pre-defined fracture path with no extra hardware. Table 1 codes the brittlestar intervertebral ligament, the intervertebral-muscle autotomy tendon and the arm-plate ligaments Id (irreversible destiffening), the same tissue family that is reversible (R) elsewhere in the same arm.

Scale: organism 2 to 25 mm; proposed brick 20 to 70 mm.

References:
- Autotomy as a prelude to regeneration in echinoderms (2001), doi:10.1002/jemt.1185
- Morphological and Physiological Aspects of Mutable Collagenous Tissue at the Autotomy Plane of the Starfish Asterias rubens L. (Echinodermata, Asteroidea): An Echinoderm Paradigm (2023), doi:10.3390/md21030138
- Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms (2025), doi:10.3390/encyclopedia5040185
- Molecular mechanisms of fission in echinoderms: Transcriptome analysis (2018), doi:10.1371/journal.pone.0195836

Notes. Highest confidence in this seed because the mechanism is purely geometric once the switch is removed: an array of pre-set weak zones that carries load normally and fractures on a chosen line prints exactly in PLA/PETG. Uses: an overload fuse at the finger base so a crash shears a 20-USD tip instead of a gearbox, and a quick-change neck for fingertips and carried instruments (media handling). It is one-shot, like the biological Id state. Overlaps: 'intervertebral' and 'ratchet' both belong to the lock family and both hold rather than release, so this is the release-direction companion to them; it also gives a printed face to the 'finger_root'/'palm' interface. Fission paper cited because it shows strength can be dropped chemically too (proteases and their inhibitors in the ECM, tensilins as TIMPs), which maps onto a water-soluble PVA bond released by moisture - my proposal, not a source claim. No source printed or measured any of this at mm scale: bio_scale 2-25 mm is my estimate of an arm-width plane (sources report only um micrographs), print_scale 20-70 mm is my choice for a finger shank.
