---
id: blk_claw_seta_hybrid_tarsal_tip
name: Claw-seta hybrid tarsal tip
organism: Coleoptera (longhorn beetle Monochamus alternatus; ladybird Hippodamia convergens)
structure: The fifth tarsomere ends in a pair of curved claws 604 um long whose tips
  are only 8 um wide and which carry sharp edges on both ventral and dorsal faces;
  immediately behind them sit the seta-covered adhesive pads, and the natural counter-surfaces
  (bark, plant cuticle, beetle elytra) bear microtrichia and coarse asperities with
  hair-free patches between them.
function: Claws interlock with large surface roughness and hook into another insect's
  microtrichia during mate grasping, where adhesive setae are only effective on smoother
  surfaces; together the two systems let beetles land and stop on surfaces of very
  different roughness and inclination.
mechanism: Under shear the hook tip sinks into asperities larger than its own tip
  radius and the sharp edges resist pull-out, so interlock force depends on texture
  geometry, not on surface energy, humidity or secretion. When asperities are too
  fine or too far apart to catch, the compliant terminals take over by conformal contact.
  Removing claws cut landing success on every surface and incline tested, more than
  removing setae, so the claws carry the safety margin in a dynamic event while the
  setae handle the smooth majority of the surface.
bio_scale_mm:
- 0.6
- 4.04
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: claw_length_um
  min: 604
  max: 604
  unit: um
  note: paired curved tarsal claws, both sexes
- name: claw_tip_width_um
  min: 8
  max: 8
  unit: um
  note: sets the engageable asperity floor in the animal
- name: claws_per_tarsus
  min: 2
  max: 2
  unit: count
  note: paired, with sharp ventral and dorsal edges
- name: printed_hook_height_mm
  min: 2
  max: 8
  unit: mm
  note: my scaling of the 604 um claw for grout lines, brush piles and textured plastic
- name: printed_hook_tip_width_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: narrowest printable hook tip; blunt enough to survive repeated engagement
- name: printed_hook_root_radius_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: 'my choice: fillet that stops PETG or TPU hooks snapping at the root'
- name: engageable_asperity_size_mm
  min: 0.5
  max: 5.0
  unit: mm
  note: texture the hook can sink into must exceed hook tip width
- name: pad_bristle_height_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: compliant setal pad set back from the hooks so hooks carry first
references:
- doi: 10.1242/jeb.249823
  arxiv: null
  title: 'Get a grip: evaluating the importance of different beetle tarsal structures
    in landing attachment'
  year: 2025
  resolved: true
- doi: 10.1186/s40851-017-0076-5
  arxiv: null
  title: 'Strongest grip on the rod: tarsal morphology and attachment of Japanese
    pine sawyer beetles'
  year: 2017
  resolved: true
tags:
- grasp
- lock
- capture
- adhere
confidence: 0.7
status: verified
restricted: false
notes: 'The most printable brick in this seed: rigid hooks at 2-8 mm in PETG (or stiff
  infill under a TPU skin) behind a compliant pad reproduce the mechanism at modest
  scale-up, unlike the micron-scale setae. It is a hybrid tip rather than a pure adhesion
  organ, which is why it also carries grasp, lock and capture tags; it complements
  pad_scales and pad_bristle instead of duplicating them. bio_scale_mm spans the 604
  um claw to the 4.04 mm full tarsus (sum of reported tarsomere lengths 1230+765+783+1264
  um, Voigt 2017). Doubt: Hernandez and Farrell 2025 tested landing impact, not steady
  traction, and surface type had little effect, so the claw-over-seta ranking applies
  to dynamic capture events; their finding that claws mattered even on smooth surfaces
  is not fully explained by interlock alone and may involve edge engagement with fine
  texture.'
provenance:
  query: beetle tarsal setae attachment
  seed: s115
  source: openalex
  worker: s115
  batch: 1
---

# Claw-seta hybrid tarsal tip

Organism: Coleoptera (longhorn beetle Monochamus alternatus; ladybird Hippodamia convergens).

Structure. The fifth tarsomere ends in a pair of curved claws 604 um long whose tips are only 8 um wide and which carry sharp edges on both ventral and dorsal faces; immediately behind them sit the seta-covered adhesive pads, and the natural counter-surfaces (bark, plant cuticle, beetle elytra) bear microtrichia and coarse asperities with hair-free patches between them.

Function. Claws interlock with large surface roughness and hook into another insect's microtrichia during mate grasping, where adhesive setae are only effective on smoother surfaces; together the two systems let beetles land and stop on surfaces of very different roughness and inclination.

Mechanism. Under shear the hook tip sinks into asperities larger than its own tip radius and the sharp edges resist pull-out, so interlock force depends on texture geometry, not on surface energy, humidity or secretion. When asperities are too fine or too far apart to catch, the compliant terminals take over by conformal contact. Removing claws cut landing success on every surface and incline tested, more than removing setae, so the claws carry the safety margin in a dynamic event while the setae handle the smooth majority of the surface.

Scale: organism 0.6 to 4.04 mm; proposed brick 10 to 30 mm.

References:
- Get a grip: evaluating the importance of different beetle tarsal structures in landing attachment (2025), doi:10.1242/jeb.249823
- Strongest grip on the rod: tarsal morphology and attachment of Japanese pine sawyer beetles (2017), doi:10.1186/s40851-017-0076-5

Notes. The most printable brick in this seed: rigid hooks at 2-8 mm in PETG (or stiff infill under a TPU skin) behind a compliant pad reproduce the mechanism at modest scale-up, unlike the micron-scale setae. It is a hybrid tip rather than a pure adhesion organ, which is why it also carries grasp, lock and capture tags; it complements pad_scales and pad_bristle instead of duplicating them. bio_scale_mm spans the 604 um claw to the 4.04 mm full tarsus (sum of reported tarsomere lengths 1230+765+783+1264 um, Voigt 2017). Doubt: Hernandez and Farrell 2025 tested landing impact, not steady traction, and surface type had little effect, so the claw-over-seta ranking applies to dynamic capture events; their finding that claws mattered even on smooth surfaces is not fully explained by interlock alone and may involve edge engagement with fine texture.
