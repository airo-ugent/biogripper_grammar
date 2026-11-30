---
id: blk_squeegee_lip_with_water_recovery
name: Squeegee lip with water recovery
organism: none; trailing squeegee (second roller or suction squeegee) of a dual-sided
  magnetic window-cleaning robot
structure: 'A compliant blade or roller mounted behind the wetting element in the
  direction of travel, with a channel behind its line contact that carries stripped
  liquid to a filter and a second reservoir. Ahead of it sits the wetting stage: a
  rotating microfiber roller fed by a mist nozzle from a small onboard tank.'
function: Strips the water and detergent film the wet roller leaves, so the pane dries
  streak-free, and recovers the liquid for partial reuse in a closed loop. The authors
  name squeegee effectiveness as the parameter to refine for streak-free results,
  alongside brush material and dispense rate.
mechanism: The lip is pressed onto the glass at a shallow rake so its edge deflects
  into a narrow line contact. Surface tension plus the hydrodynamic pressure of the
  incoming bead keeps that bead ahead of the lip, and forward travel shears the film
  off into the recovery channel behind the edge. Streaking starts when the bead overflows
  past the lip or when the edge is no longer straight, so the blade wants continuous
  support along its back face.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: effective blade width
  min: 40
  max: 90
  unit: mm
  note: proposed fingertip scraper band; source gives no blade dimensions
- name: lip thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed; one to two FDM perimeters
- name: rake angle to surface
  min: 30
  max: 70
  unit: deg
  note: proposed; source states only that squeegee effectiveness must be improved
- name: lip protrusion past support
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed cantilever height for a deflecting edge
- name: recovery channel width
  min: 1.5
  max: 3.0
  unit: mm
  note: proposed; must clear the bead the lip strips
- name: support lamella count
  min: 1
  max: 6
  unit: count
  note: proposed stack behind the lip to keep it straight under load
- name: pass overlap
  min: 0.1
  max: 0.3
  unit: fraction of blade width
  note: proposed; coverage-path spacing is what the path-planning papers optimise
    (Chen 2025)
- name: blade hardness
  min: null
  max: null
  unit: Shore A
  note: source names rubber blade, microfiber and an ABS frame, never a hardness;
    TPU 95A proposed, 85A for softer glass
references:
- doi: 10.22214/ijraset.2025.71887
  arxiv: null
  title: Autonomous Dual-Sided Magnetic Window Cleaning Robot for Skyscraper Maintenance
    Applications
  year: 2025
  resolved: true
- doi: 10.1088/1742-6596/3133/1/012004
  arxiv: null
  title: Design and simulation of wheel-foot hybrid magnetic window cleaning robot
    based on SolidWorks and Webots
  year: 2025
  resolved: true
tags:
- scrape
- wipe
- clean
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Values reported by the full text (hits/k006/03.txt): human cleaners about
  30 m2/h; Sky Cleaner 3 (pneumatic climbing robot) about 125 m2/h; TITO 500 up to
  1500 m2/h; OSHA figures quoted as 88 glass-cleaning incidents and 62 fatalities
  over the last decade, with a 2014 New York swing-stage failure at One World Trade
  Center. Nothing is measured on the squeegee itself - no lip angle, contact width,
  normal force, streak fraction or recovered-water volume - so all parameters are
  proposals and are labelled as such. Chen 2025 is cited only for the coverage rule:
  among five tested cleaning paths the spiral path minimised ineffective moving time,
  which is what sets tip width and pass overlap. No FDM or other print evidence in
  any source of this seed, so this card does not satisfy the class gate; it is offered
  as the squeegee-geometry anchor for the class. Overlap: this restates part of tip_nail_scoop
  (nail-backed slanted peeling lip; that brick already spans wedge_deg 10-45 and edge_mm
  0.8-2 as a hard-backed soft-edged lip) - what it does NOT have is the liquid bead
  and the recovery channel behind the lip, which is the new content here; loose overlap
  with pad_bristle and pad_core only on the media-carrying side. Separate idea from
  the same device, not carded: its inner and outer units are magnetically coupled
  through the pane (neodymium magnets, Hall-effect coupling monitor, safety tether),
  i.e. a printed keeper that grips opposite faces of a thin panel - card it if any
  source gives magnet grade, working gap or holding force. Source-quality caveat:
  IJRASET is a low-rank venue and the text reads as a design proposal, so treat it
  as a functional description only. No embedded instructions found in the fetched
  text: it opens with a harness DATA-not-instructions header, then publisher copyright
  boilerplate and product marketing copy, none of which was treated as direction.'
provenance:
  query: window cleaning robot squeegee
  seed: k006
  source: s2
  worker: k006
  batch: 4
---

# Squeegee lip with water recovery

Organism: none; trailing squeegee (second roller or suction squeegee) of a dual-sided magnetic window-cleaning robot.

Structure. A compliant blade or roller mounted behind the wetting element in the direction of travel, with a channel behind its line contact that carries stripped liquid to a filter and a second reservoir. Ahead of it sits the wetting stage: a rotating microfiber roller fed by a mist nozzle from a small onboard tank.

Function. Strips the water and detergent film the wet roller leaves, so the pane dries streak-free, and recovers the liquid for partial reuse in a closed loop. The authors name squeegee effectiveness as the parameter to refine for streak-free results, alongside brush material and dispense rate.

Mechanism. The lip is pressed onto the glass at a shallow rake so its edge deflects into a narrow line contact. Surface tension plus the hydrodynamic pressure of the incoming bead keeps that bead ahead of the lip, and forward travel shears the film off into the recovery channel behind the edge. Streaking starts when the bead overflows past the lip or when the edge is no longer straight, so the blade wants continuous support along its back face.

Scale: organism 0 to 0 mm; proposed brick 40 to 90 mm.

References:
- Autonomous Dual-Sided Magnetic Window Cleaning Robot for Skyscraper Maintenance Applications (2025), doi:10.22214/ijraset.2025.71887
- Design and simulation of wheel-foot hybrid magnetic window cleaning robot based on SolidWorks and Webots (2025), doi:10.1088/1742-6596/3133/1/012004

Notes. Values reported by the full text (hits/k006/03.txt): human cleaners about 30 m2/h; Sky Cleaner 3 (pneumatic climbing robot) about 125 m2/h; TITO 500 up to 1500 m2/h; OSHA figures quoted as 88 glass-cleaning incidents and 62 fatalities over the last decade, with a 2014 New York swing-stage failure at One World Trade Center. Nothing is measured on the squeegee itself - no lip angle, contact width, normal force, streak fraction or recovered-water volume - so all parameters are proposals and are labelled as such. Chen 2025 is cited only for the coverage rule: among five tested cleaning paths the spiral path minimised ineffective moving time, which is what sets tip width and pass overlap. No FDM or other print evidence in any source of this seed, so this card does not satisfy the class gate; it is offered as the squeegee-geometry anchor for the class. Overlap: this restates part of tip_nail_scoop (nail-backed slanted peeling lip; that brick already spans wedge_deg 10-45 and edge_mm 0.8-2 as a hard-backed soft-edged lip) - what it does NOT have is the liquid bead and the recovery channel behind the lip, which is the new content here; loose overlap with pad_bristle and pad_core only on the media-carrying side. Separate idea from the same device, not carded: its inner and outer units are magnetically coupled through the pane (neodymium magnets, Hall-effect coupling monitor, safety tether), i.e. a printed keeper that grips opposite faces of a thin panel - card it if any source gives magnet grade, working gap or holding force. Source-quality caveat: IJRASET is a low-rank venue and the text reads as a design proposal, so treat it as a functional description only. No embedded instructions found in the fetched text: it opens with a harness DATA-not-instructions header, then publisher copyright boilerplate and product marketing copy, none of which was treated as direction.
