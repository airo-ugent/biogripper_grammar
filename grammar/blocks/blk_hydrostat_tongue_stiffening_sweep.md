---
id: blk_hydrostat_tongue_stiffening_sweep
name: Hydrostat tongue stiffening sweep
organism: Felis catus (domestic cat)
structure: 'The tongue is a muscular hydrostat with no rigid skeleton: a soft, largely
  incompressible tissue body whose distal region is studded with much stiffer keratin
  spines anchored in flexible bases.'
function: It lets the same organ be narrow and compliant enough to insert into a coat,
  then become a stiff enough beam to drive its spines through the fur and release
  the hair on a curled retraction.
mechanism: The cat first extends the tongue, then expands it laterally and stiffens
  the tissue before the sweep; during that expansion the spines rotate until they
  stand perpendicular to the surface, raising their contact area with the fur. Stiffness
  comes from hydrostatic incompressibility plus tissue preload rather than from any
  rigid element, so the beam bends elastically over the skin it presses on at about
  0.13 N. The GPa-versus-kPa spine/substrate pairing means the array conforms locally
  while each spine still carries a raking load.
bio_scale_mm:
- 43.0
- 83.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence:
- No printed hydrostat-tongue version in the read sources; the TIGR brush (Noel &
  Hu 2018) does reproduce the laminate half of it - 3D-printed stiff spines embedded
  in a compliant silicone substrate (process not stated)
actuation:
- passive
- host_jaw
- hydraulic
- pneumatic
parameters:
- name: working stroke length
  min: 43
  max: 83
  unit: mm
  note: reported tongue travel per groom as 63 +/- 20 mm (domestic cat)
- name: sweep speed
  min: 20
  max: 300
  unit: mm/s
  note: automated grooming machine range; cat itself at 220 +/- 9 mm/s
- name: stroke frequency
  min: 0.8
  max: 2.0
  unit: Hz
  note: 1.4 +/- 0.6 licks per second
- name: sweep normal force
  min: 0.13
  max: 0.13
  unit: N
  note: reported as 0.13 +/- 0.13 N, i.e. a low and forgiving preload
- name: spine erection angle
  min: 0
  max: 90
  unit: deg
  note: spines rotate toward perpendicular to the tongue surface during lateral expansion
    and stiffening
- name: stiffness ratio spine to substrate
  min: 130000
  max: 360000
  unit: ratio
  note: 1.66-1.94 GPa spine over 9.1 +/- 3.7 kPa tissue; the number a dual-material
    or dual-durometer print must span
- name: release robustness
  min: 50
  max: 60
  unit: percent
  note: fraction of the wetted volume released across the full 30-fold speed range,
    i.e. the stroke does not need precise control
references:
- doi: 10.1073/pnas.1809544115
  arxiv: null
  title: Cats use hollow papillae to wick saliva into fur
  year: 2018
  resolved: true
tags:
- stiffen
- brush
- wipe
- scrape
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Deliberately split from the cavo-papillae card: that one is a tip/bristle
  mechanism, this one is the stiffness-switching and spine-erection mechanism, which
  is its own batch class. Overlaps with jamming_string (beaded-string jamming joint)
  and log_spiral as a variable-stiffness finger/segment route, but the physical basis
  here is hydrostatic incompressibility of a soft body rather than granular or layer
  jamming, so the printed analogue is a TPU segment with an internal fluid chamber
  plus a bristled skin. bio_scale_mm is the reported 63 +/- 20 mm grooming stroke
  (the source gives no absolute tongue length in the fetched text); print_scale_mm
  [50, 90] is a finger-length segment proposal for a cobot gripper. Actuation: the
  sources only ever moved the tongue passively (an automated grooming machine pulled
  an excised tongue through fur at 20-300 mm/s, i.e. host-driven), so hydraulic and
  pneumatic are my extrapolation from the hydrostat mechanism and not a reported robotic
  drive. Confidence 0.5: the stiff-spine-on-soft-backing laminate prints fine in two
  materials, but a monolithic FDM brick cannot span a 10^5 modulus ratio nor switch
  stiffness as cleanly as a jammed or pneumatic hydrostat, and the 90-degree spine
  erection needs a hinge that will fatigue. No embedded instructions found; note again
  the fetched text is truncated before the authors'' own mimic-design section.'
provenance:
  query: cat tongue papillae grooming 3D printed
  seed: s066
  source: s2
  worker: s066
  batch: 1
---

# Hydrostat tongue stiffening sweep

Organism: Felis catus (domestic cat).

Structure. The tongue is a muscular hydrostat with no rigid skeleton: a soft, largely incompressible tissue body whose distal region is studded with much stiffer keratin spines anchored in flexible bases.

Function. It lets the same organ be narrow and compliant enough to insert into a coat, then become a stiff enough beam to drive its spines through the fur and release the hair on a curled retraction.

Mechanism. The cat first extends the tongue, then expands it laterally and stiffens the tissue before the sweep; during that expansion the spines rotate until they stand perpendicular to the surface, raising their contact area with the fur. Stiffness comes from hydrostatic incompressibility plus tissue preload rather than from any rigid element, so the beam bends elastically over the skin it presses on at about 0.13 N. The GPa-versus-kPa spine/substrate pairing means the array conforms locally while each spine still carries a raking load.

Scale: organism 43 to 83 mm; proposed brick 50 to 90 mm.

Other print evidence (not FDM):
- No printed hydrostat-tongue version in the read sources; the TIGR brush (Noel & Hu 2018) does reproduce the laminate half of it - 3D-printed stiff spines embedded in a compliant silicone substrate (process not stated)

References:
- Cats use hollow papillae to wick saliva into fur (2018), doi:10.1073/pnas.1809544115

Notes. Deliberately split from the cavo-papillae card: that one is a tip/bristle mechanism, this one is the stiffness-switching and spine-erection mechanism, which is its own batch class. Overlaps with jamming_string (beaded-string jamming joint) and log_spiral as a variable-stiffness finger/segment route, but the physical basis here is hydrostatic incompressibility of a soft body rather than granular or layer jamming, so the printed analogue is a TPU segment with an internal fluid chamber plus a bristled skin. bio_scale_mm is the reported 63 +/- 20 mm grooming stroke (the source gives no absolute tongue length in the fetched text); print_scale_mm [50, 90] is a finger-length segment proposal for a cobot gripper. Actuation: the sources only ever moved the tongue passively (an automated grooming machine pulled an excised tongue through fur at 20-300 mm/s, i.e. host-driven), so hydraulic and pneumatic are my extrapolation from the hydrostat mechanism and not a reported robotic drive. Confidence 0.5: the stiff-spine-on-soft-backing laminate prints fine in two materials, but a monolithic FDM brick cannot span a 10^5 modulus ratio nor switch stiffness as cleanly as a jammed or pneumatic hydrostat, and the 90-degree spine erection needs a hinge that will fatigue. No embedded instructions found; note again the fetched text is truncated before the authors' own mimic-design section.
