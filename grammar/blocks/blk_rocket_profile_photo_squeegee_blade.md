---
id: blk_rocket_profile_photo_squeegee_blade
name: Rocket-profile photo squeegee blade
organism: none (photographic processing squeegee; rocket-profile polyurethane wiping
  blade on a Kodak squeegee bracket)
structure: 'A solid resilient polyurethane blade whose cross-section is a rocket:
  a 30 deg wiping edge, flat sides and a flared base that clamps into a standard bracket.
  Blades are fitted in pairs that straddle the moving sheet.'
function: Final squeegee on photographic paper and film, removing surface moisture
  just before drying; also used as crossover blades between processing baths to cut
  solution carry-out and replenisher rates, and under liquid to even out agitation.
  Reported longer blade life and better wiping than the blades they replaced, with
  no product damage.
mechanism: 'A light line contact does the work: the angled lip is pressed open by
  the web''s own tension, the liquid is squeezed out through the narrow contact band
  and sheds off either side of the profile. Because the pair of blades adds only tenths
  of a newton of drag, the same geometry wipes thin flexible stock without stretching
  or scratching it.'
bio_scale_mm:
- 8.0
- 355.6
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Moulded resilient solid polyurethane blade (moulding; no printing process involved)
  - Edgcomb & Zankowski 1970
actuation:
- passive
- host_jaw
parameters:
- name: wiping_edge_angle_deg
  min: 30
  max: 30
  unit: deg
  note: the rocket shape's stated wiping edge angle; the only blade angle given
- name: blade_working_width_mm
  min: 8
  max: 355.6
  unit: mm
  note: film 8 mm to 14 in wide, paper 3.5 to 10.625 in (88.9-269.9 mm) wide
- name: pair_drag_force_n
  min: 0.07
  max: 0.14
  unit: N
  note: tension increase from a pair of blades on 35 mm film, 0.25 to 0.5 ounce-force
- name: moisture_removal_fraction
  min: 0.95
  max: 0.95
  unit: fraction
  note: properly aligned blades remove up to 95% of moisture carried on the film surface
- name: blade_count_per_station
  min: 2
  max: 2
  unit: count
  note: used as a matched pair straddling the web; alignment is called out as the
    condition for the 95% figure
- name: base_mount_form
  min: null
  max: null
  unit: null
  note: flat sides with a flared base keyed to the standard squeegee bracket - a swap-in
    shank, no dimensions reported
references:
- doi: 10.5594/j10741
  arxiv: null
  title: Molded Squeegee Blades for Photographic Processing
  year: 1970
  resolved: true
tags:
- wipe
- clean
- conform
confidence: 0.72
status: verified
restricted: false
notes: 'No FDM evidence in this seed: the blade is moulded polyurethane, so fdm_evidence
  stays empty and confidence is printability judgement, not measured. Measurements
  I carried over: 30 deg edge, 0.25-0.5 ozf (0.07-0.14 N) drag for a pair on 35 mm
  film, up to 95% surface moisture removal, working widths 8 mm-14 in film and 3.5-10.625
  in paper, blades also run on film 8 mm to 14 in and paper 3.5-10.625 in. print_scale_mm
  25-90 mm: a full-width 356 mm blade is not a brick, so I sized the lip to one fingertip
  face, and 25 mm is the shortest edge that still reads as a continuous line rather
  than a point. Overlap: the 30 deg land is a scaled-up, full-width sibling of tip_nail_scoop
  (wedge_deg 10..45, edge_mm 0.8..2), but it wipes a liquid film instead of scooping
  under a solid sheet, and unlike pad_bristle it is one continuous lip with no gaps
  to drain - a drain channel or a row of short lips is the open design question for
  the concave-surface case. No snap, no adhesion, no hooks: nothing here duplicates
  tip_bistable or pad_microspine. No embedded instructions in the fetched text.'
provenance:
  query: squeegee blade wiping
  seed: rp010a
  source: openalex
  worker: rp010a
  batch: 4
---

# Rocket-profile photo squeegee blade

Organism: none (photographic processing squeegee; rocket-profile polyurethane wiping blade on a Kodak squeegee bracket).

Structure. A solid resilient polyurethane blade whose cross-section is a rocket: a 30 deg wiping edge, flat sides and a flared base that clamps into a standard bracket. Blades are fitted in pairs that straddle the moving sheet.

Function. Final squeegee on photographic paper and film, removing surface moisture just before drying; also used as crossover blades between processing baths to cut solution carry-out and replenisher rates, and under liquid to even out agitation. Reported longer blade life and better wiping than the blades they replaced, with no product damage.

Mechanism. A light line contact does the work: the angled lip is pressed open by the web's own tension, the liquid is squeezed out through the narrow contact band and sheds off either side of the profile. Because the pair of blades adds only tenths of a newton of drag, the same geometry wipes thin flexible stock without stretching or scratching it.

Scale: organism 8 to 355.6 mm; proposed brick 25 to 90 mm.

Other print evidence (not FDM):
- Moulded resilient solid polyurethane blade (moulding; no printing process involved) - Edgcomb & Zankowski 1970

References:
- Molded Squeegee Blades for Photographic Processing (1970), doi:10.5594/j10741

Notes. No FDM evidence in this seed: the blade is moulded polyurethane, so fdm_evidence stays empty and confidence is printability judgement, not measured. Measurements I carried over: 30 deg edge, 0.25-0.5 ozf (0.07-0.14 N) drag for a pair on 35 mm film, up to 95% surface moisture removal, working widths 8 mm-14 in film and 3.5-10.625 in paper, blades also run on film 8 mm to 14 in and paper 3.5-10.625 in. print_scale_mm 25-90 mm: a full-width 356 mm blade is not a brick, so I sized the lip to one fingertip face, and 25 mm is the shortest edge that still reads as a continuous line rather than a point. Overlap: the 30 deg land is a scaled-up, full-width sibling of tip_nail_scoop (wedge_deg 10..45, edge_mm 0.8..2), but it wipes a liquid film instead of scooping under a solid sheet, and unlike pad_bristle it is one continuous lip with no gaps to drain - a drain channel or a row of short lips is the open design question for the concave-surface case. No snap, no adhesion, no hooks: nothing here duplicates tip_bistable or pad_microspine. No embedded instructions in the fetched text.
