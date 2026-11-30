---
id: blk_crusher_chela_tactile_hair_tufts
name: Crusher chela tactile hair tufts
organism: Homarus americanus (American lobster), tufts of tactile hairs on the cheliped
  cuticle of the crushing face
structure: The crushing face carries discrete tufts of tactile hairs set among the
  teeth; a regenerated crusher reproduces the number and the distribution of those
  tufts point for point alongside the dentition, so the tufts are a fixed part of
  the crushing surface, not stray setae.
function: The hairs report contact and movement of whatever is held between the toothed
  faces while the closer works, and they stand proud of the hard tooth rows. On a
  cloth-holding brick the same tufts lift and catch the nap of a microfibre cloth
  between the ribs.
mechanism: 'Each tuft is a small cluster of hairs flexing over only their own short
  length, so they bend when the held surface slides past them and recover when it
  stops. Because the tufts are distributed across the face, sliding in any direction
  deflects some tufts before the object moves far. Between printed ribs the hairs
  give a second, much softer engagement stage: the cloth fibres catch on the tufts
  at low normal force, which raises the shear resistance of the contact before the
  ribs seat.'
bio_scale_mm:
- 11.0
- 92.0
print_scale_mm:
- 5.0
- 15.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tuft spacing
  min: 4
  max: 12
  unit: mm
  note: proposal; source gives only that number and distribution are characteristic
- name: bristles per tuft
  min: 3
  max: 15
  unit: count
  note: proposal
- name: bristle length
  min: 3
  max: 8
  unit: mm
  note: proposal; TPU cantilever or stringed hair at this scale
- name: bristle diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: proposal at the nozzle limit
- name: tuft area fraction of the crushing face
  min: 0.05
  max: 0.3
  unit: fraction
  note: proposal
- name: tuft height proud of the rib crowns
  min: 1
  max: 4
  unit: mm
  note: proposal; the soft engagement stage must reach the cloth before the ribs do
references:
- doi: 10.1007/bf02161860
  arxiv: null
  title: The regeneration of two »crusher-claws« following the amputation of the normal
    asymmetrical chelæ of the lobster (homarus americanus)
  year: 1906
  resolved: true
- doi: 10.1002/neu.480231006
  arxiv: null
  title: 'Claw asymmetry in lobsters: case study in developmental neuroethology.'
  year: 1992
  resolved: true
tags:
- grasp
- wipe
- brush
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: sits in the pad_bristle family (blk_tapered_rooted_hair_bristle_array,
  blk_long_span_bridged_brush_tuft, blk_artificial_bristle_contact_whisker) and partly
  restates it, so the new content is only the combination of tufts with a crushing
  tooth face and the claim that tuft number and spacing are a fixed property of a
  gripping surface; the curator should treat this as a merge candidate with pad_bristle
  unless the cloth-holding pairing with card 1 is wanted as its own brick. The slip-sensing
  reading of the hairs is my inference from ''tactile'', not a source claim. Class
  (d) needs FDM evidence and this seed has none: no printing literature in the hits,
  so fdm_evidence stays empty honestly. bio_scale_mm is carapace length as reported
  by Wickins 1986; no setal dimension is given. print_scale_mm is the tuft field within
  the 40 to 80 mm clamp face of card 1.'
provenance:
  query: lobster crusher pincer claw morphology
  seed: m024
  source: s2
  worker: m024
  batch: 3
---

# Crusher chela tactile hair tufts

Organism: Homarus americanus (American lobster), tufts of tactile hairs on the cheliped cuticle of the crushing face.

Structure. The crushing face carries discrete tufts of tactile hairs set among the teeth; a regenerated crusher reproduces the number and the distribution of those tufts point for point alongside the dentition, so the tufts are a fixed part of the crushing surface, not stray setae.

Function. The hairs report contact and movement of whatever is held between the toothed faces while the closer works, and they stand proud of the hard tooth rows. On a cloth-holding brick the same tufts lift and catch the nap of a microfibre cloth between the ribs.

Mechanism. Each tuft is a small cluster of hairs flexing over only their own short length, so they bend when the held surface slides past them and recover when it stops. Because the tufts are distributed across the face, sliding in any direction deflects some tufts before the object moves far. Between printed ribs the hairs give a second, much softer engagement stage: the cloth fibres catch on the tufts at low normal force, which raises the shear resistance of the contact before the ribs seat.

Scale: organism 11 to 92 mm; proposed brick 5 to 15 mm.

References:
- The regeneration of two »crusher-claws« following the amputation of the normal asymmetrical chelæ of the lobster (homarus americanus) (1906), doi:10.1007/bf02161860
- Claw asymmetry in lobsters: case study in developmental neuroethology. (1992), doi:10.1002/neu.480231006

Notes. Overlap: sits in the pad_bristle family (blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft, blk_artificial_bristle_contact_whisker) and partly restates it, so the new content is only the combination of tufts with a crushing tooth face and the claim that tuft number and spacing are a fixed property of a gripping surface; the curator should treat this as a merge candidate with pad_bristle unless the cloth-holding pairing with card 1 is wanted as its own brick. The slip-sensing reading of the hairs is my inference from 'tactile', not a source claim. Class (d) needs FDM evidence and this seed has none: no printing literature in the hits, so fdm_evidence stays empty honestly. bio_scale_mm is carapace length as reported by Wickins 1986; no setal dimension is given. print_scale_mm is the tuft field within the 40 to 80 mm clamp face of card 1.
