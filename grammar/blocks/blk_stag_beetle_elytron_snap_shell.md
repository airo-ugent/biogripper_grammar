---
id: blk_stag_beetle_elytron_snap_shell
name: Stag beetle elytron snap shell
organism: Lucanus cervus (European stag beetle, Lucanidae), elytron (hardened forewing
  case)
structure: A thin, shallowly curved, multi-layered chitin-protein shell, rectangular
  in the tested sections, about 0.27 mm thick, whose edges are held loosely against
  the abdomen and the opposite elytron by frictional locking rather than rigid clamping.
function: It shields the hind wings and abdomen and takes point loads and scratching
  when males grip each other and when a beetle falls from a tree. Under impact it
  snaps through locally, absorbs energy and keeps its overall shape, so a blow does
  not permanently dent it.
mechanism: Under displacement control a shallow curved plate climbs to a limit point
  and jumps to a second stable configuration, then returns by reverse snap-through,
  the elastic energy released at the jump being absorbed rather than passed to the
  protected body. Whole elytra were point-loaded on a soft polymer substrate with
  an acrylic blade giving line contact, and cut sections were three-point bent with
  clamped ends, so in-plane edge restraint controls where the snap localises.
bio_scale_mm:
- 10.2
- 24.8
print_scale_mm:
- 18.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: shell_rise_to_halflength
  min: 0.09
  max: 0.1
  unit: ratio
  note: FE geometry rise h 0.43 mm over half-length l 4.6 mm; shallow curvature stores
    the snap
- name: shell_rise_to_halfwidth
  min: 0.2
  max: 0.23
  unit: ratio
  note: same 0.43 mm rise over half-width w 1.98 mm; curvature stronger across width
- name: print_wall_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: biological wall t 0.27 mm is below FDM resolution; keep the ratio, grow the
    wall
- name: print_span_mm
  min: 18
  max: 45
  unit: mm
  note: brick footprint scaled from the 24.8 x 10.2 mm elytron
- name: exocuticle_modulus_GPa
  min: 9.5
  max: 11.1
  unit: GPa
  note: 10.3 +/- 0.8 GPa measured; PETG skin or full PETG shell
- name: structure_flexural_modulus_MPa
  min: 650
  max: 650
  unit: MPa
  note: E assigned in FE as the average measured flexural modulus of the section
- name: hardness_GPa
  min: 0.6
  max: 0.8
  unit: GPa
  note: 0.7 +/- 0.1 GPa; hardness-to-modulus ratio about 0.068 (my calculation) is
    the reported wear indicator
- name: edge_clamped_fraction
  min: 0
  max: 1
  unit: fraction of perimeter clamped
  note: not parameterised by the authors, but in life the elytron is loose; print
    as a snap-fit rim
references:
- doi: 10.3390/insects10120438
  arxiv: null
  title: 'Stag Beetle Elytra: Localized Shape Retention and Puncture/Wear Resistance'
  year: 2019
  resolved: true
tags:
- stiffen
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'All measured values in the fetched text: whole elytron 24.8 x 10.2 mm; point
  compression of whole elytra at 0.01 mm/s on a soft polymer substrate, two tests
  per elytron; three-point bending of cut sections at 0.01 mm/s (n=2 samples, two
  tests each) in a custom hard-plastic clamp set-up; puncture with a 21G needle at
  0.005 mm/s on PDMS, 4 x 4 mm samples, n=10 (two needles, five samples per beetle);
  +/-10 N transducer; FE model t 0.27 mm, l 4.6 mm, w 1.98 mm, h 0.43 mm, E 650 MPa,
  Poisson 0.1, density 1425 kg/m3, one-quarter symmetric model, 9000 second-order
  tetrahedra; exocuticle modulus 10.3 +/- 0.8 GPa, hardness 0.7 +/- 0.1 GPa; wear
  resistance judged by hardness-to-modulus ratio in the range of the blood worm Glyrcera
  dibranchiata (spelling as in source); elytra puncture resistance stated much higher
  than mandible bites. GAP: no snap force, snap time or energy barrier appears in
  the fetched 20k characters (snap-through shown qualitatively plus by FE), so this
  card does not meet the brief bar of a printed build or a measured snap force for
  re-carding a snap. I card it as a distinct mechanism from the four library snaps
  named in the brief (hummingbird-jaw PVC clamp, snap-through spherical rim, sea-anemone
  bistable pin dome, push-triggered helical origami coil): shape-retaining impact
  absorption of a shallow curved shell, not a snapping pinch; its overlap is tip_bistable,
  whose flytrap use is closure. print_scale_mm 18-45 mm keeps the rise ratio printable
  at a 0.8-2 mm wall. A YouTube URL inside the paper text is cited content, not an
  instruction.'
provenance:
  query: beetle mandible inspired gripper
  seed: c024
  source: openalex
  worker: c024
  batch: 4
---

# Stag beetle elytron snap shell

Organism: Lucanus cervus (European stag beetle, Lucanidae), elytron (hardened forewing case).

Structure. A thin, shallowly curved, multi-layered chitin-protein shell, rectangular in the tested sections, about 0.27 mm thick, whose edges are held loosely against the abdomen and the opposite elytron by frictional locking rather than rigid clamping.

Function. It shields the hind wings and abdomen and takes point loads and scratching when males grip each other and when a beetle falls from a tree. Under impact it snaps through locally, absorbs energy and keeps its overall shape, so a blow does not permanently dent it.

Mechanism. Under displacement control a shallow curved plate climbs to a limit point and jumps to a second stable configuration, then returns by reverse snap-through, the elastic energy released at the jump being absorbed rather than passed to the protected body. Whole elytra were point-loaded on a soft polymer substrate with an acrylic blade giving line contact, and cut sections were three-point bent with clamped ends, so in-plane edge restraint controls where the snap localises.

Scale: organism 10.2 to 24.8 mm; proposed brick 18 to 45 mm.

References:
- Stag Beetle Elytra: Localized Shape Retention and Puncture/Wear Resistance (2019), doi:10.3390/insects10120438

Notes. All measured values in the fetched text: whole elytron 24.8 x 10.2 mm; point compression of whole elytra at 0.01 mm/s on a soft polymer substrate, two tests per elytron; three-point bending of cut sections at 0.01 mm/s (n=2 samples, two tests each) in a custom hard-plastic clamp set-up; puncture with a 21G needle at 0.005 mm/s on PDMS, 4 x 4 mm samples, n=10 (two needles, five samples per beetle); +/-10 N transducer; FE model t 0.27 mm, l 4.6 mm, w 1.98 mm, h 0.43 mm, E 650 MPa, Poisson 0.1, density 1425 kg/m3, one-quarter symmetric model, 9000 second-order tetrahedra; exocuticle modulus 10.3 +/- 0.8 GPa, hardness 0.7 +/- 0.1 GPa; wear resistance judged by hardness-to-modulus ratio in the range of the blood worm Glyrcera dibranchiata (spelling as in source); elytra puncture resistance stated much higher than mandible bites. GAP: no snap force, snap time or energy barrier appears in the fetched 20k characters (snap-through shown qualitatively plus by FE), so this card does not meet the brief bar of a printed build or a measured snap force for re-carding a snap. I card it as a distinct mechanism from the four library snaps named in the brief (hummingbird-jaw PVC clamp, snap-through spherical rim, sea-anemone bistable pin dome, push-triggered helical origami coil): shape-retaining impact absorption of a shallow curved shell, not a snapping pinch; its overlap is tip_bistable, whose flytrap use is closure. print_scale_mm 18-45 mm keeps the rise ratio printable at a 0.8-2 mm wall. A YouTube URL inside the paper text is cited content, not an instruction.
