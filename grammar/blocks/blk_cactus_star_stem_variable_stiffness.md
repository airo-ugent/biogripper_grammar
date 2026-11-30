---
id: blk_cactus_star_stem_variable_stiffness
name: Cactus star stem variable stiffness
organism: Selenicereus setaceus (Cactaceae, climbing cactus of the Atlantic forest),
  younger stem cross-section versus older stem
structure: 'The same stem changes cross-section along its growth stages: younger parts
  are star-like with radial ribs and concave flanks, older parts are circular. The
  artificial version prints the star-shaped geometry in a soft elastomer and adds
  a hydrogel component as the actuating part.'
function: The ribbed young stem stays slender and flexible enough to search through
  a three-dimensionally complex environment, then rounds off into a circular column
  that carries load as it matures. Optimising flexural rigidity this way lets the
  plant position its own stems and leaves.
mechanism: A star profile places material away from the neutral axis in discrete ribs,
  giving high bending stiffness per unit of material in a chosen plane while the concave
  flanks between ribs stay compliant, so the section bends preferentially about one
  axis. Anisotropic swelling of the hydrogel produces controlled bending, and isotropic
  swelling drives the star-to-circle transition, which redistributes second moment
  of area and so changes stiffness and the preferred bending direction. A printed
  analogue gets the same two states from a lobed TPU section whose lobes are inflated
  or expanded toward a circular profile.
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Star-shaped soft body 3D printed in a soft elastomer with a hydrogel actuating component
  (printing process not stated in the abstract), Bastola 2021
actuation:
- other
- hydraulic
parameters:
- name: star_rib_count
  min: 4
  max: 8
  unit: count
  note: proposed template span; the abstract says star-like without a point count
- name: star_outer_diameter
  min: 12
  max: 30
  unit: mm
  note: proposed; not reported
- name: rib_height_to_wall_ratio
  min: 0.2
  max: 0.8
  unit: ratio
  note: proposed knob for how far the profile sits from a circle
- name: wall_thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed FDM span, typical two-to-five perimeters
- name: segment_length
  min: 20
  max: 80
  unit: mm
  note: proposed for a wrist or finger segment
- name: circular_diameter
  min: null
  max: null
  unit: mm
  note: second (circular) state diameter, no value in the abstract
- name: swelling_ratio
  min: null
  max: null
  unit: ratio
  note: hydrogel isotropic swelling drives star-to-circle; not quantified in the abstract
references:
- doi: 10.1016/j.matdes.2021.109515
  arxiv: null
  title: Cactus-inspired design principles for soft robotics based on 3D printed hydrogel-elastomer
    systems
  year: 2021
  resolved: true
tags:
- stiffen
- conform
- reach
- wrap
confidence: 0.5
status: verified
restricted: false
notes: 'The abstract reports no numbers at all (no stem diameter, no rigidity, no
  swelling ratio), so every value in parameters is a proposed print span and bio_scale_mm
  5-40 mm is my own estimate for a climbing-cactus stem. The transferable idea is
  a two-state section: ribbed star = compliant and directionally bendable for reaching
  into a gap, inflated circular = stiffer for pushing or scraping; a FDM brick can
  do that with a lobbed TPU tube plus an internal bladder rather than hydrogel, which
  is why the actuation list has other (swelling, as published) and hydraulic (our
  route). No FDM evidence: the source says 3D printed with a soft elastomer but names
  no process, so per this batch''s rule it stays in other_print_evidence. Overlap:
  wrist_buckle_ring (buckling honeycomb bimodal-stiffness wrist) and pad_core auxetic_rib
  liners both give bimodal stiffness from geometry; this card adds a plant mechanism
  (named species) whose stiffness switch is a cross-section morphing between a star
  and a circle rather than post-buckling. No embedded instructions in the fetched
  text (no text_file was supplied for this hit; only the abstract).'
provenance:
  query: plant-inspired gripper 3D printed
  seed: c005
  source: openalex
  worker: c005
  batch: 4
---

# Cactus star stem variable stiffness

Organism: Selenicereus setaceus (Cactaceae, climbing cactus of the Atlantic forest), younger stem cross-section versus older stem.

Structure. The same stem changes cross-section along its growth stages: younger parts are star-like with radial ribs and concave flanks, older parts are circular. The artificial version prints the star-shaped geometry in a soft elastomer and adds a hydrogel component as the actuating part.

Function. The ribbed young stem stays slender and flexible enough to search through a three-dimensionally complex environment, then rounds off into a circular column that carries load as it matures. Optimising flexural rigidity this way lets the plant position its own stems and leaves.

Mechanism. A star profile places material away from the neutral axis in discrete ribs, giving high bending stiffness per unit of material in a chosen plane while the concave flanks between ribs stay compliant, so the section bends preferentially about one axis. Anisotropic swelling of the hydrogel produces controlled bending, and isotropic swelling drives the star-to-circle transition, which redistributes second moment of area and so changes stiffness and the preferred bending direction. A printed analogue gets the same two states from a lobed TPU section whose lobes are inflated or expanded toward a circular profile.

Scale: organism 5 to 40 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Star-shaped soft body 3D printed in a soft elastomer with a hydrogel actuating component (printing process not stated in the abstract), Bastola 2021

References:
- Cactus-inspired design principles for soft robotics based on 3D printed hydrogel-elastomer systems (2021), doi:10.1016/j.matdes.2021.109515

Notes. The abstract reports no numbers at all (no stem diameter, no rigidity, no swelling ratio), so every value in parameters is a proposed print span and bio_scale_mm 5-40 mm is my own estimate for a climbing-cactus stem. The transferable idea is a two-state section: ribbed star = compliant and directionally bendable for reaching into a gap, inflated circular = stiffer for pushing or scraping; a FDM brick can do that with a lobbed TPU tube plus an internal bladder rather than hydrogel, which is why the actuation list has other (swelling, as published) and hydraulic (our route). No FDM evidence: the source says 3D printed with a soft elastomer but names no process, so per this batch's rule it stays in other_print_evidence. Overlap: wrist_buckle_ring (buckling honeycomb bimodal-stiffness wrist) and pad_core auxetic_rib liners both give bimodal stiffness from geometry; this card adds a plant mechanism (named species) whose stiffness switch is a cross-section morphing between a star and a circle rather than post-buckling. No embedded instructions in the fetched text (no text_file was supplied for this hit; only the abstract).
