---
id: blk_ladybird_elytra_push_off_righting_shell
name: Ladybird elytra push-off righting shell
organism: Coccinellidae (ladybird beetles, genus Coccinella), paired elytra and their
  basal articulation
structure: Two hardened, convex forewing cases meeting on the dorsal midline and hinged
  at the shoulders, so each swings out obliquely while the hindwing unfolds beneath.
  The free outer rim is a smooth curved edge that can bear directly on the substrate.
function: A ladybird turned onto its back cannot reach the ground with its short legs,
  so it opens the elytra as an extra limb and pushes on the substrate to roll upright,
  closing them again afterwards. Shut, the same cases shield the hindwing and spread
  impact loads over the body.
mechanism: 'An obliquely deployed curved shell turns a mostly vertical push into a
  rolling moment about the body axis, and the domed rim grips at any azimuth. The
  printed copy keeps both features: a warped semi-spherical shell driven through two
  planes of motion tilts a top-heavy payload past vertical, and the dome diffuses
  free-fall impact instead of rebounding like a stick-and-hinge part.'
bio_scale_mm:
- 5.0
- 10.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Artificial wing-like limb, backpack shell, 3D-printed angle tool and obstacles for
  the tests, printer and material not stated in the readable excerpt, Marques 2024
actuation:
- servo
- other
parameters:
- name: wing_root_rotation_deg
  min: 45
  max: 112
  unit: deg
  note: primitive pin-jointed wing rotated up to 45° relative to the body plane; the
    bio-inspired wing reached a tilting angle of 112°
- name: shell_curvature
  min: null
  max: null
  unit: '-'
  note: warped semi-sphere / semi-circular shell along the body axis; no radius or
    wall thickness reported
- name: righting_tilt_threshold_deg
  min: 90
  max: 98
  unit: deg
  note: 90° is the minimum the insect must reach; the first shell curvature was cut
    at 98° and proved marginal when foot grip was poor
- name: max_slope_righted_deg
  min: 98
  max: 150
  unit: deg
  note: bio-inspired wing and the lighter bar-type limb righted on slopes up to 150°;
    the primitive wing stalled on its side at 98°
- name: slope_test_increment_deg
  min: 15
  max: 15
  unit: deg
  note: increments of the printed base holding the acrylic board
- name: attachment_points
  min: 1
  max: 2
  unit: count
  note: single-point mount on the first dorsal section leaves the exoskeleton free
    to roll; 2- or 3-point mounts locked the sections and failed basic obstacles
- name: payload_to_body_mass_ratio
  min: 1
  max: 3
  unit: '-'
  note: host cockroach carries up to 3x its weight, but once the payload passes body
    mass the centre of mass leaves the body and the animal lands on its back
- name: drop_height_mm
  min: 300
  max: 300
  unit: mm
  note: free-fall release height; success scored over n=100 drops per configuration
    on 150 gsm paper, 20-50 mm stones and hardwood-fibre soil
references:
- doi: 10.1038/s44182-024-00009-w
  arxiv: null
  title: Cyborg insect repeatable self-righting locomotion assistance using bio-inspired
    3D printed artificial limb
  year: 2024
  resolved: true
tags:
- reach
- lock
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Class fit: an insect mechanism (Coccinellidae elytra and their joint) built
  as a printed part. The source never names a printer, filament or resin, so fdm_evidence
  is empty under the no-inference rule even though the article title says 3D printed;
  the Methods section sits beyond the 20,000-character extract I was given, so the
  filament may well be stated there. bio_scale_mm [5, 10] is NOT reported by the paper:
  it is the general adult size of a ladybird, entered so the field is not blank, and
  flagged as source-unreported; the paper''s own sizes are all angular or the host
  cockroach''s. print_scale_mm [40, 80] chosen as a fingertip- or wrist-mounted deployable
  shell that clears a 50-90 mm cobot finger, since the paper states no dimension for
  its printed wing. Measured values recorded: 112° achieved tilt, 45° primitive wing
  rotation, 98° first-shell limit, 150° maximum slope righted, 15° test increments,
  300 mm drop, n=100 per condition, up to 3x body-weight payload, 20-50 mm stone substrate.
  Drive is a miniature slide-screw stepper linear motor (Sxiaoxia U79) in a piston-slider-crank,
  hence servo+other. The same paper describes a second mechanism I folded in rather
  than carding: the host cockroach (Gromphadorhina portentosa) warps its body into
  an inverted hyperbolic paraboloid (saddle) so head and abdomen tip touch the ground
  and it can lever up at 90°, plus a lightweight ''bar-type'' shell variant. Overlap:
  no existing brick is a deployable push-off shell; the nearest are the `flexure`
  family (print-in-place hinge at the wing root) and `return_strip` for the restoring
  element; the brick is a reorientation/bracing tab, not a cleaning face, so its value
  is pose recovery and edge push-off in tight spots.'
provenance:
  query: 3D printed insect claw
  seed: c022
  source: s2
  worker: c022
  batch: 4
---

# Ladybird elytra push-off righting shell

Organism: Coccinellidae (ladybird beetles, genus Coccinella), paired elytra and their basal articulation.

Structure. Two hardened, convex forewing cases meeting on the dorsal midline and hinged at the shoulders, so each swings out obliquely while the hindwing unfolds beneath. The free outer rim is a smooth curved edge that can bear directly on the substrate.

Function. A ladybird turned onto its back cannot reach the ground with its short legs, so it opens the elytra as an extra limb and pushes on the substrate to roll upright, closing them again afterwards. Shut, the same cases shield the hindwing and spread impact loads over the body.

Mechanism. An obliquely deployed curved shell turns a mostly vertical push into a rolling moment about the body axis, and the domed rim grips at any azimuth. The printed copy keeps both features: a warped semi-spherical shell driven through two planes of motion tilts a top-heavy payload past vertical, and the dome diffuses free-fall impact instead of rebounding like a stick-and-hinge part.

Scale: organism 5 to 10 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- Artificial wing-like limb, backpack shell, 3D-printed angle tool and obstacles for the tests, printer and material not stated in the readable excerpt, Marques 2024

References:
- Cyborg insect repeatable self-righting locomotion assistance using bio-inspired 3D printed artificial limb (2024), doi:10.1038/s44182-024-00009-w

Notes. Class fit: an insect mechanism (Coccinellidae elytra and their joint) built as a printed part. The source never names a printer, filament or resin, so fdm_evidence is empty under the no-inference rule even though the article title says 3D printed; the Methods section sits beyond the 20,000-character extract I was given, so the filament may well be stated there. bio_scale_mm [5, 10] is NOT reported by the paper: it is the general adult size of a ladybird, entered so the field is not blank, and flagged as source-unreported; the paper's own sizes are all angular or the host cockroach's. print_scale_mm [40, 80] chosen as a fingertip- or wrist-mounted deployable shell that clears a 50-90 mm cobot finger, since the paper states no dimension for its printed wing. Measured values recorded: 112° achieved tilt, 45° primitive wing rotation, 98° first-shell limit, 150° maximum slope righted, 15° test increments, 300 mm drop, n=100 per condition, up to 3x body-weight payload, 20-50 mm stone substrate. Drive is a miniature slide-screw stepper linear motor (Sxiaoxia U79) in a piston-slider-crank, hence servo+other. The same paper describes a second mechanism I folded in rather than carding: the host cockroach (Gromphadorhina portentosa) warps its body into an inverted hyperbolic paraboloid (saddle) so head and abdomen tip touch the ground and it can lever up at 90°, plus a lightweight 'bar-type' shell variant. Overlap: no existing brick is a deployable push-off shell; the nearest are the `flexure` family (print-in-place hinge at the wing root) and `return_strip` for the restoring element; the brick is a reorientation/bracing tab, not a cleaning face, so its value is pose recovery and edge push-off in tight spots.
