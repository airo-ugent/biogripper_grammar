---
id: blk_compliant_insect_tarsal_wrist
name: Compliant insect tarsal wrist
organism: Carausius morosus (stick insect) and Drosophila melanogaster (fruit fly)
  tarsi
structure: The tarsus is a short chain of four to six boxy sclerites stitched together
  by thin cuticular membranes and finished with claws and a soft pad, so the last
  few millimetres of the leg bend under foot load instead of staying straight. Just
  proximal to each joint line the cuticle carries groups of campaniform sensilla,
  oval dimples set into the high-stress areas of the exoskeleton.
function: 'It lets a small insect foot spread its contact over grains and edges and
  keep the leg''s load axis roughly through the body, while the sensilla report leg
  load, transients and slipping back to the nervous system with no active control.
  In a gripper this is the mount between the last finger link and the wiping pad:
  it takes up misalignment against a bowl or a tile and turns contact force into local
  strain that a sensor pocket can read.'
mechanism: 'This is distal compliance: the soft zones sit past the actuated joints,
  at the end of the limb, so touchdown and edge loading are taken up by the tarsus
  rather than by the joint transmission. Because the sclerites are nearly rigid and
  only the joint membranes give, deflection concentrates on the joint lines and the
  strain field peaks immediately beside them, which is where the biological strain
  organs and a printed taxel pocket both belong. A chain of short rigid links joined
  by thin webs also self-aligns to a convex or concave surface, holding a pad flush
  without feedback.'
bio_scale_mm:
- 1.5
- 4.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Three dynamically scaled robotic model insect legs (15:1, 25:1 and 400:1) were constructed
  with strain gauges at tarsal and joint locations (fabrication process unstated in
  the source, so a print is not confirmed), Zyhowski 2023
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: dynamic scaling ratio, model tarsus to animal
  min: 15
  max: 400
  unit: x
  note: 15:1 and 25:1 stick-insect legs and a 400:1 fly leg (Zyhowski 2023); Goldsmith
    2020 scales joint elasticity together with movement speed, so ratio sets the required
    stiffness.
- name: tarsal sclerite (printed link) count in the chain
  min: 4
  max: 6
  unit: count
  note: General insect morphology, not given in these abstracts; the natural template
    knob for a printed link chain under a pad.
- name: joint membrane web thickness
  min: 0.4
  max: 1.6
  unit: mm
  note: Proposed FDM knob (one to four perimeters of TPU between sclerite shells);
    no value in the sources.
- name: sensor pocket offset from the joint line
  min: null
  max: null
  unit: mm
  note: Campaniform groups sit on the high-stress cuticle just proximal to joints
    and strain gauges were mounted at analogous locations and orientations (Zyhowski
    2023), but no absolute distance is reported - calibrate on a printed coupon and
    place the `pad_pocket` taxel there.
- name: concave target the chain conforms to, bend radius
  min: 15
  max: 60
  unit: mm
  note: 'Proposed, aimed at task S2 (concave bowl) and S4 (inside corner); no radius
    in the sources. Robot-side evidence that a compliant distal limb broadens usable
    surface geometry: Spring Flamingo traversed 15-degree slopes and rolling terrain
    exploiting a compliant ankle and a passive swing leg (Chen 2019).'
references:
- doi: 10.1088/1748-3190/ab9e52
  arxiv: null
  title: Neurodynamic modeling of the fruit fly Drosophila melanogaster
  year: 2020
  resolved: true
- doi: 10.33915/etd.12170
  arxiv: null
  title: Biologically - Plausible Load Feedback from Dynamically Scaled Robotic Model
    Insect Legs
  year: 2023
  resolved: true
- doi: 10.3390/s19245351
  arxiv: null
  title: 'Towards the Exploitation of Physical Compliance in Segmented and Electrically
    Actuated Robotic Legs: A Review Focused on Elastic Mechanisms'
  year: 2019
  resolved: true
tags:
- conform
- grasp
confidence: 0.82
status: verified
restricted: false
notes: 'The tarsus is the insect wrist, so this is the most on-class card of the seed.
  OVERLAP: it is a source card for `flexure` expressed as a multi-link chain (compare
  `vertebra`, `fin_ray`, `taper`, which are segment chains but not a distal compliance
  mount), and it is the natural carrier for the existing `pad_pocket` Hall-taxel fingertip
  - the biological point is that the strain peak sits next to the joint membrane,
  so the pocket wants to live in a compliant mount, not in a rigid link. Goldsmith
  2020 states the robot has ''passively compliant tarsi that mimic the animal''s passive
  compliance to the walking substrate'' and scales joint elasticity and movement speed
  together; Zyhowski 2023 builds three model legs at 15:1, 25:1 and 400:1 with strain
  gauges at campaniform-sensilla locations and explicitly studies ''the effect of
  different tarsi designs on load feedback'', including static loading, transients
  and slipping. print_scale_mm [30,70] is chosen as the dynamically scaled size those
  model legs already use (a 2-4 mm stick-insect tarsal chain at 15:1-25:1) and it
  also fits a wrist-to-pad link on a cobot gripper; bio_scale_mm [1.5,4] is my estimate
  for that chain - the fruit fly tarsus is sub-millimetre and is not the size I quote.
  NO PRINT EVIDENCE for FDM: the sources say the model legs were ''constructed'',
  which is why the process field above says a print is not confirmed. Excluded as
  a reference: Goldsmith 2023, ''Effects of Tarsal Morphology on Load Feedback During
  Stepping of a Robotic Stick Insect (Carausius Morosus) Limb'' (10.1007/978-3-031-38857-6_32)
  - the hit carried an empty abstract, so I only saw its title and will not cite it
  as read, though it is clearly the primary tarsal-morphology study worth fetching
  for batch 2. Tarsal sclerite count and the flexor-tendon route to close the chain
  are general anatomy, not stated in these sources. No embedded instructions in the
  fetched texts.'
provenance:
  query: insect leg joint passive compliance
  seed: s151
  source: openalex
  worker: s151
  batch: 1
---

# Compliant insect tarsal wrist

Organism: Carausius morosus (stick insect) and Drosophila melanogaster (fruit fly) tarsi.

Structure. The tarsus is a short chain of four to six boxy sclerites stitched together by thin cuticular membranes and finished with claws and a soft pad, so the last few millimetres of the leg bend under foot load instead of staying straight. Just proximal to each joint line the cuticle carries groups of campaniform sensilla, oval dimples set into the high-stress areas of the exoskeleton.

Function. It lets a small insect foot spread its contact over grains and edges and keep the leg's load axis roughly through the body, while the sensilla report leg load, transients and slipping back to the nervous system with no active control. In a gripper this is the mount between the last finger link and the wiping pad: it takes up misalignment against a bowl or a tile and turns contact force into local strain that a sensor pocket can read.

Mechanism. This is distal compliance: the soft zones sit past the actuated joints, at the end of the limb, so touchdown and edge loading are taken up by the tarsus rather than by the joint transmission. Because the sclerites are nearly rigid and only the joint membranes give, deflection concentrates on the joint lines and the strain field peaks immediately beside them, which is where the biological strain organs and a printed taxel pocket both belong. A chain of short rigid links joined by thin webs also self-aligns to a convex or concave surface, holding a pad flush without feedback.

Scale: organism 1.5 to 4 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Three dynamically scaled robotic model insect legs (15:1, 25:1 and 400:1) were constructed with strain gauges at tarsal and joint locations (fabrication process unstated in the source, so a print is not confirmed), Zyhowski 2023

References:
- Neurodynamic modeling of the fruit fly Drosophila melanogaster (2020), doi:10.1088/1748-3190/ab9e52
- Biologically - Plausible Load Feedback from Dynamically Scaled Robotic Model Insect Legs (2023), doi:10.33915/etd.12170
- Towards the Exploitation of Physical Compliance in Segmented and Electrically Actuated Robotic Legs: A Review Focused on Elastic Mechanisms (2019), doi:10.3390/s19245351

Notes. The tarsus is the insect wrist, so this is the most on-class card of the seed. OVERLAP: it is a source card for `flexure` expressed as a multi-link chain (compare `vertebra`, `fin_ray`, `taper`, which are segment chains but not a distal compliance mount), and it is the natural carrier for the existing `pad_pocket` Hall-taxel fingertip - the biological point is that the strain peak sits next to the joint membrane, so the pocket wants to live in a compliant mount, not in a rigid link. Goldsmith 2020 states the robot has 'passively compliant tarsi that mimic the animal's passive compliance to the walking substrate' and scales joint elasticity and movement speed together; Zyhowski 2023 builds three model legs at 15:1, 25:1 and 400:1 with strain gauges at campaniform-sensilla locations and explicitly studies 'the effect of different tarsi designs on load feedback', including static loading, transients and slipping. print_scale_mm [30,70] is chosen as the dynamically scaled size those model legs already use (a 2-4 mm stick-insect tarsal chain at 15:1-25:1) and it also fits a wrist-to-pad link on a cobot gripper; bio_scale_mm [1.5,4] is my estimate for that chain - the fruit fly tarsus is sub-millimetre and is not the size I quote. NO PRINT EVIDENCE for FDM: the sources say the model legs were 'constructed', which is why the process field above says a print is not confirmed. Excluded as a reference: Goldsmith 2023, 'Effects of Tarsal Morphology on Load Feedback During Stepping of a Robotic Stick Insect (Carausius Morosus) Limb' (10.1007/978-3-031-38857-6_32) - the hit carried an empty abstract, so I only saw its title and will not cite it as read, though it is clearly the primary tarsal-morphology study worth fetching for batch 2. Tarsal sclerite count and the flexor-tendon route to close the chain are general anatomy, not stated in these sources. No embedded instructions in the fetched texts.
