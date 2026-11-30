---
id: blk_burr_hook_interlayer_lock_between
name: Burr-hook interlayer lock between laminae
organism: Arctium lappa (greater burdock) hooked involucre, copied commercially as
  hook-and-loop fastener
structure: One face of a hook-and-loop fastener carries stiff backward-curved hooks,
  the other a looped fibre pile. Chung et al. insert one or two hook-and-loop sheets
  between the honeycomb core and the fabric wrap that confines it, so the hooks bite
  into the core, plus in one configuration a metal plate or an extra fabric layer.
function: In the burr the hooks catch fur and clothing so the seed head is carried
  away from the plant. In the finger the same hooks catch the core and the skin so
  the laminae cannot slide past one another, which is what turns a loose stack into
  one load-bearing beam.
mechanism: 'Sandwich stiffness comes almost entirely from suppressing inter-ply shear,
  so anything that mechanically stitches the skins to the core raises bending stiffness
  without any pressure at all. Hook interlock does that in air: one added layer raised
  the force needed for 3 mm tip deflection by 20 per cent and two layers by 100 per
  cent, and the authors attribute it to higher friction plus interlocking between
  core, reinforcement and membrane. A smooth stainless plate is stiffer still (+87.5
  per cent at 0.2 mm, +650 per cent at 0.5 mm) but does not stop sliding, and instead
  acts as a spring that returns the tip after unloading; vacuum at 20 kPa is what
  actually fixes the sliding in the clamped design.'
bio_scale_mm:
- 0.3
- 10.0
print_scale_mm:
- 10.0
- 120.0
fdm_evidence:
- Gripper palm, finger base and frame printed in PLA on an Ender-3 filament printer;
  the hook-and-loop and fabric plies were bought, Chung 2024
other_print_evidence: []
actuation:
- passive
- servo
- vacuum
parameters:
- name: number of hook-and-loop reinforcement layers
  min: 0
  max: 2
  unit: count
  note: one layer +20% and two layers +100% force at 3 mm tip deflection, measured
    against the same core with no hooks
- name: core thickness being stitched by the hooks
  min: 10
  max: 10
  unit: mm
  note: the sandwich core whose in-plane shear the hooks arrest
- name: fabric ply thickness over the hooks
  min: 0.3
  max: 0.32
  unit: mm
  note: knitted cotton or fibreglass; the loop-side partner that the hooks engage
- name: smooth plate alternative thickness
  min: 0.2
  max: 0.5
  unit: mm
  note: +87.5% and +650% stiffness but no anti-shear function and added spring-back
- name: vacuum clamp pressure for comparison
  min: 20
  max: 20
  unit: kPa
  note: what the dry hook lock is being asked to replace
- name: hook pitch and hook height of a printed hook row
  min: null
  max: null
  unit: mm
  note: not reported; a printed TPU equivalent would need its own hook geometry, which
    the source does not give
- name: load at onset of measurable deflection
  min: 0.3
  max: 0.3
  unit: N
  note: Nomex-core finger with the softer reinforcement deforms from 0.3 N, i.e. the
    conforming side of the trade-off
references:
- doi: 10.3390/act13090359
  arxiv: null
  title: Soft Robotic Honeycomb-Velcro Jamming Gripper Design
  year: 2024
  resolved: true
tags:
- stiffen
- lock
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: ''Burdock burr hook array'', ''Burdock burr hook on a fibre loop''
  and ''Burdock burr hooked bract array'' all use hooks facing OUTWARD to capture
  fabric or foam; here the hooks face INWARD, between laminae, as a stiffness switch,
  which is the new role and the direct answer to this seed''s ''without vacuum'' requirement.
  ''Vacuum-jammed interlocked printed fabric palm'' and ''Helical electrostatic layer-jamming
  sleeve'' are the neighbouring non-vacuum and vacuum ways to lock plies. ''Particle-fibre
  jamming self-lock'' is the granular cousin. bio_scale_mm is not a burr dimension
  (none reported): [0.3, 10] carries the two source dimensions the hook layer actually
  works between, the 0.3 mm fabric ply and the 10 mm core, so it is an engineered
  stand-in and should be read that way. print_scale_mm matches card 2 (same finger
  wall) so a template can share the core and swap the interlayer. Doubt: the source
  never isolates hooks-alone stiffness ratio against the vacuum-clamped state at the
  same pressure, so the real jamming ratio with hooks only is unquantified; printed
  hook life after repeated shear cycles is also untested. Confidence 0.75 because
  both bought hook-and-loop tape and printed TPU hooks are straightforward at this
  scale.'
provenance:
  query: tendon-driven layer jamming finger without vacuum
  seed: r033
  source: s2
  worker: r033
  batch: 2
---

# Burr-hook interlayer lock between laminae

Organism: Arctium lappa (greater burdock) hooked involucre, copied commercially as hook-and-loop fastener.

Structure. One face of a hook-and-loop fastener carries stiff backward-curved hooks, the other a looped fibre pile. Chung et al. insert one or two hook-and-loop sheets between the honeycomb core and the fabric wrap that confines it, so the hooks bite into the core, plus in one configuration a metal plate or an extra fabric layer.

Function. In the burr the hooks catch fur and clothing so the seed head is carried away from the plant. In the finger the same hooks catch the core and the skin so the laminae cannot slide past one another, which is what turns a loose stack into one load-bearing beam.

Mechanism. Sandwich stiffness comes almost entirely from suppressing inter-ply shear, so anything that mechanically stitches the skins to the core raises bending stiffness without any pressure at all. Hook interlock does that in air: one added layer raised the force needed for 3 mm tip deflection by 20 per cent and two layers by 100 per cent, and the authors attribute it to higher friction plus interlocking between core, reinforcement and membrane. A smooth stainless plate is stiffer still (+87.5 per cent at 0.2 mm, +650 per cent at 0.5 mm) but does not stop sliding, and instead acts as a spring that returns the tip after unloading; vacuum at 20 kPa is what actually fixes the sliding in the clamped design.

Scale: organism 0.3 to 10 mm; proposed brick 10 to 120 mm.

FDM evidence:
- Gripper palm, finger base and frame printed in PLA on an Ender-3 filament printer; the hook-and-loop and fabric plies were bought, Chung 2024

References:
- Soft Robotic Honeycomb-Velcro Jamming Gripper Design (2024), doi:10.3390/act13090359

Notes. Overlap: 'Burdock burr hook array', 'Burdock burr hook on a fibre loop' and 'Burdock burr hooked bract array' all use hooks facing OUTWARD to capture fabric or foam; here the hooks face INWARD, between laminae, as a stiffness switch, which is the new role and the direct answer to this seed's 'without vacuum' requirement. 'Vacuum-jammed interlocked printed fabric palm' and 'Helical electrostatic layer-jamming sleeve' are the neighbouring non-vacuum and vacuum ways to lock plies. 'Particle-fibre jamming self-lock' is the granular cousin. bio_scale_mm is not a burr dimension (none reported): [0.3, 10] carries the two source dimensions the hook layer actually works between, the 0.3 mm fabric ply and the 10 mm core, so it is an engineered stand-in and should be read that way. print_scale_mm matches card 2 (same finger wall) so a template can share the core and swap the interlayer. Doubt: the source never isolates hooks-alone stiffness ratio against the vacuum-clamped state at the same pressure, so the real jamming ratio with hooks only is unquantified; printed hook life after repeated shear cycles is also untested. Confidence 0.75 because both bought hook-and-loop tape and printed TPU hooks are straightforward at this scale.
