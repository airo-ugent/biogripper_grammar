---
id: blk_curved_beam_instrumented_compliant
name: Curved-beam instrumented compliant fingertip
organism: Homo sapiens (fingertip pulp in series with a joint as the analogue; the
  source is an engineered hand with no organism)
structure: A thin phosphor-bronze plate bent into a circular arc used as an interchangeable
  fingertip, with a foil strain gauge bonded to its inner face; the facing fingertip
  is cut to the same radius of curvature.
function: 'None surveyed - it is a sensor: closing the fingers loads the arc, and
  one gauge reading carries both the holding force and the thickness of the limp sheet
  trapped between the tips.'
mechanism: The arc is a curved beam in series with the contact, so within the linear
  stress range its strain is proportional to load, and at a fixed position command
  an interposed sheet of thickness d reduces the closing distance and raises strain
  by a predictable ratio. Equal tip radii make closure a line contact, which concentrates
  pressure (up to 2.45 N/cm2) so the reading tracks the KES compression thickness
  of cloth. Output was linear and repeatable from about 0.1 to 3.0 mm, with 1-3% coefficient
  of variation per cloth.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 25.0
- 85.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: spring_tip_thickness
  min: 0.5
  max: 0.5
  unit: mm
  note: the bronze plate that both inserts and flexes; a printed polymer wall must
    be thicker or the arc shorter to hold the same compliance, and the same part is
    shared with the sheet-insert brick
- name: tip_arc_radius
  min: null
  max: null
  unit: mm
  note: no numeric radius; the requirement is that both facing tips share one radius
    so the closed gap is zero, and that R > h (half-thickness) for the curved-beam
    model to apply
- name: interposed_thickness_lin_range
  min: 0.1
  max: 3.0
  unit: mm
  note: linear and reproducible gauge output over this span of held sheet
- name: finger_length
  min: 85
  max: 85
  unit: mm
  note: tip force of about 4 N was obtained at this length
- name: line_contact_pressure
  min: 2.45
  max: 2.45
  unit: N/cm2
  note: 250 gf/cm2, the pressure at which cloth thickness was defined
- name: grip_force
  min: 3.92
  max: 4.0
  unit: N
  note: more than 3.92 N (400 gf) at the fingertip
- name: joint_travel
  min: 45
  max: 90
  unit: deg
  note: 'axis 1: 70 out / 90 in; axis 2: 45 out / 90 in'
- name: sensor_bandwidth
  min: 12
  max: 12
  unit: Hz
  note: frequency characteristic at 10% full-scale input amplitude; hysteresis 0.1%
    of full span, whole hand 900 g
references:
- doi: 10.4188/jte1955.37.14
  arxiv: null
  title: Robot Hand with a Sensor for Cloth Handling
  year: 1991
  resolved: true
tags:
- grasp
- capture
- clean
confidence: 0.72
status: parked
restricted: false
notes: 'Overlap: pad_pocket (the brick''s existing sensing route, a Hall taxel in
  a pocket), blk_bump_and_uvula_printed_force_pocket, and blk_golgi_tendon_organ_series_elastic_force_joint
  - all series-elastic force reads. New here: a purely passive flexure that is simultaneously
  the fingertip, the spring and the sensor mount, with numbers (linear 0.1-3.0 mm,
  per-sample coefficient of variation 1-3%, standard deviation of the thickness signal
  under 10% except one 0.495 mm sample), so the brick can be templated in one printed
  arc plus one bonded gauge instead of an electronics pocket. Different from blk_fingertip_rubbing_layer_count_exploratory_procedure,
  which counts layers by rubbing; this measures thickness statically under a known
  pressure. bio_scale_mm is the human fingertip pad the plate stands in for (source
  gives no organism and no biological size); print_scale_mm spans a fingertip-only
  element to the source''s full 85 mm finger. Doubt: no print evidence at all, and
  the risk is entirely material - a PETG or PLA arc will creep and drift the zero
  that the 1991 metal beam held, so calibrate against a closed-finger baseline reading
  as the source did.'
provenance:
  query: AX-12 servo robot hand
  seed: v048
  source: openalex
  worker: v048
  batch: 2
---

# Curved-beam instrumented compliant fingertip

Organism: Homo sapiens (fingertip pulp in series with a joint as the analogue; the source is an engineered hand with no organism).

Structure. A thin phosphor-bronze plate bent into a circular arc used as an interchangeable fingertip, with a foil strain gauge bonded to its inner face; the facing fingertip is cut to the same radius of curvature.

Function. None surveyed - it is a sensor: closing the fingers loads the arc, and one gauge reading carries both the holding force and the thickness of the limp sheet trapped between the tips.

Mechanism. The arc is a curved beam in series with the contact, so within the linear stress range its strain is proportional to load, and at a fixed position command an interposed sheet of thickness d reduces the closing distance and raises strain by a predictable ratio. Equal tip radii make closure a line contact, which concentrates pressure (up to 2.45 N/cm2) so the reading tracks the KES compression thickness of cloth. Output was linear and repeatable from about 0.1 to 3.0 mm, with 1-3% coefficient of variation per cloth.

Scale: organism 15 to 30 mm; proposed brick 25 to 85 mm.

References:
- Robot Hand with a Sensor for Cloth Handling (1991), doi:10.4188/jte1955.37.14

Notes. Overlap: pad_pocket (the brick's existing sensing route, a Hall taxel in a pocket), blk_bump_and_uvula_printed_force_pocket, and blk_golgi_tendon_organ_series_elastic_force_joint - all series-elastic force reads. New here: a purely passive flexure that is simultaneously the fingertip, the spring and the sensor mount, with numbers (linear 0.1-3.0 mm, per-sample coefficient of variation 1-3%, standard deviation of the thickness signal under 10% except one 0.495 mm sample), so the brick can be templated in one printed arc plus one bonded gauge instead of an electronics pocket. Different from blk_fingertip_rubbing_layer_count_exploratory_procedure, which counts layers by rubbing; this measures thickness statically under a known pressure. bio_scale_mm is the human fingertip pad the plate stands in for (source gives no organism and no biological size); print_scale_mm spans a fingertip-only element to the source's full 85 mm finger. Doubt: no print evidence at all, and the risk is entirely material - a PETG or PLA arc will creep and drift the zero that the 1991 metal beam held, so calibrate against a closed-finger baseline reading as the source did.
