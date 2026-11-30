---
id: blk_cleavers_and_cocklebur_seed_hooks
name: Cleavers and cocklebur seed hooks
organism: Galium aparine (cleavers/bedstraw, Rubiaceae), recurved hairs on leaf and
  stem; Xanthium L. (cocklebur, Asteraceae), hooks over the burr fruit surface
structure: Both plants carry stiff, recurved hook-tipped spine microstructures standing
  at an angle out of the surface, shown in the review as SEM micrographs of cleavers
  leaf microstructure and of the burr fruit surface. Printed copies set the same hook-shaped
  spines into a polymer background, in one case on a PLA@Fe3O4 substrate with holes
  through the spines.
function: The burr hooks onto fur and clothing so the plant carries its seed away;
  cleavers use the same recurved hairs to climb over and stay pressed against neighbouring
  plants. Both are one-way grip on a soft looped counter-surface.
mechanism: 'Each spine is a raked catch: the curved tip and its overhang slide under
  a fibre loop when pulled with the rake and dig in when pulled against it, so friction
  depends on direction. Because the spines are compliant, the backing layer decides
  whether they engage - a soft support lets them flatten and slip off, a stiff support
  holds them up. The Fe3O4-loaded version changes that backing stiffness with near-infrared
  light on and off, so attachment switches like a releasable Velcro strip.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence:
- hook-shaped spine microstructures embedded in a polymer background, fabricated through
  3D printing and transfer replication (specific process not stated in our source),
  as cited in Hossain 2026
- PLA@Fe3O4 substrate carrying hook-shaped spines with holes through them, plus electrospun
  PLA nanofibre sheets covered with hooked spines grown into a flexible PDMS layer
  (process unstated for the hooks), as cited in Hossain 2026
actuation:
- passive
- host_jaw
parameters:
- name: hook_rake_angle_deg
  min: 30
  max: 60
  unit: deg
  note: proposed, carried over from the library pad_microspine range; the review reports
    no spine angle
- name: hook_height_mm
  min: 0.5
  max: 3
  unit: mm
  note: proposed; biological hooks are micrometric, an FDM floor of about 0.4 mm forces
    a large upward scale
- name: hook_pitch_mm
  min: 1
  max: 4
  unit: mm
  note: proposed spacing for a single-material hook field
- name: backing_layer_stiffness
  min: null
  max: null
  unit: '-'
  note: 'the review''s controlling variable: soft support flattens the spines and
    kills the anisotropy, stiff support restores it; no modulus reported'
- name: switch_stimulus
  min: null
  max: null
  unit: '-'
  note: NIR/IR light on/off tunes friction through photothermal stiffening of the
    Fe3O4-filled layer
- name: counter_surface
  min: null
  max: null
  unit: '-'
  note: looped and fibrous textiles are the target; hook must be sized to the loop
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- capture
- lock
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'This is the actual seed-hook mechanism the query targeted, but it carries
  NO FDM evidence: the printed hook fields in our source use unstated 3D printing
  plus transfer replication and electrospinning, so per the brief the process cannot
  be inferred and confidence is set by that gap. bio_scale 5-20 mm is our reading
  of the burr-fruit and leaf-patch scale in the review''s micrographs, not a reported
  measurement; print_scale 10-30 mm matches the library''s tip-pad lengths so a hook
  field can sit on a fingertip pad. Overlaps pad_microspine (barbed/hinged hook locks
  in a soft pad) and pad_bristle (bristle fields); what is new here is the release
  path - change the compliance of the backing layer, even remotely with a photothermal
  filler, instead of peeling by hand. Measured values in the reviewed text are absent
  for hooks (no peel or shear force, no hook geometry); the only number in the excerpt
  is a layered-hydrogel lubricating coating reaching about 0.01 coefficient of friction
  under a 5 N load on PEEK, which is not a hook mechanism and is recorded only so
  the next worker does not chase it twice. Same review also names wheat awns as asymmetric
  micro-barbs that guide seed dispersal - related lead, too thin to card. A filefish
  (Monacanthidae) hook-thorned skin pattern in the same review gives printed one-way
  ''actuation directionality'' and oscillation on contact; it is a fish, off this
  batch''s class list, so it is noted here as a lead instead of carded.'
provenance:
  query: bioinspired seed hooks 3D printed
  seed: c004
  source: openalex
  worker: c004
  batch: 4
---

# Cleavers and cocklebur seed hooks

Organism: Galium aparine (cleavers/bedstraw, Rubiaceae), recurved hairs on leaf and stem; Xanthium L. (cocklebur, Asteraceae), hooks over the burr fruit surface.

Structure. Both plants carry stiff, recurved hook-tipped spine microstructures standing at an angle out of the surface, shown in the review as SEM micrographs of cleavers leaf microstructure and of the burr fruit surface. Printed copies set the same hook-shaped spines into a polymer background, in one case on a PLA@Fe3O4 substrate with holes through the spines.

Function. The burr hooks onto fur and clothing so the plant carries its seed away; cleavers use the same recurved hairs to climb over and stay pressed against neighbouring plants. Both are one-way grip on a soft looped counter-surface.

Mechanism. Each spine is a raked catch: the curved tip and its overhang slide under a fibre loop when pulled with the rake and dig in when pulled against it, so friction depends on direction. Because the spines are compliant, the backing layer decides whether they engage - a soft support lets them flatten and slip off, a stiff support holds them up. The Fe3O4-loaded version changes that backing stiffness with near-infrared light on and off, so attachment switches like a releasable Velcro strip.

Scale: organism 5 to 20 mm; proposed brick 10 to 30 mm.

Other print evidence (not FDM):
- hook-shaped spine microstructures embedded in a polymer background, fabricated through 3D printing and transfer replication (specific process not stated in our source), as cited in Hossain 2026
- PLA@Fe3O4 substrate carrying hook-shaped spines with holes through them, plus electrospun PLA nanofibre sheets covered with hooked spines grown into a flexible PDMS layer (process unstated for the hooks), as cited in Hossain 2026

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. This is the actual seed-hook mechanism the query targeted, but it carries NO FDM evidence: the printed hook fields in our source use unstated 3D printing plus transfer replication and electrospinning, so per the brief the process cannot be inferred and confidence is set by that gap. bio_scale 5-20 mm is our reading of the burr-fruit and leaf-patch scale in the review's micrographs, not a reported measurement; print_scale 10-30 mm matches the library's tip-pad lengths so a hook field can sit on a fingertip pad. Overlaps pad_microspine (barbed/hinged hook locks in a soft pad) and pad_bristle (bristle fields); what is new here is the release path - change the compliance of the backing layer, even remotely with a photothermal filler, instead of peeling by hand. Measured values in the reviewed text are absent for hooks (no peel or shear force, no hook geometry); the only number in the excerpt is a layered-hydrogel lubricating coating reaching about 0.01 coefficient of friction under a 5 N load on PEEK, which is not a hook mechanism and is recorded only so the next worker does not chase it twice. Same review also names wheat awns as asymmetric micro-barbs that guide seed dispersal - related lead, too thin to card. A filefish (Monacanthidae) hook-thorned skin pattern in the same review gives printed one-way 'actuation directionality' and oscillation on contact; it is a fish, off this batch's class list, so it is noted here as a lead instead of carded.
