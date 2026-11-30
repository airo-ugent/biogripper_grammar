---
id: blk_cilia_tuft_active_entanglement
name: Cilia tuft active entanglement
organism: Cilia-covered epithelia (metazoan ciliary tufts)
structure: A tuft of many slender flexible filaments of similar length, each rooted
  separately and free at its tip, clustered over the working surface. In the robotic
  version each filament is a 2 mm rubber hose with a thin string running inside it
  and anchored at the tip.
function: In the animal these filaments beat together, moving fluid and trapping particles
  along a surface. As a gripper surface the array bends into a closed basket and tangles
  around soft, thin or open-frame objects that a flat pad cannot pinch, with no prior
  sensing.
mechanism: 'Each filament is far too soft to push on the object, so the load path
  is the pull applied at its root: tensioning the shared root line bends the whole
  array inward until the free tips converge and hook around the object. Once looped,
  friction between neighbouring filaments and the object carries the load, so grip
  grows with how far the array is drawn together. Nothing needs to be flat, rigid
  or sized in advance, which is why one array handles very different geometries.'
bio_scale_mm:
- 2.0
- 24.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: filament_tube_diameter
  min: 1.5
  max: 4.0
  unit: mm
  note: 'source: rubber hose diameter of 2 mm'
- name: filaments_per_cluster
  min: 8
  max: 12
  unit: count
  note: 'source: 8 to 12 hoses wound together'
- name: filament_free_length
  min: 15
  max: 60
  unit: mm
  note: proposed; longer filaments loop larger objects but need more pull travel
- name: root_line_pull_travel
  min: 5
  max: 40
  unit: mm
  note: proposed; sets how tightly the tuft closes
- name: tube_wall_thickness
  min: null
  max: null
  unit: mm
  note: not reported; the printable proxy is a thin FDM lattice sleeve around a pulled
    filament, which changes the bend stiffness that does the work
- name: elastomer_hardness
  min: null
  max: null
  unit: Shore A
  note: not reported in the abstract
- name: object_mass_handled
  min: null
  max: null
  unit: g
  note: source reports near-100 percent grasp success over objects of different sizes,
    structures and masses, without numbers
references:
- doi: 10.1109/case59546.2024.10711359
  arxiv: null
  title: Design of a Multiple Cilia Inspired Active Entanglement Soft Gripper for
    Adaptable and Stable Grasping
  year: 2024
  resolved: true
- doi: 10.48550/arxiv.2401.08647
  arxiv: '2401.08647'
  title: 'The "Pac-Man" Gripper: Tactile Sensing and Grasping through Thin-Shell Buckling'
  year: 2023
  resolved: true
tags:
- capture
- grasp
- brush
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'Strays from this seed''s class (media handling); it fits bristle and comb
  arrays. Overlaps pad_bristle (insect grooming setae, still source-less) and gives
  that tip family a concrete array count and a tendon that actually closes it, plus
  it overlaps jamming_string in the string-inside-tube layout - there the string jams
  the chain, here it bends the tubes, so the two are complementary rather than duplicate.
  The Pac-Man buckling-shell abstract is listed as an alternative encapsulation route
  for the same job and overlaps the existing tip_bistable brick; I did not make it
  a card because its source reports no organism. Biomimetic caution: bio_scale_mm
  sizes the source''s own 2 mm analog and its cluster, because true cilia are a few
  thousandths of a millimetre and are not the unit that would print - the entangling
  behaviour is closer to matting hair or setae than to motile cilia, which is why
  confidence is middling. FDM proxy is a printed tuft of thin-walled tubes with a
  PE filament threaded through; nothing in this source was printed, so both evidence
  lists are empty.'
provenance:
  query: fingernail inspired gripper thin object
  seed: s187
  source: s2
  worker: s187
  batch: 1
---

# Cilia tuft active entanglement

Organism: Cilia-covered epithelia (metazoan ciliary tufts).

Structure. A tuft of many slender flexible filaments of similar length, each rooted separately and free at its tip, clustered over the working surface. In the robotic version each filament is a 2 mm rubber hose with a thin string running inside it and anchored at the tip.

Function. In the animal these filaments beat together, moving fluid and trapping particles along a surface. As a gripper surface the array bends into a closed basket and tangles around soft, thin or open-frame objects that a flat pad cannot pinch, with no prior sensing.

Mechanism. Each filament is far too soft to push on the object, so the load path is the pull applied at its root: tensioning the shared root line bends the whole array inward until the free tips converge and hook around the object. Once looped, friction between neighbouring filaments and the object carries the load, so grip grows with how far the array is drawn together. Nothing needs to be flat, rigid or sized in advance, which is why one array handles very different geometries.

Scale: organism 2 to 24 mm; proposed brick 15 to 45 mm.

References:
- Design of a Multiple Cilia Inspired Active Entanglement Soft Gripper for Adaptable and Stable Grasping (2024), doi:10.1109/case59546.2024.10711359
- The "Pac-Man" Gripper: Tactile Sensing and Grasping through Thin-Shell Buckling (2023), doi:10.48550/arxiv.2401.08647

Notes. Strays from this seed's class (media handling); it fits bristle and comb arrays. Overlaps pad_bristle (insect grooming setae, still source-less) and gives that tip family a concrete array count and a tendon that actually closes it, plus it overlaps jamming_string in the string-inside-tube layout - there the string jams the chain, here it bends the tubes, so the two are complementary rather than duplicate. The Pac-Man buckling-shell abstract is listed as an alternative encapsulation route for the same job and overlaps the existing tip_bistable brick; I did not make it a card because its source reports no organism. Biomimetic caution: bio_scale_mm sizes the source's own 2 mm analog and its cluster, because true cilia are a few thousandths of a millimetre and are not the unit that would print - the entangling behaviour is closer to matting hair or setae than to motile cilia, which is why confidence is middling. FDM proxy is a printed tuft of thin-walled tubes with a PE filament threaded through; nothing in this source was printed, so both evidence lists are empty.
