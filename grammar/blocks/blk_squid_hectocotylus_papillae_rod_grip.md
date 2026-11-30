---
id: blk_squid_hectocotylus_papillae_rod_grip
name: Squid hectocotylus papillae rod grip
organism: Euprymna morsei and Loligo forbesii (squid), hectocotylized arm with sucker
  pedicels swollen into fleshy papillae
structure: On the male's modified arm the stalks that carry the suckers are enlarged,
  elongated and swollen into fleshy papillae, in Loligo forbesii graded so they shrink
  toward the tip, giving a brush of soft tapering posts instead of a flat sucker face.
function: Grasps a batch of spermatophores and presses them against the female during
  mating, holding a bundle of slender soft rods without the hooking and scratching
  that ordinary sucker teeth cause.
mechanism: Compliant posts of graded length bend around a bundle and press it radially,
  so contact area and friction grow with the bundle diameter and the grip self-adjusts
  to how many rods are inside. Nothing seals and nothing punctures, which is why the
  same animals pair this organ with blunt or absent teeth.
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: post_length_mm
  min: 4
  max: 20
  unit: mm
  note: graded distally in the biology; a pocket of posts, not a uniform field
- name: post_diam_mm
  min: 1
  max: 3
  unit: mm
  note: proposed from printable TPU post aspect ratio
- name: post_pitch_mm
  min: 2
  max: 5
  unit: mm
  note: proposed; source gives no spacing
- name: post_taper_deg
  min: 5
  max: 20
  unit: deg
  note: swollen base, drawn-out tip
- name: row_count
  min: 2
  max: 6
  unit: count
  note: rows around the pocket that set the bundle diameter it can hold
- name: pocket_depth_mm
  min: 5
  max: 20
  unit: mm
  note: insertion depth of a swab, brush handle or instrument rod
- name: length_grade_ratio
  min: 0.5
  max: 1.0
  unit: ratio
  note: distal over proximal post length, from the decreasing size noted for Loligo
    forbesii
references:
- doi: 10.15298/invertzool.21.1.02
  arxiv: null
  title: The shape of sucker ring teeth in the hectocotylized part of kisslip cuttlefish
    (Sepia lycidas)
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Weakest evidence base of the set: the papillae appear only as comparative
  background in Omura 2024''s introduction (which cites Raid et al. 2005 and Okutani
  2010, neither read here), with no dimensions, no mechanics and no print. Carded
  anyway because it is a distinct holding mode, a graded post pocket for carrying
  cleaning media and instrument rods, that the other sucker cards do not cover and
  that the gripper brief explicitly asks for. bio_scale_mm 1-5 mm is an anchor of
  convenience: the same paper measures hectocotylus suckers at 1.45 +/- 0.29 and arm
  suckers at 2.30 +/- 0.36 (mean +/- SE), and the papillae are modified sucker pedicels
  of comparable or smaller size; the source states no sizes for Euprymna or Loligo.
  Overlap: pad_bristle (TPU bristle and post arrays) and pad_core (buckling-gated
  printed TPU post array) already cover a post field mechanically; this card''s contribution
  is the graded post length plus an enclosing pocket shape for a rod bundle, and a
  named mollusc organ rather than an insect comb.'
provenance:
  query: octopus sucker teeth gripper
  seed: c020
  source: openalex
  worker: c020
  batch: 4
---

# Squid hectocotylus papillae rod grip

Organism: Euprymna morsei and Loligo forbesii (squid), hectocotylized arm with sucker pedicels swollen into fleshy papillae.

Structure. On the male's modified arm the stalks that carry the suckers are enlarged, elongated and swollen into fleshy papillae, in Loligo forbesii graded so they shrink toward the tip, giving a brush of soft tapering posts instead of a flat sucker face.

Function. Grasps a batch of spermatophores and presses them against the female during mating, holding a bundle of slender soft rods without the hooking and scratching that ordinary sucker teeth cause.

Mechanism. Compliant posts of graded length bend around a bundle and press it radially, so contact area and friction grow with the bundle diameter and the grip self-adjusts to how many rods are inside. Nothing seals and nothing punctures, which is why the same animals pair this organ with blunt or absent teeth.

Scale: organism 1 to 5 mm; proposed brick 20 to 45 mm.

References:
- The shape of sucker ring teeth in the hectocotylized part of kisslip cuttlefish (Sepia lycidas) (2024), doi:10.15298/invertzool.21.1.02

Notes. Weakest evidence base of the set: the papillae appear only as comparative background in Omura 2024's introduction (which cites Raid et al. 2005 and Okutani 2010, neither read here), with no dimensions, no mechanics and no print. Carded anyway because it is a distinct holding mode, a graded post pocket for carrying cleaning media and instrument rods, that the other sucker cards do not cover and that the gripper brief explicitly asks for. bio_scale_mm 1-5 mm is an anchor of convenience: the same paper measures hectocotylus suckers at 1.45 +/- 0.29 and arm suckers at 2.30 +/- 0.36 (mean +/- SE), and the papillae are modified sucker pedicels of comparable or smaller size; the source states no sizes for Euprymna or Loligo. Overlap: pad_bristle (TPU bristle and post arrays) and pad_core (buckling-gated printed TPU post array) already cover a post field mechanically; this card's contribution is the graded post length plus an enclosing pocket shape for a rod bundle, and a named mollusc organ rather than an insect comb.
