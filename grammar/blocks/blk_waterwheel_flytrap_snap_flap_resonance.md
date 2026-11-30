---
id: blk_waterwheel_flytrap_snap_flap_resonance
name: Waterwheel flytrap snap-flap resonance
organism: Aldrovanda vesiculosa (waterwheel plant), aquatic snap-trap lobes, combined
  with Dionaea muscipula (Venus flytrap), terrestrial trap lobes
structure: 'A two-lobed demonstrator (Venus Flyflap) whose cycle is assembled from
  the snap-trap kinematics of two species: ultra-fast underwater buckling of Aldrovanda
  and bistable concave-convex inversion of Dionaea, with no hinge between lobe and
  base.'
function: In the plants the snap shuts a trap on prey; combined into one artificial
  cycle it closes faster than either biological model and can run on as a repeated
  oscillating flap.
mechanism: Metered pneumatic pressure steps the lobes through the defined phases of
  the new motion cycle; contact-free magnetic actuation augments the motion into resonance-like
  oscillation, and environmentally responsive actuator materials generate motion autonomously
  from ambient changes. Energy measured per movement is in some cases below the biological
  models.
bio_scale_mm:
- 2.0
- 45.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- other
- passive
parameters:
- name: lobe_count
  min: 2
  max: 2
  unit: count
  note: paired lobes, as in both snap-trap models
- name: actuation_systems_tested
  min: 4
  max: 4
  unit: count
  note: four state-of-the-art actuation systems characterised for the same lobe motion
- name: drive_pressure
  min: null
  max: null
  unit: kPa
  note: precise pneumatic actuation used for the phase analysis; value not in the
    abstract
- name: energy_per_cycle
  min: null
  max: null
  unit: J
  note: measured per actuation system, sometimes below the biological model; values
    not in the abstract
- name: oscillation_frequency
  min: null
  max: null
  unit: Hz
  note: resonance-like regime reached by magnetic actuation; frequency not in the
    abstract
references:
- doi: 10.3390/biomimetics7030099
  arxiv: null
  title: 'Novel Motion Sequences in Plant-Inspired Robotics: Combining Inspirations
    from Snap-Trapping in Two Plant Species into an Artificial Venus Flytrap Demonstrator'
  year: 2022
  resolved: true
- doi: 10.3389/frobt.2020.00075
  arxiv: null
  title: 'Artificial Venus Flytraps: A Research Review and Outlook on Their Importance
    for Novel Bioinspired Materials Systems'
  year: 2020
  resolved: true
tags:
- capture
- grasp
- brush
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: sits on tip_bistable (flytrap snap) but contributes what that brick
  lacks - a motion SEQUENCE and a hinge-less transfer from two species at once. Abstracts
  only; no full text supplied. No fabrication route is named, so both evidence lists
  are empty and nothing may be inferred about printing the lobes; the magnetic/resonance
  routes also need embedded magnets, which FDM can only supply by insert. bio_scale_mm
  is wide and partly unsourced: the abstract gives no trap sizes, and the range spans
  the millimetre-scale aquatic Aldrovanda bladder to the ~45 mm Dionaea trap from
  the companion papers - do not treat it as a measurement. The brick value to test
  is a lobe pair that, once snapped, can be shaken at its own resonance for a tapping
  or brushing action on a curved surface; that use is my inference, hence the brush
  tag and the low 0.45 confidence.'
provenance:
  query: Venus flytrap inspired 3D printed gripper
  seed: c029
  source: openalex
  worker: c029
  batch: 4
---

# Waterwheel flytrap snap-flap resonance

Organism: Aldrovanda vesiculosa (waterwheel plant), aquatic snap-trap lobes, combined with Dionaea muscipula (Venus flytrap), terrestrial trap lobes.

Structure. A two-lobed demonstrator (Venus Flyflap) whose cycle is assembled from the snap-trap kinematics of two species: ultra-fast underwater buckling of Aldrovanda and bistable concave-convex inversion of Dionaea, with no hinge between lobe and base.

Function. In the plants the snap shuts a trap on prey; combined into one artificial cycle it closes faster than either biological model and can run on as a repeated oscillating flap.

Mechanism. Metered pneumatic pressure steps the lobes through the defined phases of the new motion cycle; contact-free magnetic actuation augments the motion into resonance-like oscillation, and environmentally responsive actuator materials generate motion autonomously from ambient changes. Energy measured per movement is in some cases below the biological models.

Scale: organism 2 to 45 mm; proposed brick 40 to 90 mm.

References:
- Novel Motion Sequences in Plant-Inspired Robotics: Combining Inspirations from Snap-Trapping in Two Plant Species into an Artificial Venus Flytrap Demonstrator (2022), doi:10.3390/biomimetics7030099
- Artificial Venus Flytraps: A Research Review and Outlook on Their Importance for Novel Bioinspired Materials Systems (2020), doi:10.3389/frobt.2020.00075

Notes. OVERLAP: sits on tip_bistable (flytrap snap) but contributes what that brick lacks - a motion SEQUENCE and a hinge-less transfer from two species at once. Abstracts only; no full text supplied. No fabrication route is named, so both evidence lists are empty and nothing may be inferred about printing the lobes; the magnetic/resonance routes also need embedded magnets, which FDM can only supply by insert. bio_scale_mm is wide and partly unsourced: the abstract gives no trap sizes, and the range spans the millimetre-scale aquatic Aldrovanda bladder to the ~45 mm Dionaea trap from the companion papers - do not treat it as a measurement. The brick value to test is a lobe pair that, once snapped, can be shaken at its own resonance for a tapping or brushing action on a curved surface; that use is my inference, hence the brush tag and the low 0.45 confidence.
