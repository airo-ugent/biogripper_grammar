---
id: blk_anisotropic_fingertip_shear_strain_field
name: Anisotropic fingertip shear strain field
organism: Homo sapiens (human fingertip pad and its cutaneous afferents)
structure: The pad is a composite shell - ridged skin, septated pulp with collagen
  bundles anchored to the bone, the distal phalanx and a stiff nail plate behind it
  - so its stiffness is not the same in every direction across the terminal phalanx.
  Its receptors are spread over the whole pad rather than concentrated under the contact
  point.
function: It reports which way the finger is being pushed while it presses, using
  nothing but a passive pad and receptors scattered through it. That direction sense
  is what lets a fingertip hold the force angle constant during manipulation, and
  it is what would tell a gripper whether it is dragging a cloth or shoving debris
  ahead of it.
mechanism: 'With the normal force pinned at 4 N and a 1.4 N tangential component 20
  degrees off the normal, most slowly adapting and fast adapting afferents were broadly
  tuned to a preferred direction, and the populations split up: some biased distally,
  some proximally, some proximally and radially, which the authors attribute to the
  pad''s anisotropic mechanics plus each receptor''s position relative to the stimulus
  site. Under the same combined loading the surface strain is far from uniform and
  travels as waves inward from the rim of the contact, so different regions of one
  patch are compressed, stretched and sheared at different moments, with peak strains
  reaching 50% at only 5 N. Where an ending sits also decides what it reports: nearby
  endings carry surface curvature and distant ones carry force direction, and spike
  timing carries several times more of both than firing rate.'
bio_scale_mm:
- 15.0
- 28.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad_length_mm
  min: 20.0
  max: 40.0
  unit: mm
  note: proposed; the human receptor field spans the whole terminal phalanx
- name: pad_width_mm
  min: 15.0
  max: 25.0
  unit: mm
  note: human fingertip width 18 mm
- name: sensor_offset_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: offset of a taxel pocket from the contact centre; derived from pad width because
    the sources give no distances
- name: rim_relief_slot_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: proposal; strain waves start at the rim of the contact, so the rim is where
    relief belongs
- name: internal_rib_pitch_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: proposal; no source reports the geometry behind the bias
- name: force_angle_deg
  min: 20.0
  max: 20.0
  unit: deg
  note: held constant while normal and tangential force ramp together, because friction
    limits demand a constant angle
- name: normal_force_n
  min: 4.0
  max: 5.0
  unit: N
  note: 4 N plateau with 1.4 N tangential in the afferent tests, 5 N in the strain
    study
- name: peak_surface_strain
  min: 0.2
  max: 0.5
  unit: fraction
  note: 50% peak surface strain at 5 N normal force
references:
- doi: 10.1523/jneurosci.21-20-08222.2001
  arxiv: null
  title: Encoding of Direction of Fingertip Forces by Human Tactile Afferents
  year: 2001
  resolved: true
- doi: 10.1098/rsif.2015.0874
  arxiv: null
  title: Surface strain measurements of fingertip skin under shearing
  year: 2016
  resolved: true
- doi: 10.1523/jneurosci.0665-09.2009
  arxiv: null
  title: Information about Complex Fingertip Parameters in Individual Human Tactile
    Afferent Neurons
  year: 2009
  resolved: true
tags:
- conform
- wipe
- brush
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Honest limitation: the evidence is neurophysiological and optical, not structural
  - none of these papers states which anatomical feature makes the strain field direction-biased
  - so the printed asymmetry (ribs, a rim slot, taxel pockets at fixed offsets) is
  my proposal and this card is a hypothesis for a coupon test, not a mechanism with
  a dimension table. It supplies the mechanism argument behind `pad_pocket`, which
  is currently a sensor housing with no biological source, and it overlaps `pad_scales`
  and seed s064 (printed soft skin with anisotropic friction) in intent. The measurable
  target is cheap: a pad that gives different taxel readings for a distal versus proximal
  drag at the same 4 N normal force. Delhaye et al. attribute part of the deviation
  from smooth contact theory to local ridge patterns, which ties this card to the
  ridge card.'
provenance:
  query: human fingertip pulp mechanics contact
  seed: s049
  source: openalex
  worker: s049
  batch: 1
---

# Anisotropic fingertip shear strain field

Organism: Homo sapiens (human fingertip pad and its cutaneous afferents).

Structure. The pad is a composite shell - ridged skin, septated pulp with collagen bundles anchored to the bone, the distal phalanx and a stiff nail plate behind it - so its stiffness is not the same in every direction across the terminal phalanx. Its receptors are spread over the whole pad rather than concentrated under the contact point.

Function. It reports which way the finger is being pushed while it presses, using nothing but a passive pad and receptors scattered through it. That direction sense is what lets a fingertip hold the force angle constant during manipulation, and it is what would tell a gripper whether it is dragging a cloth or shoving debris ahead of it.

Mechanism. With the normal force pinned at 4 N and a 1.4 N tangential component 20 degrees off the normal, most slowly adapting and fast adapting afferents were broadly tuned to a preferred direction, and the populations split up: some biased distally, some proximally, some proximally and radially, which the authors attribute to the pad's anisotropic mechanics plus each receptor's position relative to the stimulus site. Under the same combined loading the surface strain is far from uniform and travels as waves inward from the rim of the contact, so different regions of one patch are compressed, stretched and sheared at different moments, with peak strains reaching 50% at only 5 N. Where an ending sits also decides what it reports: nearby endings carry surface curvature and distant ones carry force direction, and spike timing carries several times more of both than firing rate.

Scale: organism 15 to 28 mm; proposed brick 20 to 40 mm.

References:
- Encoding of Direction of Fingertip Forces by Human Tactile Afferents (2001), doi:10.1523/jneurosci.21-20-08222.2001
- Surface strain measurements of fingertip skin under shearing (2016), doi:10.1098/rsif.2015.0874
- Information about Complex Fingertip Parameters in Individual Human Tactile Afferent Neurons (2009), doi:10.1523/jneurosci.0665-09.2009

Notes. Honest limitation: the evidence is neurophysiological and optical, not structural - none of these papers states which anatomical feature makes the strain field direction-biased - so the printed asymmetry (ribs, a rim slot, taxel pockets at fixed offsets) is my proposal and this card is a hypothesis for a coupon test, not a mechanism with a dimension table. It supplies the mechanism argument behind `pad_pocket`, which is currently a sensor housing with no biological source, and it overlaps `pad_scales` and seed s064 (printed soft skin with anisotropic friction) in intent. The measurable target is cheap: a pad that gives different taxel readings for a distal versus proximal drag at the same 4 N normal force. Delhaye et al. attribute part of the deviation from smooth contact theory to local ridge patterns, which ties this card to the ridge card.
