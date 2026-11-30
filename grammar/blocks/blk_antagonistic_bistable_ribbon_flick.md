---
id: blk_antagonistic_bistable_ribbon_flick
name: Antagonistic bistable ribbon flick oscillator
organism: 'none, robotic fish tail made of a bistable hair-clip ribbon: HCM body plate,
  riveted caudal fin, antagonistic pair of bending actuators'
structure: The same kinked prestressed ribbon used as a whole body, 186 x 65 x 52
  mm and 42.5 g with a 0.381 mm film plate and a riveted 0.191 mm caudal fin, carrying
  an antagonistic pair of bending actuators bonded either side of the core end; a
  second version replaces them with an onboard servo horn through a silicone waterproof
  layer, at 215 x 45 x 120 mm and 125 g with 0.762 mm and 0.127 mm films.
function: Repeated fast flicks from a slow, weak prime mover. The pneumatic version
  flapped its tail at about 1200 deg/s and swam 1.40 BL/s (26.54 cm/s) while a monostable
  plastic sheet of the same material, same weight (41.6 g against 42.5 g) and same
  actuators reached only 340 deg/s and 0.69 BL/s (13.10 cm/s); the servo version reached
  2.03 BL/s (43.6 cm/s) at a 3 Hz tail beat with a 20.1 cm/s2 start.
mechanism: Each actuator in turn pushes the core end past the ribbon's energy barrier,
  so the structure lurches through snap-through and the far end swings to the mirrored
  state; alternating the pair turns one bistable element into an oscillator at six
  snaps per 3 Hz cycle. The asymmetric waveform (fast snap, slower reset) matters
  because drag goes as v squared, so the quick half-stroke carries most of the thrust.
  Beyond 1.3 Hz the ribbon must be re-cocked within the shorter period, which is why
  the required pressure doubles from 150 kPa to 300 kPa going from 1.3 to 2.5 Hz.
bio_scale_mm:
- 186.0
- 215.0
print_scale_mm:
- 60.0
- 180.0
fdm_evidence: []
other_print_evidence:
- Hollow 3D-printed fish head carrying battery, controller and servo, process unstated,
  Xiong et al. 2022
actuation:
- pneumatic
- servo
- passive
parameters:
- name: undulation_frequency_Hz
  min: 1.3
  max: 3.0
  unit: Hz
  note: 1.3 Hz pneumatic, 2.5 Hz pneumatic tested at doubled pressure, 3 Hz servo
    (6 snaps per period)
- name: actuation_pressure_kPa
  min: 150
  max: 300
  unit: kPa
  note: for the ribbon of energy barrier set by theta = -3, gamma_s = 6; the quasi-static
    critical pressure rises with theta
- name: stroke_amplitude_deg
  min: 68
  max: 78
  unit: deg
  note: '2 psi_l: 68 deg for the motor fish, 78 deg for the pneumatic one; my reading
    of the reported psi_l values 34 and 39 deg'
- name: far_end_angular_speed_deg_s
  min: 1200
  max: 14000
  unit: deg/s
  note: 1200 measured on the pneumatic ribbon tail, 340 on the monostable reference,
    4e3 for the plastic snap and 14e3 for the steel one
- name: body_film_thickness_mm
  min: 0.381
  max: 0.762
  unit: mm
  note: printed equivalent is the ribbon wall
- name: fin_film_thickness_mm
  min: 0.127
  max: 0.191
  unit: mm
  note: the riveted distal lamella, about half to a third of the body wall - the graded
    pair that makes the tip whip
- name: body_length_mm
  min: 186
  max: 215
  unit: mm
  note: the two robots; scaled down by the flat-to-domed ribbon ratio if a fingertip
    brick needs a 60-90 mm flick element
- name: snap_cycles_per_period
  min: 2
  max: 6
  unit: count
  note: one snap per half-cycle for the pneumatic tail, six per cycle for the servo
    fish
references:
- doi: null
  arxiv: '2206.14867'
  title: Pre-stressed Bi-stable Hair Clip Mechanism for Faster Swimming Robots
  year: 2022
  resolved: true
tags:
- brush
- wipe
- clean
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'This card is the DRIVE pattern for the same ribbon as the previous card, kept
  separate because a template has to specify the actuator pair, frequency and pressure,
  not just the geometry - merge the two if the library prefers one brick per structure.
  Measured values recorded: 1200 vs 340 deg/s, 1.40 BL/s (26.54 cm/s) vs 0.69 BL/s
  (13.10 cm/s) at 150 kPa and 1.3 Hz, 300 kPa at 2.5 Hz, 2.03 BL/s (43.6 cm/s) at
  3 Hz, 20.1 cm/s2 start, 554 cm circle in 12.7 s, weights 42.5 and 41.6 g, 125 g,
  snap times 40-68 ms. fdm_evidence empty on purpose: nothing snap-active in either
  robot was printed (film plates and rivets; the head''s print process is unstated,
  so it goes to other_print_evidence). Why it is interesting for this gripper: the
  flick waveform is an impulsive stroke, which is what scraping or brushing needs
  (high tip velocity, low duty on the surface) from a weak compliant actuator, and
  the fin-to-body thickness ratio is a direct grading rule for a printed bristle-bearing
  lamella. Overlap: shares tip_bistable territory (flytrap and prestressed-ribbon
  snap-pinch sources already there) and relates to return_strip in the sense that
  it recycles the release event rather than damping it out; the honeycomb bimodal-stiffness
  wrist brick is the nearest existing ''buckling as a feature'' precedent, but that
  one uses buckling for stiffness switching, not for a timed flick. print_scale_mm
  60-180 mm keeps the source length at the top and a fingertip flick element at the
  bottom; at 60 mm the source''s Eq. 3 predicts an absolute snap time a few times
  shorter than the measured 40 ms for the same material. Main doubt: cycle life and
  the fact that in water the same ribbon took 50 ms instead of 17 ms, so a wiping
  brick working through a wet media will snap noticeably slower than the dry prediction.'
provenance:
  query: bistable beam gripper
  seed: s004
  source: arxiv
  worker: s004
  batch: 4
---

# Antagonistic bistable ribbon flick oscillator

Organism: none, robotic fish tail made of a bistable hair-clip ribbon: HCM body plate, riveted caudal fin, antagonistic pair of bending actuators.

Structure. The same kinked prestressed ribbon used as a whole body, 186 x 65 x 52 mm and 42.5 g with a 0.381 mm film plate and a riveted 0.191 mm caudal fin, carrying an antagonistic pair of bending actuators bonded either side of the core end; a second version replaces them with an onboard servo horn through a silicone waterproof layer, at 215 x 45 x 120 mm and 125 g with 0.762 mm and 0.127 mm films.

Function. Repeated fast flicks from a slow, weak prime mover. The pneumatic version flapped its tail at about 1200 deg/s and swam 1.40 BL/s (26.54 cm/s) while a monostable plastic sheet of the same material, same weight (41.6 g against 42.5 g) and same actuators reached only 340 deg/s and 0.69 BL/s (13.10 cm/s); the servo version reached 2.03 BL/s (43.6 cm/s) at a 3 Hz tail beat with a 20.1 cm/s2 start.

Mechanism. Each actuator in turn pushes the core end past the ribbon's energy barrier, so the structure lurches through snap-through and the far end swings to the mirrored state; alternating the pair turns one bistable element into an oscillator at six snaps per 3 Hz cycle. The asymmetric waveform (fast snap, slower reset) matters because drag goes as v squared, so the quick half-stroke carries most of the thrust. Beyond 1.3 Hz the ribbon must be re-cocked within the shorter period, which is why the required pressure doubles from 150 kPa to 300 kPa going from 1.3 to 2.5 Hz.

Scale: organism 186 to 215 mm; proposed brick 60 to 180 mm.

Other print evidence (not FDM):
- Hollow 3D-printed fish head carrying battery, controller and servo, process unstated, Xiong et al. 2022

References:
- Pre-stressed Bi-stable Hair Clip Mechanism for Faster Swimming Robots (2022), arXiv:2206.14867

Notes. This card is the DRIVE pattern for the same ribbon as the previous card, kept separate because a template has to specify the actuator pair, frequency and pressure, not just the geometry - merge the two if the library prefers one brick per structure. Measured values recorded: 1200 vs 340 deg/s, 1.40 BL/s (26.54 cm/s) vs 0.69 BL/s (13.10 cm/s) at 150 kPa and 1.3 Hz, 300 kPa at 2.5 Hz, 2.03 BL/s (43.6 cm/s) at 3 Hz, 20.1 cm/s2 start, 554 cm circle in 12.7 s, weights 42.5 and 41.6 g, 125 g, snap times 40-68 ms. fdm_evidence empty on purpose: nothing snap-active in either robot was printed (film plates and rivets; the head's print process is unstated, so it goes to other_print_evidence). Why it is interesting for this gripper: the flick waveform is an impulsive stroke, which is what scraping or brushing needs (high tip velocity, low duty on the surface) from a weak compliant actuator, and the fin-to-body thickness ratio is a direct grading rule for a printed bristle-bearing lamella. Overlap: shares tip_bistable territory (flytrap and prestressed-ribbon snap-pinch sources already there) and relates to return_strip in the sense that it recycles the release event rather than damping it out; the honeycomb bimodal-stiffness wrist brick is the nearest existing 'buckling as a feature' precedent, but that one uses buckling for stiffness switching, not for a timed flick. print_scale_mm 60-180 mm keeps the source length at the top and a fingertip flick element at the bottom; at 60 mm the source's Eq. 3 predicts an absolute snap time a few times shorter than the measured 40 ms for the same material. Main doubt: cycle life and the fact that in water the same ribbon took 50 ms instead of 17 ms, so a wiping brick working through a wet media will snap noticeably slower than the dry prediction.
