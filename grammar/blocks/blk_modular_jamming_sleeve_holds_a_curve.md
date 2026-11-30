---
id: blk_modular_jamming_sleeve_holds_a_curve
name: Modular jamming sleeve holds a curve
organism: Serpentes (snakes) - the source builds a snake-like robot and names no organism;
  the organic basis of holding a bent posture while advancing is body-wall muscle
  bracing with ventral-scale purchase, and the scale part is already carded as Snake
  ventral scales, so the analogy here is mine
structure: 'Discrete jamming modules set along a tendon-steered continuum: each module
  is a bundle of longitudinal fibres (or a stack of layers) sealed in its own sheath
  and threaded by the drive tendons, so stiffness can be switched on segment by segment.
  The thesis relative of this card is the same idea in three bolt-together segments
  joined by a printed connector, with a spool-and-stepper actuator at the base and
  the arm length extendable by adding segments.'
function: 'A snake braces the parts of its body it has already placed while feeding
  new length forward, so it can push through a confined passage without leaning on
  the walls. A cleaning tool wants the same thing: reach around or into a curved or
  concave surface, then hold that shape while brushing or wiping, without needing
  the environment to prop the arm up.'
mechanism: Unjammed, the fibres or layers slide and the module steers easily under
  the tendons; jammed, its sheath constrains the stack and inter-element friction
  raises local bending stiffness, so that segment stops conforming and starts holding.
  The controller drives the insertion (advance) motion and the module-jamming motion
  independently, which is what lets the robot keep a shape while still growing along
  its path. Comparative tests against a plain tendon-driven snake robot show it relies
  significantly less on surrounding contact to maintain shape.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Tendon-driven variable-stiffness arm segments with layer jamming, compliant main
  structure, connector and base spool actuator, built in lab; the thesis names a 3D
  printer and a laser cutter among its tools but the excerpt available to me does
  not tie a given part to a filament process, Ouyang 2019
actuation:
- tendon
- servo
- vacuum
parameters:
- name: segments_per_arm
  min: 3
  max: 6
  unit: count
  note: three modules in the thesis, extendable by adding segments; module count is
    what makes the lock addressable
- name: module_length
  min: 30
  max: 60
  unit: mm
  note: proposal; a shorter module gives a finer held curve and a stiffer chain
- name: fibre_diameter
  min: 1.5
  max: 3.0
  unit: mm
  note: taken from the fibre-jamming family (Liow 2023) since this source states no
    geometry
- name: jam_vacuum_pressure
  min: 0
  max: 50
  unit: kPa below atmospheric
  note: family value; the tendon-only variant above (radial cord lock) can replace
    it
- name: sheath_wall_thickness
  min: 0.6
  max: 1.6
  unit: mm
  note: proposal; must seal against vacuum yet stay soft enough to clamp the bundle
- name: tendon_offset_from_neutral_axis
  min: 3
  max: 10
  unit: mm
  note: proposal; sets steering moment per unit tendon travel, two antagonistic pairs
    per the thesis
references:
- doi: 10.1109/tmech.2025.3568801
  arxiv: '2501.02410'
  title: 'JammingSnake: A follow-the-leader continuum robot with variable stiffness
    based on fiber jamming'
  year: 2025
  resolved: true
- doi: null
  arxiv: '1912.04473'
  title: Development of a Tendon Driven Variable Stiffness Continuum Robot with Layer
    Jamming
  year: 2019
  resolved: true
tags:
- lock
- stiffen
- reach
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: log_spiral and vertebra give the bendable chain and jamming_string
  / Compliant-bead jamming hinge give a jammed joint, but nothing in the library makes
  the lock ADDRESSABLE PER SEGMENT along one finger or probe. That is the brick worth
  having - a wiping tool that curls around a dome, locks the distal segments to hold
  the curve and keeps the proximal ones soft. Evidence is thin: 2501.02410 is abstract-only
  (no text_file, no fabrication or dimensions reported) and the thesis full text I
  received is cut at 20 k characters, ending before its chapter 2 fabrication detail,
  so its stiffness-ratio-versus-vacuum results could not be read and are not quoted.
  No print evidence is claimed for either source.'
provenance:
  query: tendon jamming
  seed: j004
  source: arxiv
  worker: j004
  batch: 3
---

# Modular jamming sleeve holds a curve

Organism: Serpentes (snakes) - the source builds a snake-like robot and names no organism; the organic basis of holding a bent posture while advancing is body-wall muscle bracing with ventral-scale purchase, and the scale part is already carded as Snake ventral scales, so the analogy here is mine.

Structure. Discrete jamming modules set along a tendon-steered continuum: each module is a bundle of longitudinal fibres (or a stack of layers) sealed in its own sheath and threaded by the drive tendons, so stiffness can be switched on segment by segment. The thesis relative of this card is the same idea in three bolt-together segments joined by a printed connector, with a spool-and-stepper actuator at the base and the arm length extendable by adding segments.

Function. A snake braces the parts of its body it has already placed while feeding new length forward, so it can push through a confined passage without leaning on the walls. A cleaning tool wants the same thing: reach around or into a curved or concave surface, then hold that shape while brushing or wiping, without needing the environment to prop the arm up.

Mechanism. Unjammed, the fibres or layers slide and the module steers easily under the tendons; jammed, its sheath constrains the stack and inter-element friction raises local bending stiffness, so that segment stops conforming and starts holding. The controller drives the insertion (advance) motion and the module-jamming motion independently, which is what lets the robot keep a shape while still growing along its path. Comparative tests against a plain tendon-driven snake robot show it relies significantly less on surrounding contact to maintain shape.

Scale: organism 10 to 25 mm; proposed brick 30 to 90 mm.

Other print evidence (not FDM):
- Tendon-driven variable-stiffness arm segments with layer jamming, compliant main structure, connector and base spool actuator, built in lab; the thesis names a 3D printer and a laser cutter among its tools but the excerpt available to me does not tie a given part to a filament process, Ouyang 2019

References:
- JammingSnake: A follow-the-leader continuum robot with variable stiffness based on fiber jamming (2025), doi:10.1109/tmech.2025.3568801
- Development of a Tendon Driven Variable Stiffness Continuum Robot with Layer Jamming (2019), arXiv:1912.04473

Notes. Overlap: log_spiral and vertebra give the bendable chain and jamming_string / Compliant-bead jamming hinge give a jammed joint, but nothing in the library makes the lock ADDRESSABLE PER SEGMENT along one finger or probe. That is the brick worth having - a wiping tool that curls around a dome, locks the distal segments to hold the curve and keeps the proximal ones soft. Evidence is thin: 2501.02410 is abstract-only (no text_file, no fabrication or dimensions reported) and the thesis full text I received is cut at 20 k characters, ending before its chapter 2 fabrication detail, so its stiffness-ratio-versus-vacuum results could not be read and are not quoted. No print evidence is claimed for either source.
