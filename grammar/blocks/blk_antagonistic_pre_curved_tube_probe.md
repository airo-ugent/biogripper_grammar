---
id: blk_antagonistic_pre_curved_tube_probe
name: Antagonistic pre-curved tube probe
organism: 'Robotics analogue of a snake spine: antagonistic pre-shaped superelastic
  tube pair (no single organism)'
structure: Two or more pre-curved elastic tubes nested one inside another so they
  can slide and rotate relative to each other along a shared axis, constrained by
  notches and cut ends, running inside a low-friction sheath and driven only at the
  base.
function: Gives a needle-thin, continuously varying 3D shape and an approach angle
  a straight instrument cannot produce, which suits low-force aiming tasks in a tight
  cavity - delivering a small pad or a probe tip into a gap where a bending segment
  would be too fat.
mechanism: 'Each tube wants to return to its own arc; sliding and rotating the pair
  at the base trades exposed arc length against arc orientation, and the stack settles
  into the three-dimensional equilibrium shape where the two curvatures balance. Changing
  bend radius therefore requires changing the exposed relative length of the tubes,
  so translation and bending are coupled and cannot be set independently as they can
  in a push-pull backbone. The tiny tube-to-tube contact area caps the tip force at
  about a newton, and the chapter draws the tradeoff explicitly: this class keeps
  the smallest diameter, the backbone classes keep the load.'
bio_scale_mm:
- 2.0
- 10.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- other
parameters:
- name: tube/rod outer diameter
  min: 3
  max: 10
  unit: mm
  note: PROPOSED for printed rods; the source's superelastic tube diameter was stripped
    from the text
- name: pre-curvature radius of member
  min: 30
  max: 150
  unit: mm
  note: PROPOSED; set by heat-forming the printed rod
- name: bending segment length
  min: 20
  max: 80
  unit: mm
  note: PROPOSED
- name: slide stroke
  min: 0
  max: 60
  unit: mm
  note: length change is mandatory for this class, unlike push-pull backbones
- name: rotate angle
  min: 0
  max: 360
  unit: deg
  note: sets the bending azimuth
- name: number of antagonistic pairs
  min: 1
  max: 2
  unit: count
  note: PROPOSED
- name: sheath inner diameter
  min: 4
  max: 12
  unit: mm
  note: PROPOSED; also the friction interface
- name: usable tip force
  min: 0.0
  max: 1.0
  unit: N
  note: chapter states this class is for needle-type work, generally smaller than
    1 N
references:
- doi: 10.1142/9789813232266_0008
  arxiv: '1906.04852'
  title: Snake-Like Robots for Minimally Invasive, Single Port, and Intraluminal Surgeries
  year: 2019
  resolved: true
tags:
- reach
confidence: 0.35
status: verified
restricted: false
notes: 'CAVEAT FOR CURATOR: not an anatomy - a robot architecture catalogued in the
  snake-robot chapter, included because this batch''s class definition names concentric-tube
  and continuum probes. It may be better kept as a design-rule card (diameter buys
  reach, backbones buy force) than as a brick. FDM DOUBT: the source device is superelastic
  NiTi tubing, which our process cannot make; a printed version means heat-set pre-curved
  PETG rods sliding in a printed sheath, which reproduces the kinematics only roughly
  and will suffer stick-slip hysteresis at the contacts, hence the low confidence.
  The <1 N ceiling also makes it a poor carrier for contact wiping or scraping loads,
  so I would only use it as an aiming/inspection brick. SCALES: bio_scale_mm is the
  probe envelope rather than an organism''s functional unit and is my own estimate;
  print_scale_mm chosen so one probe prints as a 60-150 mm rod pair with base slides.
  PRINTING: no print evidence in this seed.'
provenance:
  query: snake robot confined spaces
  seed: s138
  source: arxiv
  worker: s138
  batch: 1
---

# Antagonistic pre-curved tube probe

Organism: Robotics analogue of a snake spine: antagonistic pre-shaped superelastic tube pair (no single organism).

Structure. Two or more pre-curved elastic tubes nested one inside another so they can slide and rotate relative to each other along a shared axis, constrained by notches and cut ends, running inside a low-friction sheath and driven only at the base.

Function. Gives a needle-thin, continuously varying 3D shape and an approach angle a straight instrument cannot produce, which suits low-force aiming tasks in a tight cavity - delivering a small pad or a probe tip into a gap where a bending segment would be too fat.

Mechanism. Each tube wants to return to its own arc; sliding and rotating the pair at the base trades exposed arc length against arc orientation, and the stack settles into the three-dimensional equilibrium shape where the two curvatures balance. Changing bend radius therefore requires changing the exposed relative length of the tubes, so translation and bending are coupled and cannot be set independently as they can in a push-pull backbone. The tiny tube-to-tube contact area caps the tip force at about a newton, and the chapter draws the tradeoff explicitly: this class keeps the smallest diameter, the backbone classes keep the load.

Scale: organism 2 to 10 mm; proposed brick 60 to 150 mm.

References:
- Snake-Like Robots for Minimally Invasive, Single Port, and Intraluminal Surgeries (2019), doi:10.1142/9789813232266_0008

Notes. CAVEAT FOR CURATOR: not an anatomy - a robot architecture catalogued in the snake-robot chapter, included because this batch's class definition names concentric-tube and continuum probes. It may be better kept as a design-rule card (diameter buys reach, backbones buy force) than as a brick. FDM DOUBT: the source device is superelastic NiTi tubing, which our process cannot make; a printed version means heat-set pre-curved PETG rods sliding in a printed sheath, which reproduces the kinematics only roughly and will suffer stick-slip hysteresis at the contacts, hence the low confidence. The <1 N ceiling also makes it a poor carrier for contact wiping or scraping loads, so I would only use it as an aiming/inspection brick. SCALES: bio_scale_mm is the probe envelope rather than an organism's functional unit and is my own estimate; print_scale_mm chosen so one probe prints as a 60-150 mm rod pair with base slides. PRINTING: no print evidence in this seed.
