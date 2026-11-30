---
id: blk_high_edge_count_branching_comb
name: High-edge-count branching comb
organism: Anseriformes (ducks, geese) bill lamellae - straining comb along the bill
  margin
structure: A comb whose members branch outward in nested generations from a hub, so
  the number of outer edges rises steeply while the interior stays almost empty. Versions
  of this kind carry tens of fine tines instead of the 4-6 straight blades of a simple
  cruciform comb, with feature widths down to a few hundred microns held over centimetre
  spans.
function: A duck drives water through the lamellar comb at the bill edge and retains
  fine solids on it, straining a large flow with little obstruction. The equivalent
  gripper tool is a fine rake or comb that engages a soft or pasty debris layer along
  many edges at once instead of pushing it aside.
mechanism: Engagement happens at edges rather than faces, so load per edge is small
  and the medium is sheared uniformly around the whole perimeter instead of locally
  at a few blades. A sparse interior displaces only a small fraction of the volume
  the array occupies (under 20 percent of what a solid cylinder of the same radius
  would displace), so the medium flows between the members rather than being plowed.
  Below roughly three members the array stops holding the medium at all, and closely
  spaced pairs set up recirculation between themselves, so member count and spacing
  have to be fixed together.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- 24-arm fractal-like vane with 200 micron minimum feature resolution, methacrylate-based
  photopolymer on a desktop stereolithography machine, Owens, Hart & McKinley 2019
- Detachable textured (ridged) cup liner printed by the same stereolithography route,
  which engages the medium at the wall and prevents it from slipping, Owens, Hart
  & McKinley 2019
actuation:
- passive
- host_jaw
- other
parameters:
- name: comb member count
  min: 4
  max: 24
  unit: count
  note: simple designs use 4-6; the branching design reached 24 and matched reference
    measurements within 1 percent
- name: minimum feature width (tine thickness)
  min: 0.2
  max: 1.0
  unit: mm
  note: 200 micron demonstrated in resin; sub-1 mm high-aspect features over centimetre
    spans are given as the reason to print comb arrays
- name: array radius
  min: 10
  max: 30
  unit: mm
  note: scout reading of the source's 'O(cm) length scales'; no numeric radius in
    the text I read
- name: volume fraction displaced by the array
  min: 5
  max: 20
  unit: '%'
  note: keep the comb interior sparse relative to a solid member of the same radius
- name: minimum member count to hold the medium
  min: 4
  max: 6
  unit: count
  note: more than three members required or the medium is not held securely
- name: adjacent-member spacing
  min: null
  max: null
  unit: mm
  note: not numeric in the source; recirculation arises between neighbouring pairs,
    so spacing is co-designed with count
- name: branching generations
  min: 1
  max: 3
  unit: count
  note: nested tree-like levels are how edge count rises without filling the interior;
    the source describes the construction without fixing a count in the text I read
- name: wall ridge texture on a concave comb face
  min: null
  max: null
  unit: mm
  note: the companion ridged liner grips a soft medium at the wall; ridge pitch not
    stated, but it prints at the same resolution as the comb
references:
- doi: 10.1122/1.5132340
  arxiv: '1910.10785'
  title: Improved Rheometry of Yield Stress Fluids Using Bespoke Fractal 3D Printed
    Vanes
  year: 2019
  resolved: true
tags:
- brush
- capture
- clean
- scrape
confidence: 0.45
status: parked
restricted: false
notes: 'This is a design-rule card for comb arrays, not a print-proven bristle brick:
  every print in the source is stereolithography resin, so fdm_evidence is deliberately
  empty and confidence is the lowest of the batch - a 0.4 mm nozzle FDM version reaches
  only coarse tines (about 1 mm) and perhaps 8-12 members, not 24 at 200 microns.
  actuation includes ''other'' because the source drove the array in rotation with
  a rheometer motor; a gripper version is dragged or spun by the arm. Overlaps pad_bristle
  on ''many fine members'' and is the closest thing in this seed to a debris-capture
  comb (no such brick exists yet). The organism framing is entirely the scout''s -
  the source is rheometer tooling and describes no animal, and bio_scale_mm is a general-knowledge
  value for a duck''s lamellae row that must be re-sourced before promotion. Secondary
  finding worth its own seed later: the detachable ridged liner is an anti-slip ridge
  brick for holding paste on a concave face (conforming pads / lock and hold classes).'
provenance:
  query: 3D printed hair
  seed: s090
  source: arxiv
  worker: s090
  batch: 1
---

# High-edge-count branching comb

Organism: Anseriformes (ducks, geese) bill lamellae - straining comb along the bill margin.

Structure. A comb whose members branch outward in nested generations from a hub, so the number of outer edges rises steeply while the interior stays almost empty. Versions of this kind carry tens of fine tines instead of the 4-6 straight blades of a simple cruciform comb, with feature widths down to a few hundred microns held over centimetre spans.

Function. A duck drives water through the lamellar comb at the bill edge and retains fine solids on it, straining a large flow with little obstruction. The equivalent gripper tool is a fine rake or comb that engages a soft or pasty debris layer along many edges at once instead of pushing it aside.

Mechanism. Engagement happens at edges rather than faces, so load per edge is small and the medium is sheared uniformly around the whole perimeter instead of locally at a few blades. A sparse interior displaces only a small fraction of the volume the array occupies (under 20 percent of what a solid cylinder of the same radius would displace), so the medium flows between the members rather than being plowed. Below roughly three members the array stops holding the medium at all, and closely spaced pairs set up recirculation between themselves, so member count and spacing have to be fixed together.

Scale: organism 20 to 60 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- 24-arm fractal-like vane with 200 micron minimum feature resolution, methacrylate-based photopolymer on a desktop stereolithography machine, Owens, Hart & McKinley 2019
- Detachable textured (ridged) cup liner printed by the same stereolithography route, which engages the medium at the wall and prevents it from slipping, Owens, Hart & McKinley 2019

References:
- Improved Rheometry of Yield Stress Fluids Using Bespoke Fractal 3D Printed Vanes (2019), doi:10.1122/1.5132340

Notes. This is a design-rule card for comb arrays, not a print-proven bristle brick: every print in the source is stereolithography resin, so fdm_evidence is deliberately empty and confidence is the lowest of the batch - a 0.4 mm nozzle FDM version reaches only coarse tines (about 1 mm) and perhaps 8-12 members, not 24 at 200 microns. actuation includes 'other' because the source drove the array in rotation with a rheometer motor; a gripper version is dragged or spun by the arm. Overlaps pad_bristle on 'many fine members' and is the closest thing in this seed to a debris-capture comb (no such brick exists yet). The organism framing is entirely the scout's - the source is rheometer tooling and describes no animal, and bio_scale_mm is a general-knowledge value for a duck's lamellae row that must be re-sourced before promotion. Secondary finding worth its own seed later: the detachable ridged liner is an anti-slip ridge brick for holding paste on a concave face (conforming pads / lock and hold classes).
