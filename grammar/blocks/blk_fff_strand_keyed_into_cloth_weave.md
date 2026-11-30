---
id: blk_fff_strand_keyed_into_cloth_weave
name: FFF strand keyed into cloth weave
organism: 'None reported (engineered: fused filament printing of polymer directly
  onto textile; no organism named)'
structure: A piece of knitted or woven cloth laid flat on the printer bed with one
  or two continuous strands of extruded thermoplastic printed straight onto it. The
  hot strand is squashed into the gaps between yarns and solidifies there, giving
  a printed skin that is integral with the fabric.
function: In the source it bonds a triboelectric dielectric layer to a fabric electrode
  without adhesive and survives washing. For a gripper it is a route to fuse a microfibre
  wipe face onto a printed fingertip pad, or to print a carrying frame directly onto
  a cleaning cloth.
mechanism: 'Bonding is mechanical rather than chemical: the first-layer Z offset is
  set low (0.15 mm was optimal) so the nozzle presses the molten strand into the porous
  cloth and the polymer keys through the yarn interstices. Layer thickness, single
  versus double pass and nozzle temperature control how deep the strand penetrates
  and how much pile it captures. Like-on-like pairs bonded best (PP onto PP fabric,
  nylon onto nylon fabric) and TPU bonded to polyester at 230 degrees C.'
bio_scale_mm:
- 25.0
- 30.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- PP printed directly onto silver-metallised knitted polyamide-elastane conductive
  fabric; PP, TPU, PETG and nylon filaments on Sovol V01 and Ultimaker 2+ FFF printers
  plus a Mosaic Element HT for large areas, 0.40 mm nozzle, Babu 2025
- Polymer deposited directly onto 3D spacer fabrics on an entry-level FDM printer,
  TPU found better than PLA for fabric composites, Yu and Ke 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: first-layer Z offset below nominal
  min: 0.05
  max: 0.3
  unit: mm
  note: 0.15 mm optimal in Babu 2025; decides whether the strand keys into the weave
    or bridges over it
- name: printed layer thickness
  min: 0.1
  max: 0.35
  unit: mm
  note: range set in Cura by non-uniform scaling of a 30 mm square model
- name: number of printed passes
  min: 1
  max: 2
  unit: layers
  note: single-layer and double-layer configurations compared; no raft, brim or support
    needed
- name: nozzle diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: same nozzle for all prototypes
- name: fabric substrate thickness
  min: 0.55
  max: 0.55
  unit: mm
  note: knitted Shieldex conductive fabric; open porous weaves are what the strand
    can key through
- name: extrusion temperature, TPU on polyester
  min: 230
  max: 230
  unit: C
  note: temperature at which TPU gave good adhesion to polyester fabric
- name: printed patch side
  min: 25
  max: 60
  unit: mm
  note: 30 mm squares drawn for adhesion tests; devices cut to 25 mm x 25 mm (625
    mm2 active area)
references:
- doi: 10.1016/j.nanoen.2025.111218
  arxiv: null
  title: Direct 3D-printed triboactive polymer layers on stretchable conductive fabric
    for high-performance T-TENGs
  year: 2025
  resolved: true
- doi: 10.1108/ijcst-09-2024-0193
  arxiv: null
  title: Development and compressive performance study of 3D printing auxetic structure-Spacer
    fabric composites
  year: 2025
  resolved: true
tags:
- wipe
- clean
- conform
- lock
confidence: 0.85
status: verified
restricted: false
notes: 'No existing brick prints onto cloth: blk_printed_open_grid_pad_on_porous_fabric
  is a printed pad that grips a loose fabric object, and blk_fdm_printed_tpu_woven_fabric_skin
  prints a weave imitation rather than bonding to real cloth, so this is the missing
  integrated-wipe-media route. No organism, so bio_scale_mm is the source''s printed
  patch (25-30 mm), not a body part. Peel and tensile tests are specified against
  ISO 11339 and ISO 1421 but the numeric adhesion values fall past the 20,000-character
  cut of the extracted full text, so they are not quoted. FDM evidence is explicit
  (FFF, named filaments and printers).'
provenance:
  query: 3D printed hook array fabric attachment
  seed: p009
  source: s2
  worker: p009
  batch: 3
---

# FFF strand keyed into cloth weave

Organism: None reported (engineered: fused filament printing of polymer directly onto textile; no organism named).

Structure. A piece of knitted or woven cloth laid flat on the printer bed with one or two continuous strands of extruded thermoplastic printed straight onto it. The hot strand is squashed into the gaps between yarns and solidifies there, giving a printed skin that is integral with the fabric.

Function. In the source it bonds a triboelectric dielectric layer to a fabric electrode without adhesive and survives washing. For a gripper it is a route to fuse a microfibre wipe face onto a printed fingertip pad, or to print a carrying frame directly onto a cleaning cloth.

Mechanism. Bonding is mechanical rather than chemical: the first-layer Z offset is set low (0.15 mm was optimal) so the nozzle presses the molten strand into the porous cloth and the polymer keys through the yarn interstices. Layer thickness, single versus double pass and nozzle temperature control how deep the strand penetrates and how much pile it captures. Like-on-like pairs bonded best (PP onto PP fabric, nylon onto nylon fabric) and TPU bonded to polyester at 230 degrees C.

Scale: organism 25 to 30 mm; proposed brick 20 to 60 mm.

FDM evidence:
- PP printed directly onto silver-metallised knitted polyamide-elastane conductive fabric; PP, TPU, PETG and nylon filaments on Sovol V01 and Ultimaker 2+ FFF printers plus a Mosaic Element HT for large areas, 0.40 mm nozzle, Babu 2025
- Polymer deposited directly onto 3D spacer fabrics on an entry-level FDM printer, TPU found better than PLA for fabric composites, Yu and Ke 2025

References:
- Direct 3D-printed triboactive polymer layers on stretchable conductive fabric for high-performance T-TENGs (2025), doi:10.1016/j.nanoen.2025.111218
- Development and compressive performance study of 3D printing auxetic structure-Spacer fabric composites (2025), doi:10.1108/ijcst-09-2024-0193

Notes. No existing brick prints onto cloth: blk_printed_open_grid_pad_on_porous_fabric is a printed pad that grips a loose fabric object, and blk_fdm_printed_tpu_woven_fabric_skin prints a weave imitation rather than bonding to real cloth, so this is the missing integrated-wipe-media route. No organism, so bio_scale_mm is the source's printed patch (25-30 mm), not a body part. Peel and tensile tests are specified against ISO 11339 and ISO 1421 but the numeric adhesion values fall past the 20,000-character cut of the extracted full text, so they are not quoted. FDM evidence is explicit (FFF, named filaments and printers).
