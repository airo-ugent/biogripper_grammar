---
id: blk_wild_wheat_awn_reversed_microrelief
name: Wild wheat awn reversed microrelief
organism: Poaceae wild wheat awn (the abstract names only 'wild wheat awn' and 'asymmetric
  plant microstructures'; no genus or species given)
structure: The awn is the stiff bristle-like spine projecting from the seed; the source
  describes its surface as carrying asymmetric microstructures, relief elements that
  lean one way along the awn. Each element therefore presents a shallow ramp to a
  body sliding one way and a steep face to a body sliding the other.
function: It gives the seed strong one-way friction, which the source cites for targeted
  anchorage and for successful dispersal. The seed holds when dragged against the
  lean and slides or releases when dragged with it, with no glue, suction or fluid
  involved.
mechanism: Sliding with the lean loads the shallow faces, the elements fold aside
  and both true contact area and tangential force stay small. Sliding against the
  lean loads the steep faces, the elements cannot fold, they dig into the opposing
  surface and the tangential resistance rises, so the friction ratio comes from relief
  geometry and element compliance rather than from adhesion. Because the asymmetry
  is geometric it keeps working on rough, dirty or damp surfaces where a smooth high-friction
  pad would fail, and it rectifies any back-and-forth axial stroke into net stepping.
bio_scale_mm:
- 5.0
- 80.0
print_scale_mm:
- 20.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Polymer microactuators carrying 3D-printed asymmetric microrelief; material and
  print process not stated in the abstract, Ma 2018
actuation:
- passive
- host_jaw
parameters:
- name: relief element height
  min: 0.3
  max: 2.0
  unit: mm
  note: leaning element that must bend in the easy direction; no value in source,
    proposed for one to five printed layers
- name: relief element pitch
  min: 1.0
  max: 6.0
  unit: mm
  note: spacing along the sliding direction; no value in source, chosen so at least
    5-10 periods fit on a fingertip pad
- name: forward (shallow) face angle
  min: 10
  max: 40
  unit: deg
  note: ramp the counterface rides up; no value in source
- name: retrograde (steep) face angle
  min: 55
  max: 88
  unit: deg
  note: digging face; the gap between the two angles is the design dial for the friction
    ratio; no value in source
- name: relief strip length along slide
  min: 20
  max: 60
  unit: mm
  note: fingertip/segment scale so the pad stays a brick; proposed, not from source
- name: compliant backing thickness
  min: 1.0
  max: 4.0
  unit: mm
  note: TPU layer that lets the elements deflect in the easy direction; proposed,
    not from source
- name: grain direction of the relief field
  min: 0
  max: 180
  unit: deg
  note: orientation of the lean on the pad face; sets which way the pad resists slip;
    proposed
references:
- doi: 10.1002/smll.201802931
  arxiv: null
  title: Bioinspired 3D Printed Locomotion Devices Based on Anisotropic Friction
  year: 2018
  resolved: true
tags:
- adhere
- wipe
- scrape
- conform
- lock
confidence: 0.62
status: verified
restricted: false
notes: 'OVERLAP: same directional-friction principle as blk_angled_bristle_array_anisotropic,
  blk_caterpillar_asymmetric_friction_foot, blk_elytral_microtrichia_directional_friction_interlock,
  blk_reversed_incline_papillae_band, blk_gecko_directional_micro_wedge_traction,
  blk_backward_raked_setae_anchor_band and the pad_scales/snake-scale line. What this
  card adds is the plant instance as a continuous relief/ramp field rather than discrete
  hairs, plus the only printed-asymmetric-relief reference this seed found. SCALE
  CHOICE: bio range is the relief-bearing part of an awn; the source gives no dimensions,
  so [5, 80] mm is my estimate for the appendage, not a reported figure. Print range
  sized as a fingertip pad strip (20-90 mm) so 5-20 relief periods fit on the face
  at 1-6 mm pitch. EVIDENCE GAP: no source in this seed states fused filament or a
  filament material, so fdm_evidence is empty and the class requirement ''FDM evidence
  required'' is NOT satisfied here; the printed relief is only reported as ''3D printed''
  with the process unstated, which is why the print sits in other_print_evidence.
  Confidence is geometry-based feasibility (a mm-scale leaning relief is printable
  in TPU on a 0.2-0.4 mm nozzle), not reproduced evidence - treat 0.62 as an upper
  bound until a filament print is found. The awn''s humidity-driven bending, which
  drives the real seed, is NOT claimed by this abstract and is deliberately absent
  from mechanism.'
provenance:
  query: bioinspired anisotropic friction 3D printed
  seed: g027
  source: crossref
  worker: g027
  batch: 3
---

# Wild wheat awn reversed microrelief

Organism: Poaceae wild wheat awn (the abstract names only 'wild wheat awn' and 'asymmetric plant microstructures'; no genus or species given).

Structure. The awn is the stiff bristle-like spine projecting from the seed; the source describes its surface as carrying asymmetric microstructures, relief elements that lean one way along the awn. Each element therefore presents a shallow ramp to a body sliding one way and a steep face to a body sliding the other.

Function. It gives the seed strong one-way friction, which the source cites for targeted anchorage and for successful dispersal. The seed holds when dragged against the lean and slides or releases when dragged with it, with no glue, suction or fluid involved.

Mechanism. Sliding with the lean loads the shallow faces, the elements fold aside and both true contact area and tangential force stay small. Sliding against the lean loads the steep faces, the elements cannot fold, they dig into the opposing surface and the tangential resistance rises, so the friction ratio comes from relief geometry and element compliance rather than from adhesion. Because the asymmetry is geometric it keeps working on rough, dirty or damp surfaces where a smooth high-friction pad would fail, and it rectifies any back-and-forth axial stroke into net stepping.

Scale: organism 5 to 80 mm; proposed brick 20 to 90 mm.

Other print evidence (not FDM):
- Polymer microactuators carrying 3D-printed asymmetric microrelief; material and print process not stated in the abstract, Ma 2018

References:
- Bioinspired 3D Printed Locomotion Devices Based on Anisotropic Friction (2018), doi:10.1002/smll.201802931

Notes. OVERLAP: same directional-friction principle as blk_angled_bristle_array_anisotropic, blk_caterpillar_asymmetric_friction_foot, blk_elytral_microtrichia_directional_friction_interlock, blk_reversed_incline_papillae_band, blk_gecko_directional_micro_wedge_traction, blk_backward_raked_setae_anchor_band and the pad_scales/snake-scale line. What this card adds is the plant instance as a continuous relief/ramp field rather than discrete hairs, plus the only printed-asymmetric-relief reference this seed found. SCALE CHOICE: bio range is the relief-bearing part of an awn; the source gives no dimensions, so [5, 80] mm is my estimate for the appendage, not a reported figure. Print range sized as a fingertip pad strip (20-90 mm) so 5-20 relief periods fit on the face at 1-6 mm pitch. EVIDENCE GAP: no source in this seed states fused filament or a filament material, so fdm_evidence is empty and the class requirement 'FDM evidence required' is NOT satisfied here; the printed relief is only reported as '3D printed' with the process unstated, which is why the print sits in other_print_evidence. Confidence is geometry-based feasibility (a mm-scale leaning relief is printable in TPU on a 0.2-0.4 mm nozzle), not reproduced evidence - treat 0.62 as an upper bound until a filament print is found. The awn's humidity-driven bending, which drives the real seed, is NOT claimed by this abstract and is deliberately absent from mechanism.
