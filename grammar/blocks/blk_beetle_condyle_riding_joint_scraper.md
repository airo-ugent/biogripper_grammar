---
id: blk_beetle_condyle_riding_joint_scraper
name: Beetle condyle-riding joint scraper
organism: 'Pachnoda marginata (Congo rose chafer, Coleoptera: Scarabaeidae), sharpened
  ventral margin of the tibial semilunar concavity (''scraper'') of the digging foreleg
  femoro-tibial joint'
structure: The tibial base carries a deep semilunar trough whose extreme ventral margin
  is sharpened and sits in tight contact on the surface of a toroidal femoral condyle,
  wrapping it like a bearing shell. Trough floor, tibial condyle and femoral condyle
  are all paved with sharp flattened microprotrusions whose tips point toward a narrow
  'outflow canal' groove leading out of the joint, and dorsally a 'grater' band of
  flat microprotrusions runs along the circle of the condyle.
function: 'It keeps an open leg joint that works in soil from abrading itself: the
  scraper sweeps particles off the exposed condyle before the tibia folds them inward,
  and particles that do enter are moved step by step along the structured concavity
  into the outflow canal where they lodge in lubricant instead of on the bearing surfaces.
  Cleaning is fully autonomous - it happens with every joint movement, with no grooming
  action from the insect.'
mechanism: A fixed concave lip is held in conformance on a convex cylindrical counter-surface
  by the joint geometry itself, so plain rotation of the tibia is converted directly
  into a scraping stroke along the curved face with no separate actuator and no spring.
  The authors applied blue iron-oxide powder to the exposed condyle and counted the
  surface visibly cleaner after only ten tibia movements (brush removed, so the effect
  is the scraper's). The protrusions on both faces are co-oriented toward the outflow
  canal, which makes each reciprocating stroke ratchet debris out of the contact instead
  of grinding it in.
bio_scale_mm:
- 0.09
- 0.5
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: seat_dia_mm
  min: 18
  max: 30
  unit: mm
  note: mating convex rail; biological femoral condyle outer diameter 450-500 µm at
    ~50x
- name: seat_wrap_deg
  min: 90
  max: 200
  unit: deg
  note: arc of the concave lip around the rail; the trough is semilunar
- name: lip_t_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: sharpened scraping margin; FDM floor 0.4 mm
- name: lip_width_mm
  min: 3
  max: 10
  unit: mm
  note: land width of the wiping edge across the stroke
- name: lip_rail_clearance_mm
  min: 0.1
  max: 0.6
  unit: mm
  note: biological clearance is 'very tight adjoining' (unnumbered); printed as an
    interference/sliding fit
- name: stroke_mm
  min: 2
  max: 10
  unit: mm
  note: travel of the lip per joint flexion; proposed from joint size, not reported
- name: floor_tooth_h_mm
  min: 0.15
  max: 0.6
  unit: mm
  note: directional microprotrusions on the trough floor (bio 2-20 µm) all pointing
    to the exit groove
- name: outflow_groove_w_mm
  min: 1
  max: 4
  unit: mm
  note: exit channel that carries captured debris away from the contact
references:
- doi: 10.1038/s42003-022-03924-6
  arxiv: null
  title: 'Smart joints: auto-cleaning mechanism in the legs of beetles'
  year: 2022
  resolved: true
tags:
- scrape
- clean
- conform
- wipe
- reach
confidence: 0.7
status: parked
restricted: false
notes: 'OVERLAP: tip_corner_scraper (its ''compliant bowl-rim inside-corner wedge''
  and ''conformal inside-corner wedge tip'' sources are the same concave-lip-on-a-curved-counter-surface
  idea). What this card adds is the driving principle: the stroke comes from the joint''s
  own rotation, so the scraper cleans while the finger flexes, plus a floor texture
  that rasters debris toward a drainage groove - neither appears in the existing sources,
  and I would log it against tip_corner_scraper. MEASURED VALUES FROM THE SOURCE:
  femoral condyle 90-120 µm broad, outer diameter 450-500 µm, inner diameter 240-270
  µm; dorsal ''grater'' 150-200 µm long, protrusions 3-7 µm long spaced 3-4 µm down
  to less than half their length; tibial condyle protrusions 2-4 µm, spacing at least
  their length; trough-floor protrusions 2-3 µm to ~20 µm, spacing a few µm down to
  <1 µm, tips toward the outflow canal; dorsal gap 30-100 µm depending on tibial angle;
  ventral gap completely filled by the brush at about 90 deg; scraper visibly cleaned
  the condyle in 10 strokes; brush test 100 strokes; penetration tests 1000-1500 opening/closing
  cycles with metallic particles 1-3 µm, 2-5 µm and 20-50 µm; natural soil particles
  0.0002-2.0 mm; whole insect scale bar 1 cm. NO force plateau, no contact pressure,
  no stroke length, no stiffness measurement - the paper is morphological plus qualitative
  contamination assays, so those fields are empty by necessity. WHAT IT DOES AND DOES
  NOT DO MECHANICALLY: it translates angular joint motion into a conformal scraping
  wipe over a convex bearing and ejects debris into a groove; it does not cut, does
  not work in one direction only, and does nothing at all when the joint stops moving
  - a brick copy must therefore be mounted where the gripper''s own flexion provides
  the stroke. FDM: no printing in this source. PRINT SCALE CHOICE: ~50x on the 0.45-0.5
  mm condyle gives an 18-30 mm convex seat and a 20-45 mm fingertip segment that clamps
  over a printed rail. No instruction-like text in the fetched file apart from the
  pipeline banner.'
provenance:
  query: insect grooming compound eye cleaning leg
  seed: a02
  source: s2
  worker: a02
  batch: 5
---

# Beetle condyle-riding joint scraper

Organism: Pachnoda marginata (Congo rose chafer, Coleoptera: Scarabaeidae), sharpened ventral margin of the tibial semilunar concavity ('scraper') of the digging foreleg femoro-tibial joint.

Structure. The tibial base carries a deep semilunar trough whose extreme ventral margin is sharpened and sits in tight contact on the surface of a toroidal femoral condyle, wrapping it like a bearing shell. Trough floor, tibial condyle and femoral condyle are all paved with sharp flattened microprotrusions whose tips point toward a narrow 'outflow canal' groove leading out of the joint, and dorsally a 'grater' band of flat microprotrusions runs along the circle of the condyle.

Function. It keeps an open leg joint that works in soil from abrading itself: the scraper sweeps particles off the exposed condyle before the tibia folds them inward, and particles that do enter are moved step by step along the structured concavity into the outflow canal where they lodge in lubricant instead of on the bearing surfaces. Cleaning is fully autonomous - it happens with every joint movement, with no grooming action from the insect.

Mechanism. A fixed concave lip is held in conformance on a convex cylindrical counter-surface by the joint geometry itself, so plain rotation of the tibia is converted directly into a scraping stroke along the curved face with no separate actuator and no spring. The authors applied blue iron-oxide powder to the exposed condyle and counted the surface visibly cleaner after only ten tibia movements (brush removed, so the effect is the scraper's). The protrusions on both faces are co-oriented toward the outflow canal, which makes each reciprocating stroke ratchet debris out of the contact instead of grinding it in.

Scale: organism 0.09 to 0.5 mm; proposed brick 20 to 45 mm.

References:
- Smart joints: auto-cleaning mechanism in the legs of beetles (2022), doi:10.1038/s42003-022-03924-6

Notes. OVERLAP: tip_corner_scraper (its 'compliant bowl-rim inside-corner wedge' and 'conformal inside-corner wedge tip' sources are the same concave-lip-on-a-curved-counter-surface idea). What this card adds is the driving principle: the stroke comes from the joint's own rotation, so the scraper cleans while the finger flexes, plus a floor texture that rasters debris toward a drainage groove - neither appears in the existing sources, and I would log it against tip_corner_scraper. MEASURED VALUES FROM THE SOURCE: femoral condyle 90-120 µm broad, outer diameter 450-500 µm, inner diameter 240-270 µm; dorsal 'grater' 150-200 µm long, protrusions 3-7 µm long spaced 3-4 µm down to less than half their length; tibial condyle protrusions 2-4 µm, spacing at least their length; trough-floor protrusions 2-3 µm to ~20 µm, spacing a few µm down to <1 µm, tips toward the outflow canal; dorsal gap 30-100 µm depending on tibial angle; ventral gap completely filled by the brush at about 90 deg; scraper visibly cleaned the condyle in 10 strokes; brush test 100 strokes; penetration tests 1000-1500 opening/closing cycles with metallic particles 1-3 µm, 2-5 µm and 20-50 µm; natural soil particles 0.0002-2.0 mm; whole insect scale bar 1 cm. NO force plateau, no contact pressure, no stroke length, no stiffness measurement - the paper is morphological plus qualitative contamination assays, so those fields are empty by necessity. WHAT IT DOES AND DOES NOT DO MECHANICALLY: it translates angular joint motion into a conformal scraping wipe over a convex bearing and ejects debris into a groove; it does not cut, does not work in one direction only, and does nothing at all when the joint stops moving - a brick copy must therefore be mounted where the gripper's own flexion provides the stroke. FDM: no printing in this source. PRINT SCALE CHOICE: ~50x on the 0.45-0.5 mm condyle gives an 18-30 mm convex seat and a 20-45 mm fingertip segment that clamps over a printed rail. No instruction-like text in the fetched file apart from the pipeline banner.
