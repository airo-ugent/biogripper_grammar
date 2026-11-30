---
id: blk_suckermouth_lip_disc_breathing_furrow
name: Suckermouth lip disc breathing furrow seal
organism: Pterygoplichthys disjunctivus (suckermouth armoured catfish, Loricariidae),
  lip disc oral sucker with muscular oral valve and maxillary barbel inflow furrows
structure: The modified lips form a small pre valvular suction chamber separated from
  the much larger post valvular buccal cavity by a muscular oral valve. Water enters
  the chamber through lateral inflow furrows whose openings are held by the maxillary
  barbels, and the chamber walls are moved by the lower lip, the lower jaws and the
  valve.
function: Holds the animal pressed onto a rough, curved or sloped substrate by sub
  ambient pressure while respiration continues through the same sucker, so the tooth
  rows stay loaded against the surface during scraping.
mechanism: Volume changes of the pre valvular chamber run opposite to those of the
  post valvular cavity, so the sucker keeps suction even while the mouth floor rises
  on expiration. The compliant lip conforms to the surface profile and the barbel
  metered furrows allow a deliberate controlled leak, so the chamber never has to
  be airtight. Each furrow can open on one side only, letting the disc stay sealed
  while one flank rides over an obstacle.
bio_scale_mm:
- 8.0
- 50.0
print_scale_mm:
- 35.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- passive
- pneumatic
parameters:
- name: ring_outer_d_mm
  min: 35
  max: 80
  unit: mm
  note: proposed outer diameter of the printed seal ring
- name: lip_width_mm
  min: 3
  max: 10
  unit: mm
  note: proposed contact width of the conforming lip
- name: chamber_depth_mm
  min: 2
  max: 6
  unit: mm
  note: proposed depth of the inner pre valvular chamber
- name: furrow_diameter_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed bore of the metered leak channel
- name: furrow_openings
  min: 1
  max: 4
  unit: count
  note: proposed, source describes paired lateral furrows that can open unilaterally
- name: vacuum_port_mm
  min: 1
  max: 3
  unit: mm
  note: proposed port to a house vacuum or ejector
- name: valve_stroke_mm
  min: 0.5
  max: 3
  unit: mm
  note: proposed travel of a printed flap decoupling the two chambers
references:
- doi: 10.1002/jez.656
  arxiv: null
  title: 'Suckermouth armored catfish resolve the paradox of simultaneous respiration
    and suction attachment: a kinematic study of Pterygoplichthys disjunctivus'
  year: 2010
  resolved: true
- doi: 10.1098/rsos.220713
  arxiv: null
  title: Evolutionary integration and modularity in the diversity of the suckermouth
    armoured catfishes
  year: 2022
  resolved: true
tags:
- adhere
- conform
- clean
- wipe
- reach
confidence: 0.4
status: rejected
restricted: false
notes: 'Mechanically it keeps a compliant annular seal under sub ambient pressure
  on a rough surface while metering a controlled leak through it, so attachment and
  flow are not mutually exclusive; it does not scrape or wipe by itself, it carries
  and loads the scraper and seals around it, which is why its fit to this batch scraping
  and wiping edge class is indirect and it is offered as a supporting brick. Measured
  values: the 2010 source is an anatomical plus high speed and X ray kinematic study
  and reports no numeric force, pressure, volume or displacement, its qualitative
  findings are decreasing excursion amplitudes of mouth floor elements during attachment,
  water entering via furrows in the lip disc, pre valvular volume changes opposite
  to post valvular ones, unilateral furrow openings controlled by the maxillary barbels,
  respiration continuing unblocked during attachment, and an opercle decoupled anatomically
  and functionally from the gill opening. The 2022 source adds that the ventral oral
  disc serves both feeding and adhesion to objects. bio_scale_mm 8 to 50 is my estimate
  for disc diameter from small Hypoptopomatinae to large Pterygoplichthys; print_scale_mm
  35 to 80 chosen to ring a fingertip scraper and to match outer diameters already
  used by the wrist bricks at 52 to 63 mm. Main print risk: FDM layer seams are leak
  paths and the biological trick depends on a controlled leak rate rather than an
  airtight seal, so a printed TPU ring needs a sealed face, taped or coated, which
  is why confidence is only 0.4. Overlap: no vacuum brick exists in the library, the
  nearest are pad_plain and pad_core as compliant pad bodies and tip_corner_scraper
  as the element this ring would surround. Both evidence lists are empty, no printed
  or robotic version appears in these sources.'
provenance:
  query: suckermouth catfish teeth scraping
  seed: a01
  source: openalex
  worker: a01
  batch: 5
---

# Suckermouth lip disc breathing furrow seal

Organism: Pterygoplichthys disjunctivus (suckermouth armoured catfish, Loricariidae), lip disc oral sucker with muscular oral valve and maxillary barbel inflow furrows.

Structure. The modified lips form a small pre valvular suction chamber separated from the much larger post valvular buccal cavity by a muscular oral valve. Water enters the chamber through lateral inflow furrows whose openings are held by the maxillary barbels, and the chamber walls are moved by the lower lip, the lower jaws and the valve.

Function. Holds the animal pressed onto a rough, curved or sloped substrate by sub ambient pressure while respiration continues through the same sucker, so the tooth rows stay loaded against the surface during scraping.

Mechanism. Volume changes of the pre valvular chamber run opposite to those of the post valvular cavity, so the sucker keeps suction even while the mouth floor rises on expiration. The compliant lip conforms to the surface profile and the barbel metered furrows allow a deliberate controlled leak, so the chamber never has to be airtight. Each furrow can open on one side only, letting the disc stay sealed while one flank rides over an obstacle.

Scale: organism 8 to 50 mm; proposed brick 35 to 80 mm.

References:
- Suckermouth armored catfish resolve the paradox of simultaneous respiration and suction attachment: a kinematic study of Pterygoplichthys disjunctivus (2010), doi:10.1002/jez.656
- Evolutionary integration and modularity in the diversity of the suckermouth armoured catfishes (2022), doi:10.1098/rsos.220713

Notes. Mechanically it keeps a compliant annular seal under sub ambient pressure on a rough surface while metering a controlled leak through it, so attachment and flow are not mutually exclusive; it does not scrape or wipe by itself, it carries and loads the scraper and seals around it, which is why its fit to this batch scraping and wiping edge class is indirect and it is offered as a supporting brick. Measured values: the 2010 source is an anatomical plus high speed and X ray kinematic study and reports no numeric force, pressure, volume or displacement, its qualitative findings are decreasing excursion amplitudes of mouth floor elements during attachment, water entering via furrows in the lip disc, pre valvular volume changes opposite to post valvular ones, unilateral furrow openings controlled by the maxillary barbels, respiration continuing unblocked during attachment, and an opercle decoupled anatomically and functionally from the gill opening. The 2022 source adds that the ventral oral disc serves both feeding and adhesion to objects. bio_scale_mm 8 to 50 is my estimate for disc diameter from small Hypoptopomatinae to large Pterygoplichthys; print_scale_mm 35 to 80 chosen to ring a fingertip scraper and to match outer diameters already used by the wrist bricks at 52 to 63 mm. Main print risk: FDM layer seams are leak paths and the biological trick depends on a controlled leak rate rather than an airtight seal, so a printed TPU ring needs a sealed face, taped or coated, which is why confidence is only 0.4. Overlap: no vacuum brick exists in the library, the nearest are pad_plain and pad_core as compliant pad bodies and tip_corner_scraper as the element this ring would surround. Both evidence lists are empty, no printed or robotic version appears in these sources.
