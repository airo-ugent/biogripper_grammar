---
id: blk_manta_spoiler_oriented_lobe_field
name: Manta spoiler-oriented lobe field
organism: Mobulidae (manta and mobula rays)
structure: 'The same leaf-like lobes mounted the other way round: the anterior field
  of the manta''s filter apparatus faces the flow with its lobe trailing edges, so
  incoming water meets a wedge and particles ride over the back of each lobe. Aperture
  size and lobe pitch are unchanged from the wing field - only the orientation flips.'
function: 'The reversed mounting does the higher-value half of the feeding job: with
  0.275 mm Artemia cysts (over 99% smaller than the 0.34 mm aperture) the spoiler
  orientation excluded 62 +/- 5% of particles against 19 +/- 5% for the wing orientation.
  It buys roughly three times the capture per pass for about 1.4 times the flow resistance.'
mechanism: Particles ride streamlines over the array until the streamline dives past
  the preceding lobe's trailing edge; finite size stops the turn and contact forces
  kick the particle back into the fast freestream, elastically rather than by adhesion.
  Modelled streamlines wrap the aperture vortex more sharply than in the wing field,
  so each aperture also sweeps its own edge. Repeated down the array this concentrates
  a mobile debris stream above the filter while filtrate passes through.
bio_scale_mm:
- 0.34
- 1.36
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Same 3D-printed filter-lobe array model, tested in both wing and spoiler orientation
  in a flow tank; print process not stated, Divi 2018
actuation:
- passive
- host_jaw
parameters:
- name: lobe pitch (aperture between lobe edges)
  min: 0.34
  max: 6
  unit: mm
  note: 0.34 mm measured aperture in M. birostris; Mobula tarapacana ~4x larger; 2-6
    mm as a printable template value
- name: capture efficiency per pass, sub-aperture particles
  min: 19
  max: 62
  unit: '%'
  note: wing vs spoiler orientation, mean +/- SEM, for 0.275 mm neutrally buoyant
    cysts in a 0.34 mm aperture array - orientation alone triples capture
- name: hydrodynamic resistance penalty of reversing the vanes
  min: 1
  max: 1.44
  unit: x wing orientation
  note: 1673 Pa*s/m spoiler against 1161 Pa*s/m wing in CFD; the trade a template
    explores between capture and pressure drop
- name: freestream velocity past the array
  min: 0.05
  max: 0.7
  unit: m/s
  note: CFD range; efficiency rose steeply above 0.300 m/s for both orientations
- name: Reynolds number based on lobe pitch
  min: 900
  max: 1075
  unit: null
  note: 100% predicted capture above Re~900; the animal sits at Re=1075. Particles
    cannot be captured by scaling the louvers down at fixed flow and fluid - that
    lowers Re - so a finer printed pitch must come with faster through-flow
- name: vane orientation relative to stroke direction
  min: null
  max: null
  unit: deg
  note: reported only qualitatively as wing (leading edge forward) versus spoiler
    (reversed); numeric tilt not given in the text available
- name: trailing-edge wedge angle of the lobe
  min: null
  max: null
  unit: deg
  note: not reported; this is the feature particles glide over in the spoiler orientation,
    so it is worth sweeping on a printed set
references:
- doi: 10.1126/sciadv.aat9533
  arxiv: null
  title: Manta rays feed using ricochet separation, a novel nonclogging filtration
    mechanism
  year: 2018
  resolved: true
tags:
- capture
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Deliberately split from the wing-orientation card because it is a distinct
  mounting with its own measured numbers (62% vs 19% capture, 1673 vs 1161 Pa*s/m)
  and its own interception surface (trailing-edge glide instead of leading-edge strike);
  a printed family should offer both orientations as a template switch. Overlap: same
  relationship to pad_bristle as the wing card, and both are hydrodynamic rather than
  mechanical sieving, unlike pad_plain or pad_scales. Same evidence limits: the only
  print is the unstated-process 3D model, so no FDM entry, and the flow dependence
  caps confidence at 0.6 for a gripper that does not swim. print_scale_mm identical
  to the wing card on purpose so the two can be printed on one tool for a stroke-direction
  A/B. No embedded instructions in the fetched text.'
provenance:
  query: manta ray filtration cross-step
  seed: s099
  source: s2
  worker: s099
  batch: 1
---

# Manta spoiler-oriented lobe field

Organism: Mobulidae (manta and mobula rays).

Structure. The same leaf-like lobes mounted the other way round: the anterior field of the manta's filter apparatus faces the flow with its lobe trailing edges, so incoming water meets a wedge and particles ride over the back of each lobe. Aperture size and lobe pitch are unchanged from the wing field - only the orientation flips.

Function. The reversed mounting does the higher-value half of the feeding job: with 0.275 mm Artemia cysts (over 99% smaller than the 0.34 mm aperture) the spoiler orientation excluded 62 +/- 5% of particles against 19 +/- 5% for the wing orientation. It buys roughly three times the capture per pass for about 1.4 times the flow resistance.

Mechanism. Particles ride streamlines over the array until the streamline dives past the preceding lobe's trailing edge; finite size stops the turn and contact forces kick the particle back into the fast freestream, elastically rather than by adhesion. Modelled streamlines wrap the aperture vortex more sharply than in the wing field, so each aperture also sweeps its own edge. Repeated down the array this concentrates a mobile debris stream above the filter while filtrate passes through.

Scale: organism 0.34 to 1.36 mm; proposed brick 40 to 70 mm.

Other print evidence (not FDM):
- Same 3D-printed filter-lobe array model, tested in both wing and spoiler orientation in a flow tank; print process not stated, Divi 2018

References:
- Manta rays feed using ricochet separation, a novel nonclogging filtration mechanism (2018), doi:10.1126/sciadv.aat9533

Notes. Deliberately split from the wing-orientation card because it is a distinct mounting with its own measured numbers (62% vs 19% capture, 1673 vs 1161 Pa*s/m) and its own interception surface (trailing-edge glide instead of leading-edge strike); a printed family should offer both orientations as a template switch. Overlap: same relationship to pad_bristle as the wing card, and both are hydrodynamic rather than mechanical sieving, unlike pad_plain or pad_scales. Same evidence limits: the only print is the unstated-process 3D model, so no FDM entry, and the flow dependence caps confidence at 0.6 for a gripper that does not swim. print_scale_mm identical to the wing card on purpose so the two can be printed on one tool for a stroke-direction A/B. No embedded instructions in the fetched text.
