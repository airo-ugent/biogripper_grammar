---
id: blk_tapered_backbone_curling_to_log_spiral
name: Tapered backbone curling to log spiral
organism: Octopoda (octopus arm), via the log-spiral curled-arm design cited as ref.
  [9] by Hansen 2026
structure: A slender FDM-printed TPU rod whose cross-section shrinks continuously
  along its length, threaded by friction-fit rigid discs; each disc carries three
  equidistant tendon bores plus a fourth spare bore of fixed radius reserved for an
  endoscopic tool and camera. A hollow cylindrical base housing at the root holds
  three Dynamixel XH430-210T motors on hinges, each on a spool, each pushing a compression
  load cell.
function: It lets one compliant body snake into confined spaces cluttered with cables
  and sensitive equipment, then curl tightly around small objects near its tip while
  a channel through the whole body carries an instrument or camera to the point of
  work.
mechanism: Tendon tension bends the rod, and because the taper makes bending stiffness
  fall toward the tip, curvature concentrates distally instead of kinking at the root,
  so the free end wraps into a logarithmic spiral. Multiple spiral turns raise the
  inward contact force near the tip and make the grasp more secure, while the stiff
  base keeps the tube from collapsing at zero tendon tension. Disc radii, thicknesses
  and spacing all scale by the same logarithmic ratio, which is what makes the curled
  shape self-similar and the whole geometry generatable from a handful of spreadsheet
  parameters.
bio_scale_mm:
- 200.0
- 700.0
print_scale_mm:
- 90.0
- 345.0
fdm_evidence:
- Tapered flexible continuum-robot backbone with friction-fit tendon-routing discs
  and integrated base housing, TPU printed on fused deposition modeling printers,
  Hansen 2026
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: backbone_length
  min: 90
  max: 345
  unit: mm
  note: 345 mm in the validated design; iLogic/CAD scripts scale length freely, so
    a 90 mm brick is the short end of the same parameter set
- name: backbone_base_radius
  min: 11.1
  max: 11.1
  unit: mm
  note: as modelled and built (Fig. 4 caption)
- name: taper_angle
  min: null
  max: null
  unit: deg
  note: 'the paper''s main design knob: swept in simulation and mapped backwards from
    a desired curvature profile; the numeric sweep range is past the 20k-character
    excerpt'
- name: disc_count
  min: null
  max: null
  unit: discs
  note: explicit iLogic parameter; value not in the fetched excerpt
- name: disc_radius_thickness_spacing_ratio
  min: null
  max: null
  unit: '-'
  note: all three scale by one common logarithmic ratio, which is what fixes the curled
    shape
- name: tendon_bores_per_section
  min: 3
  max: 3
  unit: bores
  note: equidistant, so 120 deg apart (angle derived from 'equidistant', not printed
    as a number)
- name: cable_hole_diameter
  min: null
  max: null
  unit: mm
  note: explicit iLogic parameter
- name: instrument_channel_bore
  min: null
  max: null
  unit: mm
  note: unused fourth hole of fixed radius, sized for an endoscopic tool and camera;
    the number is not in the excerpt but the feature is the one to steal for carrying
    a cleaning instrument
references:
- doi: null
  arxiv: '2603.19124'
  title: 'Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design,
    Fabrication, and Modeling'
  year: 2026
  resolved: true
tags:
- reach
- wrap
- grasp
- conform
confidence: 0.8
status: merged
restricted: false
notes: 'OVERLAP: repeats blk_log_spiral and the ''taper'' brick (that brick already
  cites SpiRobs arXiv 2303.09861), and Hansen''s ref. [9] is the same log-spiral geometric-locking
  design. Justification for the card is the new printed evidence and parameters: this
  is the only FDM-explicit paper in the seed (abstract says ''manufactured using fused
  deposition modeling 3D printers''; body attributes anisotropy and micro-structural
  defects to ''the FDM printing process''), it gives a concrete as-built geometry
  (345 mm long, 11.1 mm base radius, TPU at E = 67 MPa, 0-12 N per tendon), and it
  publishes parameterised iLogic/CAD scripts, which is the closest thing in the seed
  to a printable template. Two brick ideas here are not in the library: the through-body
  instrument bore (a direct fit for ''carrying cleaning media and instruments'') and
  the tendon-tension-sensing hinged motor base (Dynamixel XH430 + FX29 load cell),
  which pairs with the existing ''spool'' and ''dxl_joint'' bricks. Caveat for a brick
  scaled to 90-150 mm: the same TPU printing that gives the graded stiffness also
  scatters the effective Young''s modulus spatially, and the authors had to recover
  E by a line search against motion capture to get centimetre-level shape accuracy,
  so expect per-print calibration. bio_scale_mm is the octopus arm size implied by
  the biological lineage the paper cites; the source itself reports no biological
  measurement. No embedded instructions.'
provenance:
  query: tendon-driven continuum robot printed
  seed: s129
  source: arxiv
  worker: s129
  batch: 1
---

# Tapered backbone curling to log spiral

Organism: Octopoda (octopus arm), via the log-spiral curled-arm design cited as ref. [9] by Hansen 2026.

Structure. A slender FDM-printed TPU rod whose cross-section shrinks continuously along its length, threaded by friction-fit rigid discs; each disc carries three equidistant tendon bores plus a fourth spare bore of fixed radius reserved for an endoscopic tool and camera. A hollow cylindrical base housing at the root holds three Dynamixel XH430-210T motors on hinges, each on a spool, each pushing a compression load cell.

Function. It lets one compliant body snake into confined spaces cluttered with cables and sensitive equipment, then curl tightly around small objects near its tip while a channel through the whole body carries an instrument or camera to the point of work.

Mechanism. Tendon tension bends the rod, and because the taper makes bending stiffness fall toward the tip, curvature concentrates distally instead of kinking at the root, so the free end wraps into a logarithmic spiral. Multiple spiral turns raise the inward contact force near the tip and make the grasp more secure, while the stiff base keeps the tube from collapsing at zero tendon tension. Disc radii, thicknesses and spacing all scale by the same logarithmic ratio, which is what makes the curled shape self-similar and the whole geometry generatable from a handful of spreadsheet parameters.

Scale: organism 200 to 700 mm; proposed brick 90 to 345 mm.

FDM evidence:
- Tapered flexible continuum-robot backbone with friction-fit tendon-routing discs and integrated base housing, TPU printed on fused deposition modeling printers, Hansen 2026

References:
- Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design, Fabrication, and Modeling (2026), arXiv:2603.19124

Notes. OVERLAP: repeats blk_log_spiral and the 'taper' brick (that brick already cites SpiRobs arXiv 2303.09861), and Hansen's ref. [9] is the same log-spiral geometric-locking design. Justification for the card is the new printed evidence and parameters: this is the only FDM-explicit paper in the seed (abstract says 'manufactured using fused deposition modeling 3D printers'; body attributes anisotropy and micro-structural defects to 'the FDM printing process'), it gives a concrete as-built geometry (345 mm long, 11.1 mm base radius, TPU at E = 67 MPa, 0-12 N per tendon), and it publishes parameterised iLogic/CAD scripts, which is the closest thing in the seed to a printable template. Two brick ideas here are not in the library: the through-body instrument bore (a direct fit for 'carrying cleaning media and instruments') and the tendon-tension-sensing hinged motor base (Dynamixel XH430 + FX29 load cell), which pairs with the existing 'spool' and 'dxl_joint' bricks. Caveat for a brick scaled to 90-150 mm: the same TPU printing that gives the graded stiffness also scatters the effective Young's modulus spatially, and the authors had to recover E by a line search against motion capture to get centimetre-level shape accuracy, so expect per-print calibration. bio_scale_mm is the octopus arm size implied by the biological lineage the paper cites; the source itself reports no biological measurement. No embedded instructions.
