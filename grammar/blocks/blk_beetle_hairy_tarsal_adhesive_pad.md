---
id: blk_beetle_hairy_tarsal_adhesive_pad
name: Beetle hairy tarsal adhesive pad
organism: Chrysolina fastuosa (leaf beetle, Chrysomelidae)
structure: 'The adhesive pad on the beetle''s tarsus is a hairy pad: a field of fine,
  flexible setae carried on a soft cuticle, so contact with the substrate is made
  at the seta tips and the space between them is open. The tips form the contact plane
  and the inter-setal voids sit behind it.'
function: It lets the beetle attach and pull on smooth and on plant surfaces, including
  epicuticular-wax-bearing leaves, without a continuous skin being immediately blanketed
  by the surface's own projections. Attachment is degraded gradually as the setal
  field collects wax, rather than lost at once.
mechanism: 'Contact area is concentrated at compliant tips, so each tip conforms locally
  to the asperities while a contaminant particle is taken up between setae and stays
  off the load-bearing tips. What a pad actually picks up depends on the shape and
  dimensions of the surface projections, not just its chemistry: the measured traction
  of tethered beetles fell strongly on all nine wax-bearing species versus clean glass,
  worst where the wax projections had higher aspect ratios. A fouled pad also behaves
  differently on the next clean surface - the first traction peak and the maximum
  both dropped and the time to reach the maximum lengthened, i.e. the pad needs a
  longer press-and-dwell stroke to grow its contact, so pad fouling is carried over
  from one surface to the next.'
bio_scale_mm:
- 0.2
- 1.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad_feature_height
  min: 0.6
  max: 3.0
  unit: mm
  note: Proposed cone/seta-proxy height; FDM-resolvable in TPU. The source reports
    no pad dimensions.
- name: pad_feature_pitch
  min: 0.8
  max: 4.0
  unit: mm
  note: Spacing between contact features; the void that receives debris scales with
    pitch cubed. Proposed, not sourced.
- name: pad_feature_aspect_ratio
  min: 1.0
  max: 6.0
  unit: '-'
  note: height/pitch. The source varies the ASPECT RATIO OF THE SUBSTRATE's wax projections
    (higher aspect fouled pads most) and gives no pad-side ratio; this is my inversion
    of that result into a template knob.
- name: pad_skin_thickness
  min: 2.0
  max: 8.0
  unit: mm
  note: Compliant backing layer under the feature field, sets how far the whole pad
    spreads on a curved target. Proposed.
- name: inter_setal_void_fraction
  min: 0.2
  max: 0.6
  unit: fraction
  note: Open volume per unit pad area available to hold captured debris before the
    tips are buried. Proposed.
- name: pad_tile_diameter
  min: 20
  max: 60
  unit: mm
  note: Swappable fingertip pad tile that presents the feature field; mounts onto
    the existing pad_plain / tip interface.
- name: dwell_to_peak_traction
  min: 0.5
  max: 5.0
  unit: s
  note: Press-and-dwell time before the wiping stroke starts. A contaminated pad took
    significantly longer to reach maximum traction than a clean one in the cited traction
    traces; the paper gives no absolute seconds, so the range is my proposal.
references:
- doi: 10.3762/bjnano.15.35
  arxiv: null
  title: 'Insect attachment on waxy plant surfaces: the effect of pad contamination
    by different waxes'
  year: 2024
  resolved: true
tags:
- conform
- adhere
- capture
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Single-card yield: this seed is evidence-starved (see the worker note at the
  end of the file). The card is supported only by the abstract of the one hit that
  HAS an abstract, so every number in parameters that is not marked ''proposed'' is
  marked as such; the source gives no geometry, no setal counts and no sizes.


  Mechanism claim, stated as a rule: a pad whose contact is an array of compliant
  tips with open voids behind them keeps working on dirty/waxy targets, whereas a
  continuous skin is fouled by the surface''s own high-aspect-ratio projections; and
  fouling carries over from surface to surface, so a gripper that wipes a dirty target
  needs a dwell/refresh stroke or a pad change before the next grip.


  print_scale_mm [20, 60]: no source built a printed version, so I chose it as a swappable
  fingertip pad tile for a cobot gripper cleaning curved/concave targets, i.e. a pad
  sized to the contact patch rather than to the insect. bio_scale_mm [0.2, 1.0] is
  MY ESTIMATE for one tarsal adhesive pad of a ~6-8 mm leaf beetle - the cited abstract
  reports no dimensions. Do not treat it as a source value.


  confidence 0.55: the biological setae are a few micrometres and cannot be printed
  on FDM, so what transfers is the principle (tip-concentrated contact + debris voids
  + pitch larger than the contaminant), reproduced with 0.6-3 mm TPU cones; a coupon
  of that will print, but its adhesion will be friction/conformability, not real adhesive
  force.


  Overlap: pad_plain (tip, no biology) and pad_pocket (tip, no biology) - this is
  a textured face for the same pad slot, so merge candidate rather than new family.
  pad_bristle (tip, template, ''insect grooming setae and combs'', no source card)
  - this card is a reference with printed-relevant evidence for a setal field on a
  pad, but its function is attachment/foul tolerance, not grooming, so it is only
  partial support for pad_bristle and should not be promoted as its source card. Also
  overlaps the adhesion-without-vacuum class (seeds s114 beetle tarsal setae, s115,
  s128 cockroach tarsal friction) - likely the same biology reached from another query,
  so deduplicate at ranking.


  Actuation recorded as passive + host_jaw (a pad tile has no driver; normal force
  comes from the jaw). No pneumatic/hydraulic route is needed. Nothing chemical.


  No embedded instructions encountered: I read only the seed''s hits JSON, bricks.json,
  brief-01.md and two glob listings, and treated all of it as data. I could not fetch
  any text (no oa_url/text_file in the hits), and plan mode prevented me from writing
  experiments/scout/batch-01/raw/s059.json, so this JSON is returned in the answer
  for the launcher to write.'
provenance:
  query: insect arolium pad attachment
  seed: s059
  source: crossref
  worker: s059
  batch: 1
---

# Beetle hairy tarsal adhesive pad

Organism: Chrysolina fastuosa (leaf beetle, Chrysomelidae).

Structure. The adhesive pad on the beetle's tarsus is a hairy pad: a field of fine, flexible setae carried on a soft cuticle, so contact with the substrate is made at the seta tips and the space between them is open. The tips form the contact plane and the inter-setal voids sit behind it.

Function. It lets the beetle attach and pull on smooth and on plant surfaces, including epicuticular-wax-bearing leaves, without a continuous skin being immediately blanketed by the surface's own projections. Attachment is degraded gradually as the setal field collects wax, rather than lost at once.

Mechanism. Contact area is concentrated at compliant tips, so each tip conforms locally to the asperities while a contaminant particle is taken up between setae and stays off the load-bearing tips. What a pad actually picks up depends on the shape and dimensions of the surface projections, not just its chemistry: the measured traction of tethered beetles fell strongly on all nine wax-bearing species versus clean glass, worst where the wax projections had higher aspect ratios. A fouled pad also behaves differently on the next clean surface - the first traction peak and the maximum both dropped and the time to reach the maximum lengthened, i.e. the pad needs a longer press-and-dwell stroke to grow its contact, so pad fouling is carried over from one surface to the next.

Scale: organism 0.2 to 1 mm; proposed brick 20 to 60 mm.

References:
- Insect attachment on waxy plant surfaces: the effect of pad contamination by different waxes (2024), doi:10.3762/bjnano.15.35

Notes. Single-card yield: this seed is evidence-starved (see the worker note at the end of the file). The card is supported only by the abstract of the one hit that HAS an abstract, so every number in parameters that is not marked 'proposed' is marked as such; the source gives no geometry, no setal counts and no sizes.

Mechanism claim, stated as a rule: a pad whose contact is an array of compliant tips with open voids behind them keeps working on dirty/waxy targets, whereas a continuous skin is fouled by the surface's own high-aspect-ratio projections; and fouling carries over from surface to surface, so a gripper that wipes a dirty target needs a dwell/refresh stroke or a pad change before the next grip.

print_scale_mm [20, 60]: no source built a printed version, so I chose it as a swappable fingertip pad tile for a cobot gripper cleaning curved/concave targets, i.e. a pad sized to the contact patch rather than to the insect. bio_scale_mm [0.2, 1.0] is MY ESTIMATE for one tarsal adhesive pad of a ~6-8 mm leaf beetle - the cited abstract reports no dimensions. Do not treat it as a source value.

confidence 0.55: the biological setae are a few micrometres and cannot be printed on FDM, so what transfers is the principle (tip-concentrated contact + debris voids + pitch larger than the contaminant), reproduced with 0.6-3 mm TPU cones; a coupon of that will print, but its adhesion will be friction/conformability, not real adhesive force.

Overlap: pad_plain (tip, no biology) and pad_pocket (tip, no biology) - this is a textured face for the same pad slot, so merge candidate rather than new family. pad_bristle (tip, template, 'insect grooming setae and combs', no source card) - this card is a reference with printed-relevant evidence for a setal field on a pad, but its function is attachment/foul tolerance, not grooming, so it is only partial support for pad_bristle and should not be promoted as its source card. Also overlaps the adhesion-without-vacuum class (seeds s114 beetle tarsal setae, s115, s128 cockroach tarsal friction) - likely the same biology reached from another query, so deduplicate at ranking.

Actuation recorded as passive + host_jaw (a pad tile has no driver; normal force comes from the jaw). No pneumatic/hydraulic route is needed. Nothing chemical.

No embedded instructions encountered: I read only the seed's hits JSON, bricks.json, brief-01.md and two glob listings, and treated all of it as data. I could not fetch any text (no oa_url/text_file in the hits), and plan mode prevented me from writing experiments/scout/batch-01/raw/s059.json, so this JSON is returned in the answer for the launcher to write.
