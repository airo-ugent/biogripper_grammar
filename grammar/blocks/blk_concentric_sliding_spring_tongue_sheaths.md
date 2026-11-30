---
id: blk_concentric_sliding_spring_tongue_sheaths
name: Concentric sliding-spring tongue sheaths
organism: Chamaeleo melleri and C. pardalis (giant and leopard chameleons)
structure: A tubular connective-tissue layer of at least ten concentric sheaths wrapped
  around the cylindrical tongue bone (entoglossal process), each sheath carrying helical
  arrays of collagen fibres. The outer sheaths anchor forward onto the accelerator
  muscle, the inner ones onto the retractor structures, so the stack bridges the two.
function: 'It is the power source of the strike: it lets a chameleon fire its tongue
  pad 1.5 to 2.5 body lengths at up to 2,590 m s-2, far beyond what its muscle alone
  could deliver in the time available.'
mechanism: 'Slow radial contraction plus hydrostatic lengthening of the accelerator
  muscle stretches the sheaths longitudinally (mean loading only 144 W kg-1). Release
  begins when the loaded sleeve and sheaths start to slide over the rounded tip of
  the tongue bone: the helical springs relax radially, push off that tip, and the
  whole multilayer tube keeps sliding forward over the smooth, lubricated bone. Because
  unloading is much faster than loading, release power exceeds the muscle''s work
  rate by at least 10x, which is the missing ~3,000 W kg-1 (de Groot & van Leeuwen
  2004; Moulton 2016).'
bio_scale_mm:
- 10.3
- 49.3
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- hydraulic
- passive
- other
parameters:
- name: concentric_sheath_count
  min: 10
  max: null
  unit: layers
  note: '''at least 10'' sheaths reported; print fewer thick TPU tubes rather than
    ten thin ones'
- name: helical_winding_angle
  min: null
  max: null
  unit: deg
  note: 'helical collagen arrays are stated but no angle is given: sweep this as a
    template parameter (30-70 deg is the usual spring-tube range to explore)'
- name: power_amplification
  min: 10
  max: null
  unit: x muscle work rate
  note: release power exceeds accelerator muscle work rate by at least a factor of
    10
- name: peak_projectile_velocity
  min: 2.91
  max: 5.41
  unit: m/s
  note: Anderson 2016 Table 1 across 20 species; roughly size-independent
- name: projection_duration
  min: 9.7
  max: 54.6
  unit: ms
  note: time from onset to maximum extension, smallest to largest species
- name: stroke_relative_to_body
  min: 1.5
  max: 2.5
  unit: body lengths
  note: mean 1.5x, max 2.5x in a 47 mm SVL Rhampholeon spinosus
- name: sliding_interface
  min: null
  max: null
  unit: '-'
  note: bone is described as smooth and lubricated; printed analogue needs a low-friction
    liner (PTFE sleeve or dry PLA-on-TPU)
- name: loading_power
  min: 144
  max: 3000
  unit: W/kg
  note: mean stored-loading power vs peak power demanded by the observed acceleration
    (C. melleri)
references:
- doi: 10.1098/rspb.2003.2637
  arxiv: null
  title: Evidence for an elastic projection mechanism in the chameleon tongue
  year: 2004
  resolved: true
- doi: 10.1038/srep18625
  arxiv: null
  title: 'Off like a shot: scaling of ballistic tongue projection reveals extremely
    high performance in small chameleons'
  year: 2016
  resolved: true
- doi: 10.1098/rspa.2016.0030
  arxiv: null
  title: The elastic secrets of the chameleon tongue
  year: 2016
  resolved: true
- doi: 10.1242/jeb.168.1.23
  arxiv: null
  title: 'The Mechanism of Tongue Projection in Chameleons: II. Role of Shape Change
    in a Muscular Hydrostat'
  year: 1992
  resolved: true
tags:
- reach
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'Print scale chosen as a finger-segment module: 40 mm is the smallest one-piece
  TPU tube stack that still slides usefully, 120 mm is the longest extension a cobot
  finger can carry without whipping; aim for a relative stroke of 1-1.5x housing length,
  i.e. deliberately under-reproducing the bio 1.5-2.5 body lengths. The library has
  NO reach/telescoping brick yet (families are root/segment/tip/wrist/lock/actuator/tendon/chain/antagonist),
  so this does not duplicate an existing card; it sits next to ''spool'' (stored-energy
  actuator) and would share the same release latch. Two honesty flags: (1) de Groot
  & van Leeuwen state that direct tests of sheath strain and of bone lubrication were
  beyond their technical scope, so the spring is inferred from morphology plus power
  arithmetic, not measured; (2) the accelerations (up to 264 g) are utterly out of
  FDM reach - a printed version reproduces the geometry and the slow-load/fast-release
  principle at maybe 1-2 orders of magnitude lower power, which is still useful for
  popping a probe out of a recessed gap. Overlaps in mechanism class with ''log_spiral''
  only loosely: this element translates and does not bend.'
provenance:
  query: chameleon tongue projection
  seed: s139
  source: openalex
  worker: s139
  batch: 1
---

# Concentric sliding-spring tongue sheaths

Organism: Chamaeleo melleri and C. pardalis (giant and leopard chameleons).

Structure. A tubular connective-tissue layer of at least ten concentric sheaths wrapped around the cylindrical tongue bone (entoglossal process), each sheath carrying helical arrays of collagen fibres. The outer sheaths anchor forward onto the accelerator muscle, the inner ones onto the retractor structures, so the stack bridges the two.

Function. It is the power source of the strike: it lets a chameleon fire its tongue pad 1.5 to 2.5 body lengths at up to 2,590 m s-2, far beyond what its muscle alone could deliver in the time available.

Mechanism. Slow radial contraction plus hydrostatic lengthening of the accelerator muscle stretches the sheaths longitudinally (mean loading only 144 W kg-1). Release begins when the loaded sleeve and sheaths start to slide over the rounded tip of the tongue bone: the helical springs relax radially, push off that tip, and the whole multilayer tube keeps sliding forward over the smooth, lubricated bone. Because unloading is much faster than loading, release power exceeds the muscle's work rate by at least 10x, which is the missing ~3,000 W kg-1 (de Groot & van Leeuwen 2004; Moulton 2016).

Scale: organism 10.3 to 49.3 mm; proposed brick 40 to 120 mm.

References:
- Evidence for an elastic projection mechanism in the chameleon tongue (2004), doi:10.1098/rspb.2003.2637
- Off like a shot: scaling of ballistic tongue projection reveals extremely high performance in small chameleons (2016), doi:10.1038/srep18625
- The elastic secrets of the chameleon tongue (2016), doi:10.1098/rspa.2016.0030
- The Mechanism of Tongue Projection in Chameleons: II. Role of Shape Change in a Muscular Hydrostat (1992), doi:10.1242/jeb.168.1.23

Notes. Print scale chosen as a finger-segment module: 40 mm is the smallest one-piece TPU tube stack that still slides usefully, 120 mm is the longest extension a cobot finger can carry without whipping; aim for a relative stroke of 1-1.5x housing length, i.e. deliberately under-reproducing the bio 1.5-2.5 body lengths. The library has NO reach/telescoping brick yet (families are root/segment/tip/wrist/lock/actuator/tendon/chain/antagonist), so this does not duplicate an existing card; it sits next to 'spool' (stored-energy actuator) and would share the same release latch. Two honesty flags: (1) de Groot & van Leeuwen state that direct tests of sheath strain and of bone lubrication were beyond their technical scope, so the spring is inferred from morphology plus power arithmetic, not measured; (2) the accelerations (up to 264 g) are utterly out of FDM reach - a printed version reproduces the geometry and the slow-load/fast-release principle at maybe 1-2 orders of magnitude lower power, which is still useful for popping a probe out of a recessed gap. Overlaps in mechanism class with 'log_spiral' only loosely: this element translates and does not bend.
