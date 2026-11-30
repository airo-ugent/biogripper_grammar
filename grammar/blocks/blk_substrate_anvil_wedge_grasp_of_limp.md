---
id: blk_substrate_anvil_wedge_grasp_of_limp
name: Substrate-anvil wedge grasp of limp sheets
organism: Homo sapiens (bracing a sheet against the environment while pinching)
structure: A thin wedge-tipped finger whose flat underside runs on the supporting
  surface, so the table plane becomes the opposing contact; Borras et al. count such
  environmental contacts as grasps for nonrigid objects and Dong et al. build whole
  strategies on them.
function: Picks up or drags a limp sheet, paper or cloth that no free-space pinch
  can catch, and lets the substrate do half the clamping work.
mechanism: The wedge slips into the gap between sheet and support and presses the
  sheet against the plane, so the reaction of the substrate replaces the second jaw
  and a small closing force is enough to nip the material. Once nipped, the sheet
  can be traced along an edge or dragged flat while the wedge rides on the surface.
  The controlling geometry is a sharp but flexible leading edge plus a bearing face
  long enough not to dig in, the same constraint a wiping brick meets on a curved
  or concave surface.
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: wedge leading thickness
  min: 0.2
  max: 1.2
  unit: mm
  note: proposed; thin enough to enter the gap under a laid-flat sheet
- name: wedge included angle
  min: 10
  max: 35
  unit: deg
  note: proposed; shallow angles slip under, steep ones scoop and tear
- name: anvil face length
  min: 10
  max: 40
  unit: mm
  note: proposed; bearing length that rides on the substrate
- name: anvil face width
  min: 5
  max: 20
  unit: mm
  note: proposed; contact width pressed against the substrate plane
- name: attack angle to surface
  min: 0
  max: 15
  unit: deg
  note: proposed; clearance needed to slide under rather than lift
- name: nip depth into the sheet
  min: 2
  max: 10
  unit: mm
  note: proposed; how much media the wedge captures against the plane
references:
- doi: null
  arxiv: '1906.08202'
  title: A Grasping-centered Analysis for Cloth Manipulation
  year: 2019
  resolved: true
- doi: null
  arxiv: '2605.11714'
  title: Introducing Environmental Constraints to Grasping Strategies for Paper-Like
    Flexible Materials Using a Soft Gripper
  year: 2026
  resolved: true
tags:
- grasp
- wipe
- reach
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'The mechanisms are reported (Dong et al. systematically exploit environmental
  constraints to grasp paper-like sheets with a universal soft gripper; the review''s
  underactuated gripper that pinches and clamps edges and corners of flat cloth lying
  on a table, and its three-fingered hand that slides flat on cloth palm-down) but
  no printed geometry is, so every mm and deg value is proposed for a TPU or PLA tip
  wedge and both evidence lists are empty. bio_scale_mm [15,60] is the human fingertip-plus-contact-zone
  envelope, not a reported figure. Strongest fit to the wiping brief: on a concave
  surface the surface is the anvil. Overlaps host_jaw and the reach class; differs
  from card 3, which switches friction, because here the environment supplies the
  opposing force.'
provenance:
  query: cloth grasping gripper
  seed: s177
  source: arxiv
  worker: s177
  batch: 1
---

# Substrate-anvil wedge grasp of limp sheets

Organism: Homo sapiens (bracing a sheet against the environment while pinching).

Structure. A thin wedge-tipped finger whose flat underside runs on the supporting surface, so the table plane becomes the opposing contact; Borras et al. count such environmental contacts as grasps for nonrigid objects and Dong et al. build whole strategies on them.

Function. Picks up or drags a limp sheet, paper or cloth that no free-space pinch can catch, and lets the substrate do half the clamping work.

Mechanism. The wedge slips into the gap between sheet and support and presses the sheet against the plane, so the reaction of the substrate replaces the second jaw and a small closing force is enough to nip the material. Once nipped, the sheet can be traced along an edge or dragged flat while the wedge rides on the surface. The controlling geometry is a sharp but flexible leading edge plus a bearing face long enough not to dig in, the same constraint a wiping brick meets on a curved or concave surface.

Scale: organism 15 to 60 mm; proposed brick 25 to 60 mm.

References:
- A Grasping-centered Analysis for Cloth Manipulation (2019), arXiv:1906.08202
- Introducing Environmental Constraints to Grasping Strategies for Paper-Like Flexible Materials Using a Soft Gripper (2026), arXiv:2605.11714

Notes. The mechanisms are reported (Dong et al. systematically exploit environmental constraints to grasp paper-like sheets with a universal soft gripper; the review's underactuated gripper that pinches and clamps edges and corners of flat cloth lying on a table, and its three-fingered hand that slides flat on cloth palm-down) but no printed geometry is, so every mm and deg value is proposed for a TPU or PLA tip wedge and both evidence lists are empty. bio_scale_mm [15,60] is the human fingertip-plus-contact-zone envelope, not a reported figure. Strongest fit to the wiping brief: on a concave surface the surface is the anvil. Overlaps host_jaw and the reach class; differs from card 3, which switches friction, because here the environment supplies the opposing force.
