---
id: blk_print_inserted_spine_carrier_in_soft_pad
name: Print-inserted spine carrier in soft pad
organism: 'Insecta: spines set in the soft cuticle of a climbing leg (caterpillar
  and cockroach named by the source)'
structure: A printed TPU carrier whose rear half is perforated and whose front half
  is a hinge holding a bare spine in a centre channel. The rear half is buried in
  the cast elastomer tip of the limb, so the rubber keys through the holes.
function: Holds a hard, point-loaded hook in a soft pad with no adhesive, so the pad
  can conform while the hook does not bend, and lets the hook angle be reset or the
  hook swapped after wear.
mechanism: The print is paused, the spine is dropped into a channel sized to its cross-section,
  and the print resumes, so the spine is captured but still re-bendable. Half the
  carrier is exposed as hinge plus hook and half is perforated and buried; the casting
  flows through the holes and the resulting mechanical keys carry the pull-out shear.
  The stiffness mismatch is absorbed at the printed hinge rather than at a bond line,
  which is why no glue is needed.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence:
- Perforated half-carrier with hinge and mid-print-inserted spine channel, TPU Shore
  95A, Ervin 2025
other_print_evidence:
- Modified limb mould with a microspine-compatible tip insert used to cast the DragonSkin
  silicone limb, mould process unstated, Ervin 2025
actuation:
- passive
- host_jaw
parameters:
- name: embedded fraction of carrier
  min: 50
  max: 50
  unit: '%'
  note: half buried in the soft limb, half exposed as hinge plus spine
- name: anchor hole count
  min: null
  max: null
  unit: count
  note: source says only 'holes embedded on the righthand side'
- name: anchor hole diameter
  min: null
  max: null
  unit: mm
  note: not dimensioned
- name: spine channel cross-section
  min: null
  max: null
  unit: mm
  note: matched to the spine topology so the bare spine is held yet re-bendable
- name: carrier hardness
  min: 95
  max: 95
  unit: Shore A
  note: TPU 95A
- name: spine angle adjustment range
  min: 0
  max: 90
  unit: deg
  note: range is my reading of 'the angle of the bare microspine can be modified';
    no numbers given
references:
- doi: null
  arxiv: '2502.12347'
  title: Improving Grip Stability Using Passive Compliant Microspine Arrays for Soft
    Robots in Unstructured Terrain
  year: 2025
  resolved: true
tags:
- adhere
- lock
- conform
- clean
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: the integration technique behind blk_hinged_microspine_carrier_array
  and the pad_microspine family, and the same hard-in-soft idea as blk_soft_tpu_fingertip_with_embedded_nail
  (verified). Difference that matters for this class: the anchor is a perforated half
  buried in a cast elastomer, not adhesive or a press fit, which is what a hook loaded
  repeatedly in shear needs. Also relevant to the cloth-and-sponge-holding class -
  the same keys hold a hook post in a soft face. No spine dimensions appear anywhere
  in the paper (only counts, 10 per array), so every hole/channel parameter is null;
  10-30 mm is my proposal for a printed carrier holding a 5-15 mm hook. Source gives
  no biological measurement for the unit. No embedded instructions; only arXiv/ar5iv
  boilerplate.'
provenance:
  query: microspine gripper
  seed: p003
  source: arxiv
  worker: p003
  batch: 3
---

# Print-inserted spine carrier in soft pad

Organism: Insecta: spines set in the soft cuticle of a climbing leg (caterpillar and cockroach named by the source).

Structure. A printed TPU carrier whose rear half is perforated and whose front half is a hinge holding a bare spine in a centre channel. The rear half is buried in the cast elastomer tip of the limb, so the rubber keys through the holes.

Function. Holds a hard, point-loaded hook in a soft pad with no adhesive, so the pad can conform while the hook does not bend, and lets the hook angle be reset or the hook swapped after wear.

Mechanism. The print is paused, the spine is dropped into a channel sized to its cross-section, and the print resumes, so the spine is captured but still re-bendable. Half the carrier is exposed as hinge plus hook and half is perforated and buried; the casting flows through the holes and the resulting mechanical keys carry the pull-out shear. The stiffness mismatch is absorbed at the printed hinge rather than at a bond line, which is why no glue is needed.

Scale: organism 1 to 10 mm; proposed brick 10 to 30 mm.

FDM evidence:
- Perforated half-carrier with hinge and mid-print-inserted spine channel, TPU Shore 95A, Ervin 2025

Other print evidence (not FDM):
- Modified limb mould with a microspine-compatible tip insert used to cast the DragonSkin silicone limb, mould process unstated, Ervin 2025

References:
- Improving Grip Stability Using Passive Compliant Microspine Arrays for Soft Robots in Unstructured Terrain (2025), arXiv:2502.12347

Notes. Overlap: the integration technique behind blk_hinged_microspine_carrier_array and the pad_microspine family, and the same hard-in-soft idea as blk_soft_tpu_fingertip_with_embedded_nail (verified). Difference that matters for this class: the anchor is a perforated half buried in a cast elastomer, not adhesive or a press fit, which is what a hook loaded repeatedly in shear needs. Also relevant to the cloth-and-sponge-holding class - the same keys hold a hook post in a soft face. No spine dimensions appear anywhere in the paper (only counts, 10 per array), so every hole/channel parameter is null; 10-30 mm is my proposal for a printed carrier holding a 5-15 mm hook. Source gives no biological measurement for the unit. No embedded instructions; only arXiv/ar5iv boilerplate.
