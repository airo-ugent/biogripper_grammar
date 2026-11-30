---
id: blk_burr_diaspore_hooks_with_thermal_release
name: Burr diaspore hooks with thermal release
organism: diaspores (burr fruits) of flowering plants, curved surface hooks; the source
  names no species
structure: Stiff, curved, barb-tipped hooks a few millimetres long standing out of
  a firmer fruit coat; the printed copy repeats that J-shape as a microhook array
  moulded on a flat patch, with the array and the patch made of a shape memory polymer.
function: The burr hooks into fur and woven fabric so the plant disperses its seed
  on a passing animal; the printed patch gives a strong, reusable bond that can be
  opened on demand by warming, which is what a gripper tip needs when a cloth sleeve
  must be released without peeling force.
mechanism: A loop caught by the barb loads the hook shank in bending; separation requires
  the shank to straighten far enough to shed the loop, so bond strength scales with
  hook modulus. Heating the shape memory polymer above its transition softens the
  shanks, so the same array releases at a much lower separation force and the hooks
  spring back to shape for reuse, giving tunable bond strength from temperature alone.
bio_scale_mm:
- 2.0
- 8.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- shape memory polymer microhook patch with an array of 3D hooks, projection microstereolithography
  plus moulding, Yang 2025
actuation:
- passive
- other
parameters:
- name: hook_height_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; needed to reach under a terry or microfibre loop; source abstract
    gives no dimensions
- name: hook_pitch_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; coarse enough for a 0.4 mm FDM nozzle to resolve the barb
- name: barb_opening_mm
  min: 0.3
  max: 0.9
  unit: mm
  note: proposed; near the FDM feature floor, the reason to print hooks at brick scale
    rather than burr scale
- name: shank_wall_mm
  min: 0.6
  max: 1.2
  unit: mm
  note: proposed; sets whether the hook yields and recovers or breaks at the root
- name: backing_thickness_mm
  min: 2.0
  max: 5.0
  unit: mm
  note: proposed compliant pad under the array
- name: pad_length_mm
  min: 20.0
  max: 60.0
  unit: mm
  note: proposed fingertip patch, matching library pad tips
- name: release_temperature_C
  min: null
  max: null
  unit: C
  note: source says the bond weakens when heated and the hooks recover on heating,
    but reports no temperature in the abstract
references:
- doi: 10.1002/adem.202500114
  arxiv: null
  title: Shape Memory Polymer‐Based Hook‐and‐Loop Fastener for Robust Bonding and
    on‐Demand Easy Separation
  year: 2025
  resolved: true
tags:
- lock
- adhere
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: restates the hook-capture part of pad_microspine (hinged microspine
  array in soft pad; squirrel claw asperity hook lock; independently sprung hook cassette);
  its new content is the on-demand release dimension, which no library brick has.
  Only the abstract was available (no text_file), so bio_scale_mm 2-8 mm (whole diaspore)
  and print_scale_mm 20-60 mm (fingertip patch, same footprint family as pad_microspine
  15-40 mm and pad_core 8-30 mm) and every geometric parameter are my proposals, not
  source values. No FDM evidence at all: the build is PμSL resin plus moulding, so
  the PμSL row is the only print entry. Honest doubt: TPU 95A printed at brick scale
  will grip terry and microfibre loops, but no TPU, PETG or PLA filament has a shape-memory
  transition, so the release feature is not reproducible in our three filaments; only
  the hook geometry is, and that is what the 0.55 confidence refers to (0.8 for the
  hook array alone, 0.2 for the thermal release).'
provenance:
  query: 3D printed hook and loop fastener
  seed: h003
  source: s2
  worker: h003
  batch: 4
---

# Burr diaspore hooks with thermal release

Organism: diaspores (burr fruits) of flowering plants, curved surface hooks; the source names no species.

Structure. Stiff, curved, barb-tipped hooks a few millimetres long standing out of a firmer fruit coat; the printed copy repeats that J-shape as a microhook array moulded on a flat patch, with the array and the patch made of a shape memory polymer.

Function. The burr hooks into fur and woven fabric so the plant disperses its seed on a passing animal; the printed patch gives a strong, reusable bond that can be opened on demand by warming, which is what a gripper tip needs when a cloth sleeve must be released without peeling force.

Mechanism. A loop caught by the barb loads the hook shank in bending; separation requires the shank to straighten far enough to shed the loop, so bond strength scales with hook modulus. Heating the shape memory polymer above its transition softens the shanks, so the same array releases at a much lower separation force and the hooks spring back to shape for reuse, giving tunable bond strength from temperature alone.

Scale: organism 2 to 8 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- shape memory polymer microhook patch with an array of 3D hooks, projection microstereolithography plus moulding, Yang 2025

References:
- Shape Memory Polymer‐Based Hook‐and‐Loop Fastener for Robust Bonding and on‐Demand Easy Separation (2025), doi:10.1002/adem.202500114

Notes. Overlap: restates the hook-capture part of pad_microspine (hinged microspine array in soft pad; squirrel claw asperity hook lock; independently sprung hook cassette); its new content is the on-demand release dimension, which no library brick has. Only the abstract was available (no text_file), so bio_scale_mm 2-8 mm (whole diaspore) and print_scale_mm 20-60 mm (fingertip patch, same footprint family as pad_microspine 15-40 mm and pad_core 8-30 mm) and every geometric parameter are my proposals, not source values. No FDM evidence at all: the build is PμSL resin plus moulding, so the PμSL row is the only print entry. Honest doubt: TPU 95A printed at brick scale will grip terry and microfibre loops, but no TPU, PETG or PLA filament has a shape-memory transition, so the release feature is not reproducible in our three filaments; only the hook geometry is, and that is what the 0.55 confidence refers to (0.8 for the hook array alone, 0.2 for the thermal release).
