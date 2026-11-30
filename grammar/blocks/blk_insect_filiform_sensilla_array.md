---
id: blk_insect_filiform_sensilla_array
name: Insect filiform sensilla array
organism: Blatta orientalis (oriental cockroach) cercus; insect body-wall trichoid
  sensilla
structure: Each sense hair is a slender bristle set in its own flexible socket membrane
  with a receptor cell at its base, and hundreds of these units tile a small patch
  of cuticle into a dense field.
function: Reports contact and flow separately at many points of the body surface,
  so the animal maps what touches it, detects slip on the substrate and triggers escape
  or grooming reflexes.
mechanism: The socket gives every hair an independent, very low stiffness pivot, so
  the field follows an irregular shape without one element loading its neighbour.
  Because each element has its own readout, the array returns a height or deflection
  map instead of a single mean force. Element redundancy means broken or unloaded
  hairs cost resolution rather than function.
bio_scale_mm:
- 3.0
- 10.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Pin-and-holder array 3D-printed in PPA-CF and PLA with a spring and pressure sensor
  above every pin, so each element reports its own height (Nagaoka 2026; prototype
  described in Kato 2026); print process not named
actuation:
- passive
- host_jaw
- servo
parameters:
- name: sensing elements per pad
  min: 21
  max: 66
  unit: count
  note: 21 pins in the Kato prototype, 66 in Nagaoka's denser unit
- name: element pitch
  min: 5
  max: 8
  unit: mm
  note: inferred lower bound from the 5 mm compression-spring bore; the papers' pitch
    figures were lost in text extraction
- name: element stroke readout
  min: 5
  max: 20
  unit: mm
  note: Kato calibrated resistance against pin height on 20 mm tall convex and concave
    test shapes
- name: per element contact force
  min: 0
  max: 5
  unit: N
  note: modelled per-pin normal force range
- name: pad footprint width
  min: 50
  max: 180
  unit: mm
  note: Nagaoka's unit is 180 mm wide; 50-100 mm fits a fingertip brick
- name: engaged elements
  min: 10
  max: 100
  unit: '%'
  note: fraction of elements that actually touch an irregular surface
references:
- doi: 10.1109/robio55434.2022.10011858
  arxiv: '2601.08143'
  title: A Pin-Array Structure for Gripping and Shape Recognition of Convex and Concave
    Terrain Profiles
  year: 2026
  resolved: true
- doi: null
  arxiv: '2603.16543'
  title: A Pin-Array Structured Climbing Robot for Stable Locomotion on Steep Rocky
    Terrain
  year: 2026
  resolved: true
tags:
- conform
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Adds a printed mechanism the library has no evidence for: a conforming pad
  in which every element is its own taxel. Overlaps pad_pocket (Hall taxel pocket,
  one sensing area per pad) - this card''s difference is per-element readout through
  a compliant bristle, and it overlaps pad_bristle on geometry but not function. PROVENANCE
  CAVEAT: neither paper mentions sensilla or any biology; the organism and the sensilla
  reading of the sensor array are my analogy, and bio_scale_mm (sensilla field on
  the cercus) is my estimate. Printable part is the compliant pin plus a spring behind
  it; the readout needs off-the-shelf sensors, which is the reason confidence is only
  0.5.'
provenance:
  query: pin array gripper
  seed: s062
  source: arxiv
  worker: s062
  batch: 1
---

# Insect filiform sensilla array

Organism: Blatta orientalis (oriental cockroach) cercus; insect body-wall trichoid sensilla.

Structure. Each sense hair is a slender bristle set in its own flexible socket membrane with a receptor cell at its base, and hundreds of these units tile a small patch of cuticle into a dense field.

Function. Reports contact and flow separately at many points of the body surface, so the animal maps what touches it, detects slip on the substrate and triggers escape or grooming reflexes.

Mechanism. The socket gives every hair an independent, very low stiffness pivot, so the field follows an irregular shape without one element loading its neighbour. Because each element has its own readout, the array returns a height or deflection map instead of a single mean force. Element redundancy means broken or unloaded hairs cost resolution rather than function.

Scale: organism 3 to 10 mm; proposed brick 50 to 100 mm.

Other print evidence (not FDM):
- Pin-and-holder array 3D-printed in PPA-CF and PLA with a spring and pressure sensor above every pin, so each element reports its own height (Nagaoka 2026; prototype described in Kato 2026); print process not named

References:
- A Pin-Array Structure for Gripping and Shape Recognition of Convex and Concave Terrain Profiles (2026), doi:10.1109/robio55434.2022.10011858
- A Pin-Array Structured Climbing Robot for Stable Locomotion on Steep Rocky Terrain (2026), arXiv:2603.16543

Notes. Adds a printed mechanism the library has no evidence for: a conforming pad in which every element is its own taxel. Overlaps pad_pocket (Hall taxel pocket, one sensing area per pad) - this card's difference is per-element readout through a compliant bristle, and it overlaps pad_bristle on geometry but not function. PROVENANCE CAVEAT: neither paper mentions sensilla or any biology; the organism and the sensilla reading of the sensor array are my analogy, and bio_scale_mm (sensilla field on the cercus) is my estimate. Printable part is the compliant pin plus a spring behind it; the readout needs off-the-shelf sensors, which is the reason confidence is only 0.5.
