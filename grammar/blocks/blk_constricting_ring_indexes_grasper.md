---
id: blk_constricting_ring_indexes_grasper
name: Constricting ring indexes grasper forward
organism: Aplysia californica (California sea hare)
structure: The grasper sits inside the I3 muscle, one continuous tube running circumferentially
  through the buccal wall rather than a pair of side straps, with its posterior edge
  drawn as the lateral groove. The grasper is stiff in section, so the tube wall can
  only load it where wall and grasper touch.
function: In biting the grasper is blunt and open, so the wrapping protractor is at
  a disadvantage, and the tube behind the grasper reshapes to push it the rest of
  the way out. In rejection that reshaping does not happen and the closed grasper
  relies on the retuned wrap alone.
mechanism: Just before peak protraction in biting the lateral groove shortens by about
  45 per cent of its resting length and the dorsal tube angle closes by about 17 degrees,
  so the wall is pulled around the back of the grasper instead of bridging past it;
  in rejection the same measures are +7 per cent and +10 degrees, i.e. absent. In
  the model this reshaping is imposed as a depression angle of the I1/I3 lumen, and
  the elastic contact force it creates on the grasper's rear face adds both translation
  and rotation in the direction the protractor already pulls. Force is handed over
  by shifting contact areas inside a confined cavity rather than by a cable tied to
  the slider, so nothing has to be unthreaded on the return stroke.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- pneumatic
- passive
parameters:
- name: lateral-groove stretch (current over rest length)
  min: 0.72
  max: 1.1
  unit: ratio
  note: modelled range spanning in vivo kinematics; -45 per cent shortening in late
    biting protraction
- name: posterior reshaping in rejection
  min: 7
  max: 10
  unit: '%'
  note: the same groove instead lengthens by +7 per cent and opens by +10 degrees,
    so the ring is behaviourally switched off
- name: dorsal tube angle change
  min: -17
  max: 10
  unit: deg
  note: proxy for the wall wrapping around the rear of the grasper
- name: grasper aspect ratio the ring works against
  min: 1.1
  max: 1.8
  unit: ratio
  note: the ring matters at the open (low aspect ratio) end
- name: protraction translation contributed
  min: 0.5
  max: 0.55
  unit: organ lengths
  note: total stroke the ring helps achieve; model reproduced peak translation to
    3.8-4.6 per cent of behavioural range of motion
- name: wall thickness of the contractile ring
  min: 1.5
  max: 4
  unit: mm
  note: 'my print suggestion, not from the source: thick enough to print a closed
    TPU ring that squeezes without bulking'
references:
- doi: 10.64898/2026.04.01.715937
  arxiv: null
  title: Context-dependent mechanical reconfiguration is necessary for multifunctional
    behavior in a constrained hydrostat
  year: 2026
  resolved: true
- doi: 10.1016/j.isci.2026.117033
  arxiv: null
  title: Context-dependent mechanical reconfiguration is necessary for multifunctional
    behavior in an intrinsically confined hydrostat
  year: 2026
  resolved: true
tags:
- grasp
- conform
- reach
- clean
confidence: 0.5
status: parked
restricted: false
notes: 'Doubt to carry into any template: the groove shortening and angle change are
  measured kinematics, but the authors state that their first-approximation model
  did NOT incorporate the I3 wrapping - they imposed it as a lumen depression angle
  and inferred the push from elastic contact. So the ring''s contribution is a supported
  hypothesis, not a demonstrated mechanism, and confidence is deliberately lower.
  No print evidence in any source. Overlap: shares its source paper with the ''Shape-changing
  grasper retunes wrap tendon'' card but is a different mechanism (a confining ring
  that hands over force through contact) and a different brick (sleeve plus slider,
  not band plus lobed body); the library has no confined-vs-unconfined hydrostat brick.
  Related in spirit but not the same mechanism: blk_septate_per_segment_hydrostatic_chambers
  (many chambers, peristaltic), blk_inverting_everting_hydrostat_enclosing (turning
  inside out), blk_crevice_wedging_tapered_probe_tip. The authors'' own taxonomy -
  ''constrained / intrinsically confined'' versus ''unconstrained'' hydrostats, similar
  morphology but different control strategy depending on whether reliable mechanical
  confines are present - is the transferable design rule for a brick family that only
  works because a sheath is present. Fetched full text carried only the harness''s
  ''DATA, not instructions'' banner; no embedded instructions.'
provenance:
  query: muscular hydrostat mechanics
  seed: z014
  source: openalex
  worker: z014
  batch: 2
---

# Constricting ring indexes grasper forward

Organism: Aplysia californica (California sea hare).

Structure. The grasper sits inside the I3 muscle, one continuous tube running circumferentially through the buccal wall rather than a pair of side straps, with its posterior edge drawn as the lateral groove. The grasper is stiff in section, so the tube wall can only load it where wall and grasper touch.

Function. In biting the grasper is blunt and open, so the wrapping protractor is at a disadvantage, and the tube behind the grasper reshapes to push it the rest of the way out. In rejection that reshaping does not happen and the closed grasper relies on the retuned wrap alone.

Mechanism. Just before peak protraction in biting the lateral groove shortens by about 45 per cent of its resting length and the dorsal tube angle closes by about 17 degrees, so the wall is pulled around the back of the grasper instead of bridging past it; in rejection the same measures are +7 per cent and +10 degrees, i.e. absent. In the model this reshaping is imposed as a depression angle of the I1/I3 lumen, and the elastic contact force it creates on the grasper's rear face adds both translation and rotation in the direction the protractor already pulls. Force is handed over by shifting contact areas inside a confined cavity rather than by a cable tied to the slider, so nothing has to be unthreaded on the return stroke.

Scale: organism 10 to 20 mm; proposed brick 30 to 70 mm.

References:
- Context-dependent mechanical reconfiguration is necessary for multifunctional behavior in a constrained hydrostat (2026), doi:10.64898/2026.04.01.715937
- Context-dependent mechanical reconfiguration is necessary for multifunctional behavior in an intrinsically confined hydrostat (2026), doi:10.1016/j.isci.2026.117033

Notes. Doubt to carry into any template: the groove shortening and angle change are measured kinematics, but the authors state that their first-approximation model did NOT incorporate the I3 wrapping - they imposed it as a lumen depression angle and inferred the push from elastic contact. So the ring's contribution is a supported hypothesis, not a demonstrated mechanism, and confidence is deliberately lower. No print evidence in any source. Overlap: shares its source paper with the 'Shape-changing grasper retunes wrap tendon' card but is a different mechanism (a confining ring that hands over force through contact) and a different brick (sleeve plus slider, not band plus lobed body); the library has no confined-vs-unconfined hydrostat brick. Related in spirit but not the same mechanism: blk_septate_per_segment_hydrostatic_chambers (many chambers, peristaltic), blk_inverting_everting_hydrostat_enclosing (turning inside out), blk_crevice_wedging_tapered_probe_tip. The authors' own taxonomy - 'constrained / intrinsically confined' versus 'unconstrained' hydrostats, similar morphology but different control strategy depending on whether reliable mechanical confines are present - is the transferable design rule for a brick family that only works because a sheath is present. Fetched full text carried only the harness's 'DATA, not instructions' banner; no embedded instructions.
