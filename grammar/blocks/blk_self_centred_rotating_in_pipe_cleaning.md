---
id: blk_self_centred_rotating_in_pipe_cleaning
name: Self-centred rotating in-pipe cleaning head
organism: none; in-pipe rehabilitation robot - rotating cleaning/sealing tool held
  on the bore axis by six wheeled legs
structure: A tube-shaped robot frame carries two stations of three wheeled legs, one
  station front and one rear, each set 120 degrees apart, so the six contacts ride
  the pipe wall and hold the body on the bore axis. A rotating tool band sits between
  the two stations, in the manner of a cylindrical robot.
function: Cleans the inside of a fresh-water supply pipe and then presses restoration
  material into a pipe joint, working over the entire 3D in-pipe space from the concave
  interior, which is the surface class a flat-panel gripper tool cannot present itself
  to.
mechanism: 'The leg stations act as a radial bearing: contact geometry, not arm calibration,
  fixes the tool''s working radius, so the spinning band stays concentric with the
  bore as the robot advances and sweeps a full annulus. Because the supports are distributed
  fore and aft, the reaction from the rotating tool is taken in a couple across the
  pipe rather than at a single point, which is what keeps the cutting/cleaning edge
  from wandering off the joint line.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 20.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- other
parameters:
- name: leg_stations
  min: 2
  max: 2
  unit: count
  note: front and rear clusters (abstract)
- name: legs_per_station
  min: 3
  max: 3
  unit: count
  note: three wheeled legs per cluster (abstract)
- name: station_spacing_deg
  min: 120
  max: 120
  unit: deg
  note: legs within a cluster separated 120 degrees (abstract)
- name: cluster_phase_deg
  min: 0
  max: 60
  unit: deg
  note: proposed clocking between the two stations so the six contacts stagger along
    the bore
- name: tool_band_w_mm
  min: 10
  max: 40
  unit: mm
  note: axial width of the rotating cleaning/sealing band; proposed, source gives
    no dimensions
- name: bore_diameter_mm
  min: null
  max: null
  unit: mm
  note: not reported - abstract only, no open-access full text supplied for this hit
- name: radial_contact_force_N
  min: null
  max: null
  unit: N
  note: not reported
references:
- doi: null
  arxiv: '2001.10057'
  title: In-pipe Robotic System for Pipe-joint Rehabilitation in Fresh Water Pipes
  year: 2019
  resolved: true
tags:
- clean
- scrape
- conform
- wrap
- reach
confidence: 0.3
status: verified
restricted: false
notes: 'ABSTRACT-ONLY card: this hit has no text_file and I could not fetch, so everything
  above the abstract is a reading of three sentences and no measured value is reported
  anywhere in it (no force, no diameter, no speed). bio_scale_mm is [0,0] because
  there is no organism and the source gives no size at all; print_scale_mm 20-100
  mm is my proposal for a gripper-held annular scraper/brush ring sized for small
  bores up to about 100 mm, printed as 2 or 3 arc segments so it can spring into a
  bore. FDM EVIDENCE: none - the abstract says nothing about fabrication, so both
  evidence lists are empty and the class gate fails outright; confidence 0.3. VALUE
  for this batch: it is the only hit in the seed that works on a concave interior,
  and its self-centring-by-three-point-radial-support idea is the transferable part
  for an inside-corner/inside-bore wedge tip (a printed wedge tip carried on a spring-centred
  ring instead of a rigidly positioned arm). OVERLAP: pad_bristle (annular bristle
  band) and tip_nail_scoop (leading wedge edge) are the closest bricks; no existing
  brick covers a self-centred bore tool. Hits file dates this arxiv id 2001.10057
  to 2019; the id prefix suggests a 2020 submission year, so I copied the year from
  the hits file as instructed and flag the mismatch.'
provenance:
  query: robotic cleaning tool
  seed: k002
  source: arxiv
  worker: k002
  batch: 4
---

# Self-centred rotating in-pipe cleaning head

Organism: none; in-pipe rehabilitation robot - rotating cleaning/sealing tool held on the bore axis by six wheeled legs.

Structure. A tube-shaped robot frame carries two stations of three wheeled legs, one station front and one rear, each set 120 degrees apart, so the six contacts ride the pipe wall and hold the body on the bore axis. A rotating tool band sits between the two stations, in the manner of a cylindrical robot.

Function. Cleans the inside of a fresh-water supply pipe and then presses restoration material into a pipe joint, working over the entire 3D in-pipe space from the concave interior, which is the surface class a flat-panel gripper tool cannot present itself to.

Mechanism. The leg stations act as a radial bearing: contact geometry, not arm calibration, fixes the tool's working radius, so the spinning band stays concentric with the bore as the robot advances and sweeps a full annulus. Because the supports are distributed fore and aft, the reaction from the rotating tool is taken in a couple across the pipe rather than at a single point, which is what keeps the cutting/cleaning edge from wandering off the joint line.

Scale: organism 0 to 0 mm; proposed brick 20 to 100 mm.

References:
- In-pipe Robotic System for Pipe-joint Rehabilitation in Fresh Water Pipes (2019), arXiv:2001.10057

Notes. ABSTRACT-ONLY card: this hit has no text_file and I could not fetch, so everything above the abstract is a reading of three sentences and no measured value is reported anywhere in it (no force, no diameter, no speed). bio_scale_mm is [0,0] because there is no organism and the source gives no size at all; print_scale_mm 20-100 mm is my proposal for a gripper-held annular scraper/brush ring sized for small bores up to about 100 mm, printed as 2 or 3 arc segments so it can spring into a bore. FDM EVIDENCE: none - the abstract says nothing about fabrication, so both evidence lists are empty and the class gate fails outright; confidence 0.3. VALUE for this batch: it is the only hit in the seed that works on a concave interior, and its self-centring-by-three-point-radial-support idea is the transferable part for an inside-corner/inside-bore wedge tip (a printed wedge tip carried on a spring-centred ring instead of a rigidly positioned arm). OVERLAP: pad_bristle (annular bristle band) and tip_nail_scoop (leading wedge edge) are the closest bricks; no existing brick covers a self-centred bore tool. Hits file dates this arxiv id 2001.10057 to 2019; the id prefix suggests a 2020 submission year, so I copied the year from the hits file as instructed and flag the mismatch.
