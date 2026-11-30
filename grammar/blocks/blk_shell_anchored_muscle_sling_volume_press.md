---
id: blk_shell_anchored_muscle_sling_volume_press
name: Shell-anchored muscle sling volume press
organism: 'Testudines (Emys orbicularis and Emydura subglobosa as figured; Sphenodon
  punctatus as the lepidosaur comparison); body part: M. transversus thoracis/abdominis,
  M. obliquus abdominis and their ventral tendinous aponeurosis'
structure: 'Two paired sling sheets wrap the body cavity: the transverse group, whose
  cranial and caudal bellies start on the inner face of the cranial dorsal ribs and
  on the caudal shell and merge ventrally into one wide tendinous aponeurosis, and
  a cup-shaped oblique sheet stretched between the hindlimbs and the bridge of the
  shell.'
function: 'With the ribs locked in a shell, these muscles do the breathing: the sling
  presses the ventrally situated viscera up against the dorsally situated lungs to
  expire, and the oblique sheet flattens to pull sling and peritoneum caudoventrally
  and inspire.'
mechanism: The shell is a fixed reaction frame, the viscera an incompressible filler,
  and the tendon-anchored sling a tension net whose pull redistributes that filler
  inside a closed volume. Anchoring is by collagen-fibre insertion into shell bone
  (Sharpey's fibres), so a point pull becomes a line load along the shell. The broadened
  ribs do only the stabilising and the muscles do only the ventilating — one job each,
  which is why the sling can work at all.
bio_scale_mm:
- 100.0
- 200.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- hydraulic
- passive
parameters:
- name: anchor rib of the cranial sling belly
  min: 2
  max: 3
  unit: rib index
  note: M. transversus thoracis arises from the ventral side of dorsal ribs two and
    three (source)
- name: anchor rib range of the caudal sling belly
  min: 5
  max: 8
  unit: rib index
  note: M. transversus abdominis arises from dorsal ribs five to eight (source)
- name: broadened rib pairs in the trunk
  min: 9
  max: 9
  unit: count
  note: nine pairs in both stem turtles studied (source); use as the number of anchor
    points around a segment
- name: sling wrap angle around the core
  min: 180
  max: 360
  unit: deg
  note: '''largely embraces the coelomic cavity'' (source), i.e. from half-wrap to
    full net'
- name: aponeurosis width / belly width
  min: 0.5
  max: 2
  unit: ratio
  note: the two bellies merge into one ventral sheet spanning the whole width of the
    peritoneum; ratio is my print estimate
- name: fibre-insertion (Sharpey) anchor density
  min: null
  max: null
  unit: per mm
  note: the source shows collagen-fibre insertion into the rib/shell bone but gives
    no spacing
- name: working volume of the enclosed filler
  min: 20
  max: 200
  unit: cm3
  note: print estimate for a 40-100 mm rigid segment packed with foam or a TPU bladder
references:
- doi: 10.1038/ncomms6211
  arxiv: null
  title: Origin of the unique ventilatory apparatus of turtles
  year: 2014
  resolved: true
tags:
- grasp
- wrap
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'Read in full text; the rib-index origins, nine rib pairs and the 192 mm snout-vent
  length of the Sphenodon specimen are real source values, which makes this the best-parameterised
  card of the seed. Overlap: blk_pressurized_thin_shell_incompressible_core and blk_anemone_sphincter_volume_trap_lock
  already own ''volume change of an incompressible core''; blk_adductor_aponeurosis_band_keeper
  owns the aponeurosis-as-keeper. The new brick is the SHELL-ANCHORED SLING — a tension
  net anchored at distributed points on the inside of a rigid segment and cinched
  by one tendon, which grips or releases whatever is packed inside the segment (cleaning
  media, a sponge, an instrument) without any cavity-side hardware, and stiffens the
  whole segment once cinched. That is a cloth-and-sponge-holding mechanism grounded
  in reptile ventilation rather than in the usual granular-jamming literature. bio_scale_mm
  from the 2 cm photo scale bars on the turtle trunk and the 192 mm snout-vent specimen;
  print_scale_mm chosen so the sling lines one segment of a 5-150 mm gripper. No print
  evidence of any process in this seed; the actuation list extrapolates a tendon-cinched
  or hydraulically inflated version from a muscular sling.'
provenance:
  query: turtle shell scute suture flexibility
  seed: b032
  source: openalex
  worker: b032
  batch: 3
---

# Shell-anchored muscle sling volume press

Organism: Testudines (Emys orbicularis and Emydura subglobosa as figured; Sphenodon punctatus as the lepidosaur comparison); body part: M. transversus thoracis/abdominis, M. obliquus abdominis and their ventral tendinous aponeurosis.

Structure. Two paired sling sheets wrap the body cavity: the transverse group, whose cranial and caudal bellies start on the inner face of the cranial dorsal ribs and on the caudal shell and merge ventrally into one wide tendinous aponeurosis, and a cup-shaped oblique sheet stretched between the hindlimbs and the bridge of the shell.

Function. With the ribs locked in a shell, these muscles do the breathing: the sling presses the ventrally situated viscera up against the dorsally situated lungs to expire, and the oblique sheet flattens to pull sling and peritoneum caudoventrally and inspire.

Mechanism. The shell is a fixed reaction frame, the viscera an incompressible filler, and the tendon-anchored sling a tension net whose pull redistributes that filler inside a closed volume. Anchoring is by collagen-fibre insertion into shell bone (Sharpey's fibres), so a point pull becomes a line load along the shell. The broadened ribs do only the stabilising and the muscles do only the ventilating — one job each, which is why the sling can work at all.

Scale: organism 100 to 200 mm; proposed brick 40 to 100 mm.

References:
- Origin of the unique ventilatory apparatus of turtles (2014), doi:10.1038/ncomms6211

Notes. Read in full text; the rib-index origins, nine rib pairs and the 192 mm snout-vent length of the Sphenodon specimen are real source values, which makes this the best-parameterised card of the seed. Overlap: blk_pressurized_thin_shell_incompressible_core and blk_anemone_sphincter_volume_trap_lock already own 'volume change of an incompressible core'; blk_adductor_aponeurosis_band_keeper owns the aponeurosis-as-keeper. The new brick is the SHELL-ANCHORED SLING — a tension net anchored at distributed points on the inside of a rigid segment and cinched by one tendon, which grips or releases whatever is packed inside the segment (cleaning media, a sponge, an instrument) without any cavity-side hardware, and stiffens the whole segment once cinched. That is a cloth-and-sponge-holding mechanism grounded in reptile ventilation rather than in the usual granular-jamming literature. bio_scale_mm from the 2 cm photo scale bars on the turtle trunk and the 192 mm snout-vent specimen; print_scale_mm chosen so the sling lines one segment of a 5-150 mm gripper. No print evidence of any process in this seed; the actuation list extrapolates a tendon-cinched or hydraulically inflated version from a muscular sling.
