---
id: blk_inclined_robot_floor_scraper_blade
name: Inclined robot floor scraper blade
organism: none - inclined front scraper blade (slide) of an autonomous barn-floor
  cleaning robot (Lely Discovery, DeLaval RS420)
structure: A soft, wide blade set at a shallow incline at the front of a self-propelled
  chassis, dragged along the floor across the whole working width. On a slatted floor
  it pushes the deposit sideways and down through the openings instead of lifting
  it clear, and the blade is a wear part replaced on a multi-year cycle.
function: Removes fresh semi-solid deposit continuously from walkways and slatted
  floors, keeping the surface nonslip (dry-cleaning reached nonslip faster than wet-cleaning)
  and cutting the housing's disease load. About 15 passes of roughly 35 min run each
  day, ~15 h total, with ~6 h parked for charging.
mechanism: 'Horizontal drag plus the blade incline turns traction into a normal load
  that presses the lip into the surface, and the incline deflects the scraped layer
  along the floor and through the slots; the soft lip conforms to concrete or rubber-mat
  texture. Load comes from machine weight and travel speed, so a lip that digs in
  or fouls is the failure mode: 37.6 +/- 71.6 stops per year, 72.3% ''getting stuck'',
  14.9% dirty position sensors, 8.6% charging faults.'
bio_scale_mm:
- 880.0
- 1300.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: blade_working_width_mm
  min: 880
  max: 1300
  unit: mm
  note: Lely Discovery operating width 880 mm; DeLaval RS420 front slide 1,000 mm
    (farms 1-2) and 1,300 mm (farm 3)
- name: travel_speed
  min: 4
  max: 18
  unit: m/min
  note: reported robot scraper cleaning speed 4-18 m/min; Lely 9-18 m/min, DeLaval
    4.0 and 5.5 m/min
- name: deposit_load_removed
  min: 0
  max: 1.4
  unit: kg/m^2
  note: 'pig slatted floor: up to 1.4 kg m-2 almost completely removed, effect still
    visible 6 h after cleaning'
- name: blade_service_life
  min: 1.7
  max: 1.7
  unit: years
  note: mean age at replacement of the rubber scraper blade, 52 Norwegian herds (Lely
    and DeLaval)
- name: stoppages
  min: 0
  max: 37.6
  unit: stops/year
  note: 37.6 +/- 71.6 per year; 72.3% getting stuck, 14.9% dirty position sensors,
    8.6% charging - clearance and tolerance evidence for a printed lip
- name: attack_angle_deg
  min: 20
  max: 60
  unit: deg
  note: 'PROPOSAL, not from source: texts say only ''inclined'' / ''slide in front'';
    keep the lip sliding rather than digging in'
- name: lip_protrusion_mm
  min: 3
  max: 10
  unit: mm
  note: 'PROPOSAL, not from source: stand-off of a printed TPU lip below its rigid
    backing'
- name: printed_band_width_mm
  min: 40
  max: 120
  unit: mm
  note: 'PROPOSAL for the brick: 880-1,300 mm machine blade reduced to a fingertip
    scraper band that keeps the line contact'
references:
- doi: 10.17221/33/2017-rae
  arxiv: null
  title: Ammonia and greenhouse gas emissions from slatted dairy barn floors cleaned
    by robotic scrapers
  year: 2018
  resolved: true
- doi: 10.3389/fvets.2016.00106
  arxiv: null
  title: Physiological and Behavioral Responses of Dairy Cattle to the Introduction
    of Robot Scrapers
  year: 2016
  resolved: true
- doi: 10.3390/ani9040185
  arxiv: null
  title: 'Feasibility Study: Improving Floor Cleanliness by Using a Robot Scraper
    in Group-Housed Pregnant Sows and Their Reactions on the New Device'
  year: 2019
  resolved: true
- doi: 10.13031/iles.18-029
  arxiv: null
  title: Function of automatic manure scrapers
  year: 2018
  resolved: true
- doi: 10.1080/09712119.2017.1336442
  arxiv: null
  title: Impact of robot scrapers on clinical mastitis and somatic cell count in lactating
    cows
  year: 2017
  resolved: true
- doi: 10.9790/9622-07010498104
  arxiv: null
  title: Implications of Robotic Walkway Cleaning for Hoof Disorders in Dairy Cattle
  year: 2017
  resolved: true
- doi: 10.5281/zenodo.23077234
  arxiv: null
  title: Operating procedure of cleaning robots and manure scrapers for fast manure
    removal
  year: 2026
  resolved: true
tags:
- scrape
- clean
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps tip_nail_scoop (nail-backed slanted lip: edge_mm 0.8-2, wedge_deg
  10-45, petg|pla): same inclined soft-edge geometry, but the added value is field-duty
  data no bio paper gives - working widths 880 mm and 1,000-1,300 mm, travel 4-18
  m/min, ~15 passes x 35 min and ~15 h/day duty, rubber blade replaced at a mean age
  of 1.7 yr, 37.6 +/- 71.6 stops/yr (72.3% stuck, 14.9% dirty sensors, 8.6% charging),
  1.4 kg m-2 removed almost completely and still effective 6 h later, up to 8.2 of
  120 sows occupied with the robot in a 30-min observation without harming it, and
  the benefit case: clinical mastitis down 2.42 percentage points year-on-year, infectious
  hoof disorders from 648 to 340 affected animals in a herd of 1,247-1,328, NH3 down
  only 1.4% from concrete but up 12.7% from rubber-coated floors. Machine envelope
  for scale: DeLaval RS420 1.48 m x 0.72 m x 0.64 m, 12 V gel battery, ultrasonic
  wall guidance, front ring for direction change; walkways 3.00 m and 4.00 m wide.
  Also adds a function tip_nail_scoop lacks: moving material off and through a slotted
  surface (occluded slots cleared) rather than peeling an edge. Only loose overlap
  with pad_tread (friction) and none with pad_bristle or pad_microspine (no bristles
  or hooks here). A gripper version is dragged by the host jaw, so normal load is
  whatever the gripper presses with - far below a 0.64 m-high chassis, hence the PROPOSAL
  attack angle and protrusion. NO FDM EVIDENCE: nothing in these sources was printed;
  blades are commercial moulded rubber, which is not print evidence either, so both
  evidence lists are empty and the class requirement is unmet. bio_scale_mm [880,1300]
  is the reported device blade width; print_scale_mm [40,120] is my proposal (a fingertip
  scraper band keeping the line contact, discarding machine width). 00.txt gave no
  technical content (landing page; the version DOI shown there is 10.5281/zenodo.23077235,
  I cite the hit''s DOI).'
provenance:
  query: cleaning robot scraper
  seed: rp026a
  source: openalex
  worker: rp026a
  batch: 4
---

# Inclined robot floor scraper blade

Organism: none - inclined front scraper blade (slide) of an autonomous barn-floor cleaning robot (Lely Discovery, DeLaval RS420).

Structure. A soft, wide blade set at a shallow incline at the front of a self-propelled chassis, dragged along the floor across the whole working width. On a slatted floor it pushes the deposit sideways and down through the openings instead of lifting it clear, and the blade is a wear part replaced on a multi-year cycle.

Function. Removes fresh semi-solid deposit continuously from walkways and slatted floors, keeping the surface nonslip (dry-cleaning reached nonslip faster than wet-cleaning) and cutting the housing's disease load. About 15 passes of roughly 35 min run each day, ~15 h total, with ~6 h parked for charging.

Mechanism. Horizontal drag plus the blade incline turns traction into a normal load that presses the lip into the surface, and the incline deflects the scraped layer along the floor and through the slots; the soft lip conforms to concrete or rubber-mat texture. Load comes from machine weight and travel speed, so a lip that digs in or fouls is the failure mode: 37.6 +/- 71.6 stops per year, 72.3% 'getting stuck', 14.9% dirty position sensors, 8.6% charging faults.

Scale: organism 880 to 1300 mm; proposed brick 40 to 120 mm.

References:
- Ammonia and greenhouse gas emissions from slatted dairy barn floors cleaned by robotic scrapers (2018), doi:10.17221/33/2017-rae
- Physiological and Behavioral Responses of Dairy Cattle to the Introduction of Robot Scrapers (2016), doi:10.3389/fvets.2016.00106
- Feasibility Study: Improving Floor Cleanliness by Using a Robot Scraper in Group-Housed Pregnant Sows and Their Reactions on the New Device (2019), doi:10.3390/ani9040185
- Function of automatic manure scrapers (2018), doi:10.13031/iles.18-029
- Impact of robot scrapers on clinical mastitis and somatic cell count in lactating cows (2017), doi:10.1080/09712119.2017.1336442
- Implications of Robotic Walkway Cleaning for Hoof Disorders in Dairy Cattle (2017), doi:10.9790/9622-07010498104
- Operating procedure of cleaning robots and manure scrapers for fast manure removal (2026), doi:10.5281/zenodo.23077234

Notes. Overlaps tip_nail_scoop (nail-backed slanted lip: edge_mm 0.8-2, wedge_deg 10-45, petg|pla): same inclined soft-edge geometry, but the added value is field-duty data no bio paper gives - working widths 880 mm and 1,000-1,300 mm, travel 4-18 m/min, ~15 passes x 35 min and ~15 h/day duty, rubber blade replaced at a mean age of 1.7 yr, 37.6 +/- 71.6 stops/yr (72.3% stuck, 14.9% dirty sensors, 8.6% charging), 1.4 kg m-2 removed almost completely and still effective 6 h later, up to 8.2 of 120 sows occupied with the robot in a 30-min observation without harming it, and the benefit case: clinical mastitis down 2.42 percentage points year-on-year, infectious hoof disorders from 648 to 340 affected animals in a herd of 1,247-1,328, NH3 down only 1.4% from concrete but up 12.7% from rubber-coated floors. Machine envelope for scale: DeLaval RS420 1.48 m x 0.72 m x 0.64 m, 12 V gel battery, ultrasonic wall guidance, front ring for direction change; walkways 3.00 m and 4.00 m wide. Also adds a function tip_nail_scoop lacks: moving material off and through a slotted surface (occluded slots cleared) rather than peeling an edge. Only loose overlap with pad_tread (friction) and none with pad_bristle or pad_microspine (no bristles or hooks here). A gripper version is dragged by the host jaw, so normal load is whatever the gripper presses with - far below a 0.64 m-high chassis, hence the PROPOSAL attack angle and protrusion. NO FDM EVIDENCE: nothing in these sources was printed; blades are commercial moulded rubber, which is not print evidence either, so both evidence lists are empty and the class requirement is unmet. bio_scale_mm [880,1300] is the reported device blade width; print_scale_mm [40,120] is my proposal (a fingertip scraper band keeping the line contact, discarding machine width). 00.txt gave no technical content (landing page; the version DOI shown there is 10.5281/zenodo.23077235, I cite the hit's DOI).
