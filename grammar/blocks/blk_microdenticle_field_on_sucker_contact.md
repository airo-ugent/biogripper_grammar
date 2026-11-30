---
id: blk_microdenticle_field_on_sucker_contact
name: Microdenticle field on sucker contact rim
organism: Octopoda sucker cuticle lining; replicated on an artificial octopus sucker
  (AOS-sm)
structure: The external surface of the infundibulum carries a chitinous lining patterned
  with radial grooves and ridges; the ridges resolve into mammilliform bodies built
  from micrometre-scale elementary units, the denticles. The artificial counterpart
  is a soft sucker cup whose contact interface bears an array of soft microscale denticles,
  assembled onto an octopus-arm-inspired soft actuator.
function: Buys grip where a smooth commercial cup cannot seal - on rough, curved,
  irregular and soft surfaces, dry and underwater - and lets the same element detach
  controllably instead of peeling unpredictably.
mechanism: A rigid or smooth rim bridges surface asperities and leaks, so nothing
  is ever sealed; short compliant denticles collapse one by one until only their tops
  touch, which locally multiplies the real contact area and the friction at the rim
  and lets the seal line find its own height on a curved or pitted surface. The grooves
  and denticle valleys also form a connected water-filled network that transmits the
  reduced pressure of the cavity out to that seal line, so the same texture that makes
  friction also distributes suction, and pressure is not needed anywhere except in
  the enclosed core. The published version reports conformal attachment on curved,
  soft and highly rough objects in air and submerged, and grasping of polyhedrons,
  rough objects and slippery biological samples.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Artificial octopus sucker with soft microscale denticles formed at the contact interface
  by imprinting the elastomeric surface, mould/imprint process not stated as filament
  - Hwang 2022
- Soft sensorised suction cups inspired by Octopus vulgaris suckers made by direct
  casting of materials of different stiffness, with four strain sensors set at 90
  degrees around the rim - Shahabi 2023
actuation:
- passive
- host_jaw
- pneumatic
parameters:
- name: denticle (printed asperity) height
  min: 0.3
  max: 0.8
  unit: mm
  note: biological denticles are micrometre-scale; this is the coarse FDM stand-in,
    at least one nozzle diameter so they survive handling
- name: denticle tip diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: proposal; must exceed the nozzle diameter or the tips print away
- name: denticle pitch
  min: 0.8
  max: 2.5
  unit: mm
  note: proposal; set by the asperity spacing of the surfaces to be gripped, not by
    the biology
- name: rim annulus width carrying the texture
  min: 2
  max: 8
  unit: mm
  note: the biological functional unit is the folded rim ring around the infundibulum;
    proposal for a 20-40 mm pad
- name: radial groove width
  min: 0.4
  max: 1.5
  unit: mm
  note: radial grooves alternate with ridges in the lining; sized to print as grooves
    rather than as ridges
- name: sucker disc outer diameter
  min: 20
  max: 40
  unit: mm
  note: bio disc 10-20 mm (Tramacere); scaled up for a cobot fingertip
- name: substrate roughness tolerated
  min: 5
  max: 200
  unit: um
  note: the claim is qualitative - 'diverse morphologies, high roughness' - this band
    is my proposal for what to test, not a reported figure
references:
- doi: 10.1002/advs.202202978
  arxiv: null
  title: Soft Microdenticles on Artificial Octopus Sucker Enable Extraordinary Adaptability
    and Wet Adhesion on Diverse Nonflat Surfaces
  year: 2022
  resolved: true
- doi: 10.1371/journal.pone.0065074
  arxiv: null
  title: The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers
  year: 2013
  resolved: true
- doi: 10.1002/aisy.202200201
  arxiv: null
  title: Octopus-Inspired Suction Cups with Embedded Strain Sensors for Object Recognition
  year: 2023
  resolved: true
- doi: 10.3390/biomimetics8010085
  arxiv: null
  title: 'Advanced Bionic Attachment Equipment Inspired by the Attachment Performance
    of Aquatic Organisms: A Review'
  year: 2023
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: closest to blk_octopus_sucker_soft_wrinkle_wet_pad and blk_octopus_sucker_wet_adhesion_dome_array,
  and shares a form language with the pad_microspine brick family (blk_hinged_microspine_array_in_soft_pad)
  and with the mushroom-array cards. The distinct content is (a) texture on the RIM,
  as the sealing element, rather than over the whole face, and (b) the explicit claim
  that grooves and denticle valleys conduct sub-ambient pressure to the seal line
  - which is what makes it work on roughness. NO FDM EVIDENCE for this class: the
  artificial sucker is imprinted, and the sensorised one is cast, so both sit in other_print_evidence.
  Honest limits: at 0.4 mm the printed asperities are 1000x coarser than a real denticle,
  so the brick reproduces the mechanism only in its coarse form (local contact multiplication
  and drainage), not wetting-limited true micro-contact; a resin or micro-stamped
  insert over an FDM body is the better route if fine texture matters. Shahabi 2023
  is cited because its rim-mounted sensors read contact state and stiffness in air
  and underwater, i.e. it also treats the rim as the working zone - it is a fabrication
  and sensing reference, not an FDM one.'
provenance:
  query: octopus sucker rim friction attachment rough
  seed: g034
  source: openalex
  worker: g034
  batch: 3
---

# Microdenticle field on sucker contact rim

Organism: Octopoda sucker cuticle lining; replicated on an artificial octopus sucker (AOS-sm).

Structure. The external surface of the infundibulum carries a chitinous lining patterned with radial grooves and ridges; the ridges resolve into mammilliform bodies built from micrometre-scale elementary units, the denticles. The artificial counterpart is a soft sucker cup whose contact interface bears an array of soft microscale denticles, assembled onto an octopus-arm-inspired soft actuator.

Function. Buys grip where a smooth commercial cup cannot seal - on rough, curved, irregular and soft surfaces, dry and underwater - and lets the same element detach controllably instead of peeling unpredictably.

Mechanism. A rigid or smooth rim bridges surface asperities and leaks, so nothing is ever sealed; short compliant denticles collapse one by one until only their tops touch, which locally multiplies the real contact area and the friction at the rim and lets the seal line find its own height on a curved or pitted surface. The grooves and denticle valleys also form a connected water-filled network that transmits the reduced pressure of the cavity out to that seal line, so the same texture that makes friction also distributes suction, and pressure is not needed anywhere except in the enclosed core. The published version reports conformal attachment on curved, soft and highly rough objects in air and submerged, and grasping of polyhedrons, rough objects and slippery biological samples.

Scale: organism 10 to 20 mm; proposed brick 20 to 40 mm.

Other print evidence (not FDM):
- Artificial octopus sucker with soft microscale denticles formed at the contact interface by imprinting the elastomeric surface, mould/imprint process not stated as filament - Hwang 2022
- Soft sensorised suction cups inspired by Octopus vulgaris suckers made by direct casting of materials of different stiffness, with four strain sensors set at 90 degrees around the rim - Shahabi 2023

References:
- Soft Microdenticles on Artificial Octopus Sucker Enable Extraordinary Adaptability and Wet Adhesion on Diverse Nonflat Surfaces (2022), doi:10.1002/advs.202202978
- The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers (2013), doi:10.1371/journal.pone.0065074
- Octopus-Inspired Suction Cups with Embedded Strain Sensors for Object Recognition (2023), doi:10.1002/aisy.202200201
- Advanced Bionic Attachment Equipment Inspired by the Attachment Performance of Aquatic Organisms: A Review (2023), doi:10.3390/biomimetics8010085

Notes. OVERLAP: closest to blk_octopus_sucker_soft_wrinkle_wet_pad and blk_octopus_sucker_wet_adhesion_dome_array, and shares a form language with the pad_microspine brick family (blk_hinged_microspine_array_in_soft_pad) and with the mushroom-array cards. The distinct content is (a) texture on the RIM, as the sealing element, rather than over the whole face, and (b) the explicit claim that grooves and denticle valleys conduct sub-ambient pressure to the seal line - which is what makes it work on roughness. NO FDM EVIDENCE for this class: the artificial sucker is imprinted, and the sensorised one is cast, so both sit in other_print_evidence. Honest limits: at 0.4 mm the printed asperities are 1000x coarser than a real denticle, so the brick reproduces the mechanism only in its coarse form (local contact multiplication and drainage), not wetting-limited true micro-contact; a resin or micro-stamped insert over an FDM body is the better route if fine texture matters. Shahabi 2023 is cited because its rim-mounted sensors read contact state and stiffness in air and underwater, i.e. it also treats the rim as the working zone - it is a fabrication and sensing reference, not an FDM one.
