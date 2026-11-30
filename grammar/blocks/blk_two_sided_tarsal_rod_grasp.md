---
id: blk_two_sided_tarsal_rod_grasp
name: Two-sided tarsal rod grasp
organism: Monochamus alternatus (Japanese pine sawyer beetle, Cerambycidae), tarsi
  and long legs on a twig
structure: Very long slim legs, aspect ratio about 23 and roughly three-quarters of
  the body length, ending in five flattened, broadened, felty tarsomeres whose setal
  lobes face each other; the terminal fifth tarsomere carries paired curved claws
  0.604 mm long with 8 um wide tips.
function: Lets the beetle walk, feed, mate and lay eggs on pine twigs about 10 mm
  across and trunks 20-25 mm, holding on cylindrical and convex substrates in any
  attitude, including upside down.
mechanism: The animal straddles the rod so two legs grip from opposite sides and the
  pair of opposed compliant soles encloses it; part of the hold is therefore form
  closure around a convex surface rather than adhesion alone, and the rest is the
  normal force and friction the tarsal pads generate. The setal terminals are soft,
  ultrathin and spatulate, and each step leaves a trace of wetting fluid that spreads
  into an ultrathin layer, so the pad conforms to the bark and wets it. Measured traction
  reached 206 mN and a safety factor of 32 on a horizontal glass rod; the same beetles
  never walked on a vertical flat plate, so the geometry, not the adhesive, is the
  limiting factor.
bio_scale_mm:
- 4.0
- 25.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- host_jaw
- passive
parameters:
- name: rod or tube diameter engaged
  min: 10
  max: 40
  unit: mm
  note: 'source substrate range: pine twigs 10 mm, upper trunk 20 mm, lower trunk
    25 mm, test glass rod 20 mm'
- name: wrap arc per finger
  min: 120
  max: 300
  unit: deg
  note: how much of the circumference an opposed pair can enclose; drives whether
    grip is form closure or friction only
- name: opposed-finger span
  min: 25
  max: 90
  unit: mm
  note: engineering value scaled from the beetle's legs reaching across a 10-25 mm
    twig
- name: contact area per finger element
  min: 200
  max: 1500
  unit: mm^2
  note: 'insect surrogate: about 0.61 mm^2 of setal contact per tarsus, 3.7 mm^2 for
    all six legs (Voigt 2017)'
- name: grip safety factor target
  min: 2
  max: 32
  unit: ratio of traction to carried load
  note: the insect reaches 32 on a horizontal rod; use as the ceiling of the template
    sweep, not a requirement
- name: traction per unit contact area
  min: 20
  max: 60
  unit: mN/mm^2
  note: 'computed, not stated: 206 mN peak traction over 3.7 mm^2 total tarsal contact
    area'
- name: sole curvature radius
  min: 5
  max: 20
  unit: mm
  note: concave face matched to the convex part so the whole sole loads at once
- name: lobed setal faces per element
  min: 2
  max: 3
  unit: count
  note: three fibrillar adhesive pads per leg in beetles; here the opposed lobes that
    grip a rod from two sides
references:
- doi: 10.1186/s40851-017-0076-5
  arxiv: null
  title: 'Strongest grip on the rod: tarsal morphology and attachment of Japanese
    pine sawyer beetles'
  year: 2017
  resolved: true
tags:
- wrap
- grasp
- adhere
- reach
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Full text read (first 20,000 characters), so this card is the one place in
  the seed where the dimensions, forces and substrate sizes are the source''s own
  numbers. Overlaps blk_spatulate_setal_sole_for_rod_grip (same species, but that
  card is at setal-tip scale) and blk_v_cleft_circumvertical_grasp_wrap / blk_twining_around_an_external_support
  on the robot side; also touches blk_thin_lipid_film_intermolecular_adhesion for
  the secretion. Adds: the appendage-level claim that the hold on a convex rod is
  geometry plus two-sided clamping, and the sharp negative result that the same beetle
  cannot walk on a vertical flat plate - a work-envelope rule for a cleaning gripper
  (it can pull and reposition along pipes, rails and tube bundles it can straddle,
  and must not be relied on on flat vertical walls). The traction-per-area and safety-factor
  figures are computed from the source''s numbers and labelled as such. Male beetles
  411.8 mg, females 520.4 mg; males generated the higher forces, so the 206 mN figure
  is a sex-specific peak. No source printed this mechanism by FDM or any other process;
  both evidence lists are empty, and the printed version reproduces the rod-conforming
  clamp and a bristled wettable sole, not the 0.3 um setal terminals.'
provenance:
  query: beetle tarsal claw attachment
  seed: b001
  source: openalex
  worker: b001
  batch: 3
---

# Two-sided tarsal rod grasp

Organism: Monochamus alternatus (Japanese pine sawyer beetle, Cerambycidae), tarsi and long legs on a twig.

Structure. Very long slim legs, aspect ratio about 23 and roughly three-quarters of the body length, ending in five flattened, broadened, felty tarsomeres whose setal lobes face each other; the terminal fifth tarsomere carries paired curved claws 0.604 mm long with 8 um wide tips.

Function. Lets the beetle walk, feed, mate and lay eggs on pine twigs about 10 mm across and trunks 20-25 mm, holding on cylindrical and convex substrates in any attitude, including upside down.

Mechanism. The animal straddles the rod so two legs grip from opposite sides and the pair of opposed compliant soles encloses it; part of the hold is therefore form closure around a convex surface rather than adhesion alone, and the rest is the normal force and friction the tarsal pads generate. The setal terminals are soft, ultrathin and spatulate, and each step leaves a trace of wetting fluid that spreads into an ultrathin layer, so the pad conforms to the bark and wets it. Measured traction reached 206 mN and a safety factor of 32 on a horizontal glass rod; the same beetles never walked on a vertical flat plate, so the geometry, not the adhesive, is the limiting factor.

Scale: organism 4 to 25 mm; proposed brick 40 to 120 mm.

References:
- Strongest grip on the rod: tarsal morphology and attachment of Japanese pine sawyer beetles (2017), doi:10.1186/s40851-017-0076-5

Notes. Full text read (first 20,000 characters), so this card is the one place in the seed where the dimensions, forces and substrate sizes are the source's own numbers. Overlaps blk_spatulate_setal_sole_for_rod_grip (same species, but that card is at setal-tip scale) and blk_v_cleft_circumvertical_grasp_wrap / blk_twining_around_an_external_support on the robot side; also touches blk_thin_lipid_film_intermolecular_adhesion for the secretion. Adds: the appendage-level claim that the hold on a convex rod is geometry plus two-sided clamping, and the sharp negative result that the same beetle cannot walk on a vertical flat plate - a work-envelope rule for a cleaning gripper (it can pull and reposition along pipes, rails and tube bundles it can straddle, and must not be relied on on flat vertical walls). The traction-per-area and safety-factor figures are computed from the source's numbers and labelled as such. Male beetles 411.8 mg, females 520.4 mg; males generated the higher forces, so the 206 mN figure is a sex-specific peak. No source printed this mechanism by FDM or any other process; both evidence lists are empty, and the printed version reproduces the rod-conforming clamp and a bristled wettable sole, not the 0.3 um setal terminals.
