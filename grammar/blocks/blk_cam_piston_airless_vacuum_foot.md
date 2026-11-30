---
id: blk_cam_piston_airless_vacuum_foot
name: Cam-piston airless vacuum foot
organism: none; suction foot (cam-driven pusher array) of an airless adsorption window-cleaning
  robot
structure: A sealed cup whose wall carries ten symmetrically distributed pusher units,
  each a piston push-rod whose top roller rides a grooved cam driven through a chain.
  Rising push rods pull negative pressure inside the closed cavity; a relief valve
  re-equalises the cavity on the return stroke.
function: Holds a glazing robot on vertical glass with no vacuum pump, no external
  air source and no power tether, which is the whole point of the design. Pumping
  continuously while the machine travels keeps adsorption-force fluctuation inside
  the safety threshold the authors tested.
mechanism: Locomotion turns the groove cam, so each push-rod roller follows a periodic
  undulation and reciprocates its piston in a closed cavity. The rising stroke increases
  cavity volume and draws the vacuum (19.8 mm of stroke gives a vacuum equivalent
  to 62.38 kPa with ten units engaged); the descending stroke vents through a relief
  valve. Because the units are phased around the cup, some units are always near peak
  suction, so the holding force ripples far less than a single piston would give.
bio_scale_mm:
- 19.8
- 19.8
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: push-rod stroke
  min: 19.8
  max: 19.8
  unit: mm
  note: reported by the source (single pusher unit)
- name: equivalent vacuum
  min: 62.38
  max: 62.38
  unit: kPa
  note: reported, with 10 pusher units adhered to glass
- name: pusher units per foot
  min: 10
  max: 10
  unit: count
  note: reported, symmetrically distributed around the cup
- name: foot cup diameter
  min: 30
  max: 60
  unit: mm
  note: proposed; the source gives no cup or robot dimensions
- name: piston bore
  min: 4
  max: 10
  unit: mm
  note: proposed; must stay above the smallest FDM bore that can hold a seal
- name: piston-to-wall clearance
  min: 0.2
  max: 0.6
  unit: mm
  note: proposed; printed airtightness is the dominant risk
- name: cam groove lift
  min: 10
  max: 20
  unit: mm
  note: proposed, matched to the reported 19.8 mm stroke
- name: relief-valve opening pressure
  min: null
  max: null
  unit: kPa
  note: not reported; must re-equalise near atmospheric on the down-stroke
references:
- doi: 10.1117/12.3075667
  arxiv: null
  title: Study of an airless adsorption window-cleaning robot
  year: 2025
  resolved: true
tags:
- adhere
- clean
- reach
confidence: 0.3
status: verified
restricted: false
notes: 'Measured values the source reports: 19.8 mm push-rod stroke; vacuum equivalent
  to 62.38 kPa with 10 symmetrically distributed pusher units engaged; prototype achieved
  linear travel on glass with no external air source or power line, adsorption-force
  fluctuation within the safety threshold (threshold value not quantified). Only the
  SPIE abstract is in this seed''s hits file (no text_file), so nothing beyond it
  is claimed. No print of any process is reported, so the class gate FDM evidence
  decides is NOT satisfied. print_scale_mm 30-60 mm is my proposal for a gripper foot
  that can ring 8-12 printed pistons, not a size from the source; bio_scale_mm 19.8
  x 19.8 is the device''s own push-rod stroke because there is no organism, and it
  carries the only reported dimension rather than a zero placeholder. Class-fit caveat:
  this is an adsorption foot, not a scraper or squeegee, so it may belong to this
  batch''s adhesion-and-friction-without-vacuum class, where it also fails the FDM
  gate. Overlap: no existing brick is an adsorption foot - the nearest are pad_pocket
  (a tactile-sensor pocket, not a pump) and pad_core or pad_plain (passive compliant
  pads); the new content is a motion-driven vacuum pump built into a tip, which on
  a gripper could be fired by jaw closure (host_jaw) instead of a cam chain. Low confidence:
  a printed sliding piston that stays airtight over many cycles is the unproven part.'
provenance:
  query: window cleaning robot squeegee
  seed: k006
  source: s2
  worker: k006
  batch: 4
---

# Cam-piston airless vacuum foot

Organism: none; suction foot (cam-driven pusher array) of an airless adsorption window-cleaning robot.

Structure. A sealed cup whose wall carries ten symmetrically distributed pusher units, each a piston push-rod whose top roller rides a grooved cam driven through a chain. Rising push rods pull negative pressure inside the closed cavity; a relief valve re-equalises the cavity on the return stroke.

Function. Holds a glazing robot on vertical glass with no vacuum pump, no external air source and no power tether, which is the whole point of the design. Pumping continuously while the machine travels keeps adsorption-force fluctuation inside the safety threshold the authors tested.

Mechanism. Locomotion turns the groove cam, so each push-rod roller follows a periodic undulation and reciprocates its piston in a closed cavity. The rising stroke increases cavity volume and draws the vacuum (19.8 mm of stroke gives a vacuum equivalent to 62.38 kPa with ten units engaged); the descending stroke vents through a relief valve. Because the units are phased around the cup, some units are always near peak suction, so the holding force ripples far less than a single piston would give.

Scale: organism 19.8 to 19.8 mm; proposed brick 30 to 60 mm.

References:
- Study of an airless adsorption window-cleaning robot (2025), doi:10.1117/12.3075667

Notes. Measured values the source reports: 19.8 mm push-rod stroke; vacuum equivalent to 62.38 kPa with 10 symmetrically distributed pusher units engaged; prototype achieved linear travel on glass with no external air source or power line, adsorption-force fluctuation within the safety threshold (threshold value not quantified). Only the SPIE abstract is in this seed's hits file (no text_file), so nothing beyond it is claimed. No print of any process is reported, so the class gate FDM evidence decides is NOT satisfied. print_scale_mm 30-60 mm is my proposal for a gripper foot that can ring 8-12 printed pistons, not a size from the source; bio_scale_mm 19.8 x 19.8 is the device's own push-rod stroke because there is no organism, and it carries the only reported dimension rather than a zero placeholder. Class-fit caveat: this is an adsorption foot, not a scraper or squeegee, so it may belong to this batch's adhesion-and-friction-without-vacuum class, where it also fails the FDM gate. Overlap: no existing brick is an adsorption foot - the nearest are pad_pocket (a tactile-sensor pocket, not a pump) and pad_core or pad_plain (passive compliant pads); the new content is a motion-driven vacuum pump built into a tip, which on a gripper could be fired by jaw closure (host_jaw) instead of a cam chain. Low confidence: a printed sliding piston that stays airtight over many cycles is the unproven part.
