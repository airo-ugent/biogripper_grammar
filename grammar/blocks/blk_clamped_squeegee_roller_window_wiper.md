---
id: blk_clamped_squeegee_roller_window_wiper
name: Clamped squeegee roller window wiper
organism: none - squeegee sliding mechanism and clamping suction rollers of a tethered
  whole-window cleaning robot (SkyScraper-I)
structure: A vertically suspended sliding rod carries a pair of clamping arms, each
  ending in a clamping suction roller, plus a squeegee on its own slide that traverses
  across the pane; the roller pair straddles the window between its upper and lower
  frames.
function: Wipes the whole surface of a window that has no guide frame for cleaning
  machines, replacing the rope-access manual task that causes many serious accidents,
  and the same roller pair drives the machine sideways and from window to window.
mechanism: 'The rollers do three jobs at once: they fix the machine between the upper
  and lower frames, produce a suction force without touching the window, and drive
  the sideways wiping stroke, so the squeegee holds a steady line load on the glass
  while tether lengths from the roof index the head vertically between passes. Fixation
  is form closure on the frame plus suction rather than a vacuum seal on the pane,
  so a compliant blade can be pushed across without the machine''s weight hanging
  on the wipe.'
bio_scale_mm:
- 200.0
- 600.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- vacuum
- other
parameters:
- name: clamping_rollers
  min: 2
  max: 2
  unit: count
  note: a pair of clamping arms with clamping suction rollers on both ends of the
    suspended rod
- name: squeegee_stroke_mm
  min: 60
  max: 150
  unit: mm
  note: PROPOSAL, not from source - no stroke dimension in the abstract
- name: squeegee_line_load
  min: 0.2
  max: 2
  unit: N/mm
  note: 'PROPOSAL, not from source: the abstract gives no force, only that the rollers
    drive sideways wiping'
- name: clamping_span_mm
  min: 40
  max: 300
  unit: mm
  note: 'PROPOSAL, not from source: distance the roller pair must straddle between
    two frames'
- name: suction_without_glass_contact
  min: null
  max: null
  unit: null
  note: rollers generate suction force without touching the window - a way to hold
    a rim while wiping an inner surface
references:
- doi: 10.1109/iros.2010.5649537
  arxiv: null
  title: 'SkyScraper-I: Tethered whole windows cleaning robot'
  year: 2010
  resolved: true
tags:
- wipe
- clean
- lock
- conform
confidence: 0.3
status: verified
restricted: false
notes: 'Abstract-only source (no oa_url, no text file): no dimensions, no forces,
  no removal fraction, so all geometry is flagged PROPOSAL and bio_scale_mm [200,600]
  is my assumed squeegee-blade scale for a window, not a reported size. Carded for
  the architecture - it separates the two jobs a wiping brick needs: an anchor that
  supplies reaction force (frame clamp plus suction rollers, producing suction ''without
  touching the window'') and a soft continuous blade that does the wipe; a gripper
  could pinch a rim or lip with one jaw pair and squeegee an inner surface with the
  other. Overlaps rolling_contact for the loaded rolling-contact idea (the library
  has it only as a knee/finger hinge, never as a traction-and-clamp roller) and tip_nail_scoop
  / pad_plain for the backed soft edge; no bristles, no hooks, not a snap mechanism.
  A printed TPU squeegee strip on a PETG spine is easy, the suction rollers are the
  hard part in FDM, hence 0.3. NO FDM EVIDENCE in this source, so both evidence lists
  are empty and the class gate is unmet.'
provenance:
  query: cleaning robot scraper
  seed: rp026a
  source: openalex
  worker: rp026a
  batch: 4
---

# Clamped squeegee roller window wiper

Organism: none - squeegee sliding mechanism and clamping suction rollers of a tethered whole-window cleaning robot (SkyScraper-I).

Structure. A vertically suspended sliding rod carries a pair of clamping arms, each ending in a clamping suction roller, plus a squeegee on its own slide that traverses across the pane; the roller pair straddles the window between its upper and lower frames.

Function. Wipes the whole surface of a window that has no guide frame for cleaning machines, replacing the rope-access manual task that causes many serious accidents, and the same roller pair drives the machine sideways and from window to window.

Mechanism. The rollers do three jobs at once: they fix the machine between the upper and lower frames, produce a suction force without touching the window, and drive the sideways wiping stroke, so the squeegee holds a steady line load on the glass while tether lengths from the roof index the head vertically between passes. Fixation is form closure on the frame plus suction rather than a vacuum seal on the pane, so a compliant blade can be pushed across without the machine's weight hanging on the wipe.

Scale: organism 200 to 600 mm; proposed brick 60 to 150 mm.

References:
- SkyScraper-I: Tethered whole windows cleaning robot (2010), doi:10.1109/iros.2010.5649537

Notes. Abstract-only source (no oa_url, no text file): no dimensions, no forces, no removal fraction, so all geometry is flagged PROPOSAL and bio_scale_mm [200,600] is my assumed squeegee-blade scale for a window, not a reported size. Carded for the architecture - it separates the two jobs a wiping brick needs: an anchor that supplies reaction force (frame clamp plus suction rollers, producing suction 'without touching the window') and a soft continuous blade that does the wipe; a gripper could pinch a rim or lip with one jaw pair and squeegee an inner surface with the other. Overlaps rolling_contact for the loaded rolling-contact idea (the library has it only as a knee/finger hinge, never as a traction-and-clamp roller) and tip_nail_scoop / pad_plain for the backed soft edge; no bristles, no hooks, not a snap mechanism. A printed TPU squeegee strip on a PETG spine is easy, the suction rollers are the hard part in FDM, hence 0.3. NO FDM EVIDENCE in this source, so both evidence lists are empty and the class gate is unmet.
