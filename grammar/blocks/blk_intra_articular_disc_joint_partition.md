---
id: blk_intra_articular_disc_joint_partition
name: Intra-articular disc joint partition
organism: Papio anubis and Cebidae (quadrupedal primate wrist)
structure: A soft fibrocartilaginous disc inside one of the two carpal joint lines,
  splitting it into compartments, working alongside a bony process that projects into
  the notch of the bone across that joint.
function: 'It buys stability where the animal needs it: the partition across the proximal
  joint leaves the ulnar half less mobile and more braced than in cercopithecoids,
  and in the baboon the disc is one of two structures credited with limiting antebrachiocarpal
  extension.'
mechanism: Partitioning a joint line makes its two halves behave differently, so one
  side hinges while the other is braced, inside the same envelope and with no extra
  link count. The disc doubles as a soft end-stop, so terminal travel is taken up
  by the insert compressing rather than by bone striking bone. Both claims are qualitative
  in this source, which measures angles on cadaver radiographs and attributes the
  pattern to morphology.
bio_scale_mm:
- 8.0
- 18.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: joint_partitions
  min: 1
  max: 2
  unit: compartments
  note: one joint line split into compartments that move differently
- name: braced_side_fraction
  min: 0.25
  max: 0.5
  unit: fraction of joint width
  note: the ulnar side is the braced, less mobile one; the fraction is my proposal,
    the source is qualitative
- name: insert_thickness_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: proposal for a printed TPU disc; no thickness reported
- name: terminal_extension_reduction
  min: null
  max: null
  unit: '%'
  note: limited antebrachiocarpal extension is reported for the baboon with no number
    given
- name: insert_durometer
  min: null
  max: null
  unit: Shore A
  note: not reported by any hit; our default TPU 95A is the print candidate
references:
- doi: 10.1111/j.1469-7580.2011.01448.x
  arxiv: null
  title: 'Carpal kinematics in quadrupedal monkeys: towards a better understanding
    of wrist morphology and function'
  year: 2011
  resolved: true
tags:
- conform
- lock
- wipe
confidence: 0.65
status: verified
restricted: false
notes: 'Kept separate from the midcarpal-dominant card although both rest on Daver
  2011: that card is about where the arc goes, this one is a part - a soft insert
  that can drop into the existing wrist or dxl_wrist brick without touching its links.
  Its value for the task set is a braced side and a soft end-stop in the same envelope,
  which is what keeps a pad from clattering when a wiping stroke reverses at the edge
  of a concave bowl (S2) or an inside corner (S4). Overlap: intervertebral already
  does a hard boss-and-recess stop; this is its compliant counterpart and could pair
  with it (hard limit plus soft take-up), and the compression take-up also reads as
  a fixed alternative to jamming_string. Evidence: nothing printed in this seed, so
  both lists are empty; the mechanical argument is that a 1-3 mm TPU disc with a rim,
  printed as one part and captured in a groove between two PETG links, is routine
  FDM, and the notch stop rib prints in the same body as its link. Doubt to carry:
  n = 1 for the baboon specimen and the stability/limiting role is an attribution,
  not a measured stiffness, so the partition''s effect should be read off a coupon
  rather than assumed; and the homologous human structure (the triangular fibrocartilage)
  is my own inference and is deliberately not stated as a source claim. Scales: no
  millimetres in the source; both arrays are my estimates for the joint the insert
  sits in.'
provenance:
  query: human wrist carpal kinematics
  seed: s147
  source: openalex
  worker: s147
  batch: 1
---

# Intra-articular disc joint partition

Organism: Papio anubis and Cebidae (quadrupedal primate wrist).

Structure. A soft fibrocartilaginous disc inside one of the two carpal joint lines, splitting it into compartments, working alongside a bony process that projects into the notch of the bone across that joint.

Function. It buys stability where the animal needs it: the partition across the proximal joint leaves the ulnar half less mobile and more braced than in cercopithecoids, and in the baboon the disc is one of two structures credited with limiting antebrachiocarpal extension.

Mechanism. Partitioning a joint line makes its two halves behave differently, so one side hinges while the other is braced, inside the same envelope and with no extra link count. The disc doubles as a soft end-stop, so terminal travel is taken up by the insert compressing rather than by bone striking bone. Both claims are qualitative in this source, which measures angles on cadaver radiographs and attributes the pattern to morphology.

Scale: organism 8 to 18 mm; proposed brick 40 to 90 mm.

References:
- Carpal kinematics in quadrupedal monkeys: towards a better understanding of wrist morphology and function (2011), doi:10.1111/j.1469-7580.2011.01448.x

Notes. Kept separate from the midcarpal-dominant card although both rest on Daver 2011: that card is about where the arc goes, this one is a part - a soft insert that can drop into the existing wrist or dxl_wrist brick without touching its links. Its value for the task set is a braced side and a soft end-stop in the same envelope, which is what keeps a pad from clattering when a wiping stroke reverses at the edge of a concave bowl (S2) or an inside corner (S4). Overlap: intervertebral already does a hard boss-and-recess stop; this is its compliant counterpart and could pair with it (hard limit plus soft take-up), and the compression take-up also reads as a fixed alternative to jamming_string. Evidence: nothing printed in this seed, so both lists are empty; the mechanical argument is that a 1-3 mm TPU disc with a rim, printed as one part and captured in a groove between two PETG links, is routine FDM, and the notch stop rib prints in the same body as its link. Doubt to carry: n = 1 for the baboon specimen and the stability/limiting role is an attribution, not a measured stiffness, so the partition's effect should be read off a coupon rather than assumed; and the homologous human structure (the triangular fibrocartilage) is my own inference and is deliberately not stated as a source claim. Scales: no millimetres in the source; both arrays are my estimates for the joint the insert sits in.
