---
id: blk_high_adhesion_low_friction_mushroom
name: High-adhesion low-friction mushroom shear pad
organism: Chrysomelidae (leaf beetles), tarsal mushroom-shaped fibrillar setae; measured
  on the artificial replica
structure: A soft elastomer surface carrying a dense field of short pillars with flared
  plate tips, used in flat-on-flat contact, with a smooth control patch made of exactly
  the same polymer on the back of the same tape.
function: Holds the surface with roughly twice the attachment of the smooth control
  while sliding over it smoothly, with a friction coefficient about four times lower
  than the control, which shows pronounced stick-slip. The authors pitch it for any
  job needing the full attachment force in a binary on/off state.
mechanism: 'The compliant pillars divide the contact into many small independently
  peeling elements, so tangential motion shears pillars instead of tearing one continuous
  contact: elastic friction is stabilised and the stick-slip amplitude collapses.
  Because the tips are mushroom-shaped, the detachment crack is trapped at the rim,
  so attachment is preserved while shear is reduced. For a wiping brick this decouples
  the two things a pad usually trades off - normal pull-off (which sets how hard it
  presses and cleans) and sliding drag (which causes chatter and skipping strokes).'
bio_scale_mm:
- 0.05
- 2.0
print_scale_mm:
- 25.0
- 50.0
fdm_evidence: []
other_print_evidence:
- 'unstated process: ''novel biomimetic mushroom-shaped fibrillar microstructure''
  of a soft synthetic polymer, compared against a flat control of the same polymer
  (Varenberg & Gorb 2007); the abstract names no fabrication route'
- 'not a print: the same geometry is replica-cast in PVS/polyurethane in the sibling
  papers (Heepe et al. 2010; Kasem & Varenberg 2013)'
actuation:
- passive
- host_jaw
parameters:
- name: adhesion_vs_smooth_ratio
  min: 2
  max: 2
  unit: ratio
  note: structured surface vs flat control of the same polymer
- name: friction_reduction_factor
  min: 4
  max: 4
  unit: ratio
  note: friction coefficient about four times lower than the smooth control, which
    stick-slips
- name: contact_element_height_um
  min: 100
  max: 100
  unit: um
  note: geometry of the same Kiel microstructure reported in the sibling papers
- name: contact_plate_diameter_um
  min: 50
  max: 50
  unit: um
  note: as above
- name: contact_pressure_kPa
  min: 0
  max: 29
  unit: kPa
  note: pull-off in flat-on-flat contact is reported as preload-independent (Kasem
    2013), so the pad works at low clamp force
- name: printed_element_pitch_mm
  min: 1.5
  max: 4
  unit: mm
  note: my proposal for a TPU element field
- name: printed_cap_diameter_mm
  min: 1
  max: 3
  unit: mm
  note: my proposal; overhanging cap printable as a bridge in TPU without supports
- name: pad_shore_band
  min: null
  max: null
  unit: null
  note: sources give about 3 MPa for cast PVS, no shore scale; TPU 85A-95A is the
    nearest printable match and stiffer in practice
references:
- doi: 10.1115/ijtc2007-44193
  arxiv: null
  title: Adhesion and Friction of a Biomimetic Mushroom-Shaped Fibrillar Microstructure
  year: 2007
  resolved: true
- doi: 10.1098/rsif.2010.0420
  arxiv: null
  title: Suction component in adhesion of mushroom-shaped microstructure
  year: 2010
  resolved: true
- doi: 10.1098/rsif.2013.0620
  arxiv: null
  title: Effect of counterface roughness on adhesion of mushroom-shaped microstructure
  year: 2013
  resolved: true
tags:
- wipe
- adhere
- clean
- conform
confidence: 0.3
status: verified
restricted: false
notes: 'Overlap: nearest existing brick is blk_low_friction_shearing_mushroom_array
  (same laboratory, shear of the same geometry); this card is separated because the
  claim here is about FRICTION during a sliding stroke, not shear-enhanced pull-off,
  which is what a wiping task needs. Adds the ~4x friction reduction and the stick-slip
  suppression, which the low-friction card''s name does not carry. The IJTC hit is
  a conference paper (cited_by 1) and I only saw its abstract, so the numbers are
  quoted from the abstract and the fabrication route is genuinely unstated - hence
  the entry under other_print_evidence rather than fdm_evidence. No FDM print anywhere
  in this seed, so this brick''s honest status is ''geometry and friction rule transfer,
  van der Waals adhesion does not'': at mm scale in TPU the expected payoff is low
  drag with conformal pressing, and the loss is most of the attachment. Also note
  the tilt-tolerance paper in the same hits (10.1063/1.4860991, abstract only) belongs
  to blk_necked_mushroom_contact_tilt_tolerance and is not re-carded. print_scale_mm
  [25,50] chosen as a full fingertip wiping face.'
provenance:
  query: mushroom-shaped microstructure adhesion
  seed: g024
  source: openalex
  worker: g024
  batch: 3
---

# High-adhesion low-friction mushroom shear pad

Organism: Chrysomelidae (leaf beetles), tarsal mushroom-shaped fibrillar setae; measured on the artificial replica.

Structure. A soft elastomer surface carrying a dense field of short pillars with flared plate tips, used in flat-on-flat contact, with a smooth control patch made of exactly the same polymer on the back of the same tape.

Function. Holds the surface with roughly twice the attachment of the smooth control while sliding over it smoothly, with a friction coefficient about four times lower than the control, which shows pronounced stick-slip. The authors pitch it for any job needing the full attachment force in a binary on/off state.

Mechanism. The compliant pillars divide the contact into many small independently peeling elements, so tangential motion shears pillars instead of tearing one continuous contact: elastic friction is stabilised and the stick-slip amplitude collapses. Because the tips are mushroom-shaped, the detachment crack is trapped at the rim, so attachment is preserved while shear is reduced. For a wiping brick this decouples the two things a pad usually trades off - normal pull-off (which sets how hard it presses and cleans) and sliding drag (which causes chatter and skipping strokes).

Scale: organism 0.05 to 2 mm; proposed brick 25 to 50 mm.

Other print evidence (not FDM):
- unstated process: 'novel biomimetic mushroom-shaped fibrillar microstructure' of a soft synthetic polymer, compared against a flat control of the same polymer (Varenberg & Gorb 2007); the abstract names no fabrication route
- not a print: the same geometry is replica-cast in PVS/polyurethane in the sibling papers (Heepe et al. 2010; Kasem & Varenberg 2013)

References:
- Adhesion and Friction of a Biomimetic Mushroom-Shaped Fibrillar Microstructure (2007), doi:10.1115/ijtc2007-44193
- Suction component in adhesion of mushroom-shaped microstructure (2010), doi:10.1098/rsif.2010.0420
- Effect of counterface roughness on adhesion of mushroom-shaped microstructure (2013), doi:10.1098/rsif.2013.0620

Notes. Overlap: nearest existing brick is blk_low_friction_shearing_mushroom_array (same laboratory, shear of the same geometry); this card is separated because the claim here is about FRICTION during a sliding stroke, not shear-enhanced pull-off, which is what a wiping task needs. Adds the ~4x friction reduction and the stick-slip suppression, which the low-friction card's name does not carry. The IJTC hit is a conference paper (cited_by 1) and I only saw its abstract, so the numbers are quoted from the abstract and the fabrication route is genuinely unstated - hence the entry under other_print_evidence rather than fdm_evidence. No FDM print anywhere in this seed, so this brick's honest status is 'geometry and friction rule transfer, van der Waals adhesion does not': at mm scale in TPU the expected payoff is low drag with conformal pressing, and the loss is most of the attachment. Also note the tilt-tolerance paper in the same hits (10.1063/1.4860991, abstract only) belongs to blk_necked_mushroom_contact_tilt_tolerance and is not re-carded. print_scale_mm [25,50] chosen as a full fingertip wiping face.
