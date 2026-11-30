---
id: blk_slat_count_sets_shear_adhesion
name: Slat count sets shear adhesion
organism: Echeneidae (remoras), number of pectinated lamellae in the adhesive disc;
  measured on passive bioinspired disc models
structure: Remora discs differ between species and between evolutionary intermediates
  in how many transverse lamellae cross them, each lamella a separate slat carrying
  its own spinule row and closing its own chamber.
function: More slats means more resistance to being slid along the host. That axis
  tracks the phylogenetic trend in extant remoras and correlates with host skin roughness,
  host diversity and swimming regime.
mechanism: 'In a purely passive model disc with no actuator at all, increasing lamellar
  number increased shear adhesive performance, and the model autonomously reached
  the adhesive forces measured on live remoras. The greatest pull-off came on surface
  roughness of the order of shark skin and exceeded live-remora values on that skin
  by almost 60 per cent. For a template this is the cheapest possible knob: hold the
  pad footprint fixed and add slats, with no extra parts, no control and no energy.'
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Passive bioinspired remora disc models built at several lamellar numbers and tested
  in shear and pull-off (fabrication process and materials not stated in the abstract),
  Gamel, Garner & Flammang 2019
actuation:
- passive
- host_jaw
parameters:
- name: slat_count
  min: 5.0
  max: 14.0
  unit: count
  note: the tested knob; the source reports the trend, not the counts, so the span
    is my proposal for one fixed footprint
- name: slat_pitch_mm
  min: 4.0
  max: 10.0
  unit: mm
  note: proposed; count times pitch fills the pad length
- name: pad_footprint_length_mm
  min: 30.0
  max: 80.0
  unit: mm
  note: proposed fingertip pad, matching the existing lamella-slat card
- name: slat_standoff_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed step height that sets the engaged edge
- name: trailing_edge_angle_deg
  min: 30.0
  max: 80.0
  unit: deg
  note: proposed; carried over from blk_remora_disc_lamella_slats so the two templates
    stay compatible
- name: target_roughness_mm
  min: 0.2
  max: 1.5
  unit: mm
  note: source says 'roughness on the order of shark skin' without a number; range
    is my proposal for the peak where the model beat live fish
references:
- doi: 10.1088/1748-3190/ab3895
  arxiv: null
  title: Bioinspired remora adhesive disc offers insight into evolution
  year: 2019
  resolved: true
- doi: 10.1093/iob/obz007
  arxiv: null
  title: Comparative Functional and Phylogenomic Analyses of Host Association in the
    Remoras (Echeneidae), a Family of Hitchhiking Fishes
  year: 2019
  resolved: true
tags:
- adhere
- conform
- lock
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'Merge candidate, not a new brick: this restates the geometry of blk_remora_disc_lamella_slats
  but adds the quantitative design rule that brick does not have (shear rises with
  lamellar number; a passive model beat live remoras by about 60 per cent on shark-skin
  roughness), which is exactly the kind of monotonic knob one build123d template should
  span. Kenaley 2019 (abstract only) supplies the comparative side - disc morphospace
  is best explained by host skin surface roughness plus host phylogenetic distance
  and maximum host Reynolds number - which argues for making slat pitch a roughness-matched
  choice per task rather than a fixed value. No FDM evidence: the model discs'' fabrication
  route is not stated in the abstract, so it goes in other_print_evidence and does
  not count for class (b). bio_scale_mm 30-120 mm is a general-morphology estimate
  for the disc of a large remora, not a source measurement (this seed''s only hard
  sizes are head width 21-30 mm derived from the vein ratio in Flammang & Kenaley
  2017 and fish 24-37 cm total length).'
provenance:
  query: remora adhesive disc spinules friction
  seed: g020
  source: openalex
  worker: g020
  batch: 3
---

# Slat count sets shear adhesion

Organism: Echeneidae (remoras), number of pectinated lamellae in the adhesive disc; measured on passive bioinspired disc models.

Structure. Remora discs differ between species and between evolutionary intermediates in how many transverse lamellae cross them, each lamella a separate slat carrying its own spinule row and closing its own chamber.

Function. More slats means more resistance to being slid along the host. That axis tracks the phylogenetic trend in extant remoras and correlates with host skin roughness, host diversity and swimming regime.

Mechanism. In a purely passive model disc with no actuator at all, increasing lamellar number increased shear adhesive performance, and the model autonomously reached the adhesive forces measured on live remoras. The greatest pull-off came on surface roughness of the order of shark skin and exceeded live-remora values on that skin by almost 60 per cent. For a template this is the cheapest possible knob: hold the pad footprint fixed and add slats, with no extra parts, no control and no energy.

Scale: organism 30 to 120 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Passive bioinspired remora disc models built at several lamellar numbers and tested in shear and pull-off (fabrication process and materials not stated in the abstract), Gamel, Garner & Flammang 2019

References:
- Bioinspired remora adhesive disc offers insight into evolution (2019), doi:10.1088/1748-3190/ab3895
- Comparative Functional and Phylogenomic Analyses of Host Association in the Remoras (Echeneidae), a Family of Hitchhiking Fishes (2019), doi:10.1093/iob/obz007

Notes. Merge candidate, not a new brick: this restates the geometry of blk_remora_disc_lamella_slats but adds the quantitative design rule that brick does not have (shear rises with lamellar number; a passive model beat live remoras by about 60 per cent on shark-skin roughness), which is exactly the kind of monotonic knob one build123d template should span. Kenaley 2019 (abstract only) supplies the comparative side - disc morphospace is best explained by host skin surface roughness plus host phylogenetic distance and maximum host Reynolds number - which argues for making slat pitch a roughness-matched choice per task rather than a fixed value. No FDM evidence: the model discs' fabrication route is not stated in the abstract, so it goes in other_print_evidence and does not count for class (b). bio_scale_mm 30-120 mm is a general-morphology estimate for the disc of a large remora, not a source measurement (this seed's only hard sizes are head width 21-30 mm derived from the vein ratio in Flammang & Kenaley 2017 and fish 24-37 cm total length).
