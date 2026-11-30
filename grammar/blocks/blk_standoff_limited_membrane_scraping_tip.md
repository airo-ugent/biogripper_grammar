---
id: blk_standoff_limited_membrane_scraping_tip
name: Standoff-limited membrane scraping tip
organism: none; ophthalmic capsule-cleaning instrument - probe tip polishing a thin
  lens membrane under real-time distance feedback
structure: A rigid slender instrument passed through a fixed entry point (a mechanical
  remote centre of motion on a 4-DoF arm, translating on an XYZ stage) carries an
  optical fibre in a plastic adapter inside a metal tube, with the fibre looking along
  the tool axis at the membrane being cleaned.
function: Removes residual lens tissue that regrows on the posterior capsule after
  cataract surgery - a controlled scrape/polish of a delicate transparent membrane
  that a human hand (200-350 um error) tends to skip because rupture risk is too high,
  and that the robot performs without tissue damage in three ex-vivo pig eyes.
mechanism: 'Safety comes from measured standoff rather than from a soft tip: the intraocular
  A-scan returns the tool-to-tissue distance continuously, the online calibration
  solves the refractive index and the unknown fibre-to-tooltip offset in situ, and
  the trajectory is rescaled in real time so the working face never loads the membrane
  past its rupture point. Coordinate registration between the OCT frame and the robot
  frame (about 50 um over 20 feature points, Levenberg-Marquardt) is what lets a distance
  measured by light drive a pose commanded in millimetres.'
bio_scale_mm:
- 5.5
- 8.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: tip_od_mm
  min: 1
  max: 3
  unit: mm
  note: intraocular probe caliber class; the source names a rigid metal tube but gives
    no diameter - proposed from an intraocular instrument
- name: standoff_um
  min: 50
  max: 300
  unit: um
  note: live tool-to-tissue gap that keeps the scrape safe; human placement error
    band is 200-350 um
- name: stop_exposure_mm
  min: 0.2
  max: 1.0
  unit: mm
  note: how far a printed shoulder/depth stop may protrude past the working face;
    proposed analogue of the measured standoff
- name: entry_incision_mm
  min: 1
  max: 2.4
  unit: mm
  note: phantom corneal incision is 2.4 mm; the tool must pass a fixed opening
- name: working_field_dia_mm
  min: 5.5
  max: 8
  unit: mm
  note: phantom equatorial diameter 8 mm, lens thickness 5.5 mm - the annular band
    the tip must cover
references:
- doi: null
  arxiv: '2507.13650'
  title: Safe Robotic Capsule Cleaning with Integrated Transpupillary and Intraocular
    Optical Coherence Tomography
  year: 2025
  resolved: true
tags:
- scrape
- clean
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'MEASURED (all from the readable half of the full text): RMS 0.007 mm and std
  0.007 mm for the edge-detection distance model, versus 0.020/0.008 mm thresholding
  and 0.055/0.019 mm peak detection (Table II); axial resolution 9.18-9.4 um, transpupillary
  lateral resolution 25 um, imaging depth 9.4 mm; measurement mean error 6.9 um with
  std 9.7 um, precision 5.6 um, tested on 10 um and 50 um stage increments; coordinate-registration
  error about 50 um over 20 feature points; robot link increment 1 um with an RCM
  held on the incision; optical switch latency 5 ms, transpupillary acquisition about
  10 Hz; phantom machined to 8 mm equatorial diameter, 5.5 mm thickness, 2.4 mm corneal
  incision; human capsule manipulation error 200-350 um. One sentence in the extracted
  text is corrupted by the PDF-to-text pass (''RMS error of 0.33 25.5 um''), so I
  did not use that number. Only the first ~20 k characters were supplied and the cleaning-results
  section (VI) falls past the cut, so the actual polishing tip geometry is NOT described
  anywhere in what I read - the parameters above are therefore a reading of the instrument
  as an intracorporeal tool, and the stop_exposure/tip_od ranges are my proposal,
  not the source''s. FDM EVIDENCE: none; the paper mentions a plastic probe adapter
  ''designed and manufactured'' but names no process, so per the brief I put it in
  neither evidence list rather than guess it was printed - the class gate fails. The
  brick idea worth keeping is a depth-limited scraper: turn the source''s measured
  standoff into a printed shoulder that bottoms out before the edge loads a soft surface,
  which pairs naturally with pad_pocket''s distal-sensing pocket. OVERLAP: tip_nail_scoop
  (leading wedge edge) and pad_pocket (sensing pocket in a tip); no existing brick
  has a positive mechanical depth stop.'
provenance:
  query: robotic cleaning tool
  seed: k002
  source: arxiv
  worker: k002
  batch: 4
---

# Standoff-limited membrane scraping tip

Organism: none; ophthalmic capsule-cleaning instrument - probe tip polishing a thin lens membrane under real-time distance feedback.

Structure. A rigid slender instrument passed through a fixed entry point (a mechanical remote centre of motion on a 4-DoF arm, translating on an XYZ stage) carries an optical fibre in a plastic adapter inside a metal tube, with the fibre looking along the tool axis at the membrane being cleaned.

Function. Removes residual lens tissue that regrows on the posterior capsule after cataract surgery - a controlled scrape/polish of a delicate transparent membrane that a human hand (200-350 um error) tends to skip because rupture risk is too high, and that the robot performs without tissue damage in three ex-vivo pig eyes.

Mechanism. Safety comes from measured standoff rather than from a soft tip: the intraocular A-scan returns the tool-to-tissue distance continuously, the online calibration solves the refractive index and the unknown fibre-to-tooltip offset in situ, and the trajectory is rescaled in real time so the working face never loads the membrane past its rupture point. Coordinate registration between the OCT frame and the robot frame (about 50 um over 20 feature points, Levenberg-Marquardt) is what lets a distance measured by light drive a pose commanded in millimetres.

Scale: organism 5.5 to 8 mm; proposed brick 8 to 30 mm.

References:
- Safe Robotic Capsule Cleaning with Integrated Transpupillary and Intraocular Optical Coherence Tomography (2025), arXiv:2507.13650

Notes. MEASURED (all from the readable half of the full text): RMS 0.007 mm and std 0.007 mm for the edge-detection distance model, versus 0.020/0.008 mm thresholding and 0.055/0.019 mm peak detection (Table II); axial resolution 9.18-9.4 um, transpupillary lateral resolution 25 um, imaging depth 9.4 mm; measurement mean error 6.9 um with std 9.7 um, precision 5.6 um, tested on 10 um and 50 um stage increments; coordinate-registration error about 50 um over 20 feature points; robot link increment 1 um with an RCM held on the incision; optical switch latency 5 ms, transpupillary acquisition about 10 Hz; phantom machined to 8 mm equatorial diameter, 5.5 mm thickness, 2.4 mm corneal incision; human capsule manipulation error 200-350 um. One sentence in the extracted text is corrupted by the PDF-to-text pass ('RMS error of 0.33 25.5 um'), so I did not use that number. Only the first ~20 k characters were supplied and the cleaning-results section (VI) falls past the cut, so the actual polishing tip geometry is NOT described anywhere in what I read - the parameters above are therefore a reading of the instrument as an intracorporeal tool, and the stop_exposure/tip_od ranges are my proposal, not the source's. FDM EVIDENCE: none; the paper mentions a plastic probe adapter 'designed and manufactured' but names no process, so per the brief I put it in neither evidence list rather than guess it was printed - the class gate fails. The brick idea worth keeping is a depth-limited scraper: turn the source's measured standoff into a printed shoulder that bottoms out before the edge loads a soft surface, which pairs naturally with pad_pocket's distal-sensing pocket. OVERLAP: tip_nail_scoop (leading wedge edge) and pad_pocket (sensing pocket in a tip); no existing brick has a positive mechanical depth stop.
