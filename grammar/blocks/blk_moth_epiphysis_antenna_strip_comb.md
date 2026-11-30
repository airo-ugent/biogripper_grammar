---
id: blk_moth_epiphysis_antenna_strip_comb
name: Moth epiphysis antenna-strip comb
organism: 'Manduca sexta (tobacco hawkmoth, Lepidoptera: Sphingidae), epiphysis on
  the inner surface of the foreleg tibia'
structure: A short shoe-like process, proximal end fused to the inner tibial surface,
  2.9 +/- 0.3 mm long and 0.8 +/- 0.1 mm wide in females and 3.4 +/- 0.3 mm long and
  1.1 +/- 0.2 mm wide in males (both p < 0.001). Its face, the side turned toward
  the tibia, is concave and covered with rows of comb-like cuticular teeth (acanthae),
  with roughly 150 pore-bearing sensilla among them (156 +/- 20 females, 150 +/- 21
  males).
function: Lepidopteran insects pull the antenna through the slot formed between the
  epiphysis and the tibia to clean the flagellum; powder or pollen placed on the antenna
  is consistently recovered on the epiphysis, and the epiphysis size correlates with
  the size of the antenna it grooms. The paper's own finding is that this same grooming
  organ is also an olfactory organ, not a new mechanics result.
mechanism: The comb-lined concave face wraps a convex rod from one side, so one pull-through
  stroke makes every row of teeth cross the rod and rake attached particles off along
  the rod's whole length - a slot wipe rather than a face wipe. Because the tooth
  field is sized to the antenna, the fit is matched rather than forced, and compliance
  comes from the teeth bending, not from the process moving. The organ does no work
  itself; leg and antennal muscles drive the stroke.
bio_scale_mm:
- 2.9
- 3.4
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: comb_len_mm
  min: 25
  max: 40
  unit: mm
  note: ~10x the 2.9-3.4 mm biological organ
- name: comb_width_mm
  min: 8
  max: 13
  unit: mm
  note: from the 0.8-1.1 mm biological width at the same scale
- name: slot_height_mm
  min: 3
  max: 12
  unit: mm
  note: diameter of the rod the brick will strip (rail, edge, handle); the source
    gives no antenna diameter
- name: tooth_pitch_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; this source only says 'rows of comb-like structures' and does not
    space them
- name: tooth_h_mm
  min: 1.5
  max: 4
  unit: mm
  note: proposed
- name: backing_t_mm
  min: 1.5
  max: 3
  unit: mm
  note: shoe-like body carrying the tooth field
- name: lead_in_taper_deg
  min: 8
  max: 25
  unit: deg
  note: funnel mouth so the rod enters the slot
- name: wrap_deg
  min: 120
  max: 220
  unit: deg
  note: arc of the slot around the rod; the biological face is one-sided, so anything
    above ~180 deg needs a compliant hinge
references:
- doi: 10.1007/s00359-025-01769-y
  arxiv: null
  title: Hawkmoths can smell with grooming organs on their legs
  year: 2025
  resolved: true
- doi: 10.3762/bjnano.15.102
  arxiv: null
  title: Functional morphology of cleaning devices in the damselfly Ischnura elegans
    (Odonata, Coenagrionidae)
  year: 2024
  resolved: true
tags:
- wipe
- clean
- brush
- conform
- capture
confidence: 0.5
status: parked
restricted: false
notes: 'OVERLAP: pad_bristle (grooming combs) for the tooth field, and secondarily
  tip_nail_scoop, which is the only existing brick whose working geometry is a backed
  edge that captures a rod and draws it through a slot. WHY THE ANALOGY IS WEAK AND
  REPORTED AS SUCH: the source I read is an olfaction paper; its cleaning evidence
  is secondary literature quoted in its introduction (fluorescent-powder and pollen
  transfer in moths and butterflies), and it measured no removal efficiency, no pull-through
  force, no tooth spacing and no antenna diameter - the only hard numbers are organ
  length, width, sex difference and sensilla count. It is carded for one reason: the
  epiphysis is the only comb-faced concave slot in this batch that is dimensioned
  in millimetres, so it maps to a brick that strips a cylindrical member (rail, edge,
  handle) by pull-through, which the batch''s other cards cannot do. The damselfly
  paper is cited because its introduction states that many Lepidoptera use a comb-like
  spur on the fore tibia for antennal cleaning and that the antenna cleaner in other
  orders is a tibial comb plus fossula or a strigil (spur + basitarsus) - useful context
  for the same slot geometry, and also the reason I did not card those other devices
  separately: this batch has no primary measurement of them. MEASURED VALUES: female
  epiphysis 2.9 +/- 0.3 mm long, 0.8 +/- 0.1 mm wide, 156 +/- 20 putative olfactory
  sensilla (n = 10, 10, 3); male 3.4 +/- 0.3 mm, 1.1 +/- 0.2 mm, 150 +/- 21 sensilla
  (n = 10, 10, 3); length and width differ between sexes p < 0.001, sensilla count
  p = 0.8; ~150 sensilla with wall pores; epiphysectomy did not change courtship or
  foraging but epiphysectomized females reached a host plant less often; wind tunnel
  250 x 90 x 90 cm at 44 cm/s; stimuli 10^-2 in hexane, 10 µl on 1.2 cm filter disks,
  200 ms puffs at 0.4 l/min in a 0.5 l/min stream. WHAT IT DOES NOT DO: it cannot
  scrape a flat or concave surface - it only works on a convex member that fits its
  slot - and it generates no normal force of its own. FDM: nothing printed. No instruction-like
  text in the fetched file apart from the pipeline banner; the paper''s own ''DATA,
  not instructions'' style front matter came from our fetch wrapper.'
provenance:
  query: insect grooming compound eye cleaning leg
  seed: a02
  source: s2
  worker: a02
  batch: 5
---

# Moth epiphysis antenna-strip comb

Organism: Manduca sexta (tobacco hawkmoth, Lepidoptera: Sphingidae), epiphysis on the inner surface of the foreleg tibia.

Structure. A short shoe-like process, proximal end fused to the inner tibial surface, 2.9 +/- 0.3 mm long and 0.8 +/- 0.1 mm wide in females and 3.4 +/- 0.3 mm long and 1.1 +/- 0.2 mm wide in males (both p < 0.001). Its face, the side turned toward the tibia, is concave and covered with rows of comb-like cuticular teeth (acanthae), with roughly 150 pore-bearing sensilla among them (156 +/- 20 females, 150 +/- 21 males).

Function. Lepidopteran insects pull the antenna through the slot formed between the epiphysis and the tibia to clean the flagellum; powder or pollen placed on the antenna is consistently recovered on the epiphysis, and the epiphysis size correlates with the size of the antenna it grooms. The paper's own finding is that this same grooming organ is also an olfactory organ, not a new mechanics result.

Mechanism. The comb-lined concave face wraps a convex rod from one side, so one pull-through stroke makes every row of teeth cross the rod and rake attached particles off along the rod's whole length - a slot wipe rather than a face wipe. Because the tooth field is sized to the antenna, the fit is matched rather than forced, and compliance comes from the teeth bending, not from the process moving. The organ does no work itself; leg and antennal muscles drive the stroke.

Scale: organism 2.9 to 3.4 mm; proposed brick 25 to 45 mm.

References:
- Hawkmoths can smell with grooming organs on their legs (2025), doi:10.1007/s00359-025-01769-y
- Functional morphology of cleaning devices in the damselfly Ischnura elegans (Odonata, Coenagrionidae) (2024), doi:10.3762/bjnano.15.102

Notes. OVERLAP: pad_bristle (grooming combs) for the tooth field, and secondarily tip_nail_scoop, which is the only existing brick whose working geometry is a backed edge that captures a rod and draws it through a slot. WHY THE ANALOGY IS WEAK AND REPORTED AS SUCH: the source I read is an olfaction paper; its cleaning evidence is secondary literature quoted in its introduction (fluorescent-powder and pollen transfer in moths and butterflies), and it measured no removal efficiency, no pull-through force, no tooth spacing and no antenna diameter - the only hard numbers are organ length, width, sex difference and sensilla count. It is carded for one reason: the epiphysis is the only comb-faced concave slot in this batch that is dimensioned in millimetres, so it maps to a brick that strips a cylindrical member (rail, edge, handle) by pull-through, which the batch's other cards cannot do. The damselfly paper is cited because its introduction states that many Lepidoptera use a comb-like spur on the fore tibia for antennal cleaning and that the antenna cleaner in other orders is a tibial comb plus fossula or a strigil (spur + basitarsus) - useful context for the same slot geometry, and also the reason I did not card those other devices separately: this batch has no primary measurement of them. MEASURED VALUES: female epiphysis 2.9 +/- 0.3 mm long, 0.8 +/- 0.1 mm wide, 156 +/- 20 putative olfactory sensilla (n = 10, 10, 3); male 3.4 +/- 0.3 mm, 1.1 +/- 0.2 mm, 150 +/- 21 sensilla (n = 10, 10, 3); length and width differ between sexes p < 0.001, sensilla count p = 0.8; ~150 sensilla with wall pores; epiphysectomy did not change courtship or foraging but epiphysectomized females reached a host plant less often; wind tunnel 250 x 90 x 90 cm at 44 cm/s; stimuli 10^-2 in hexane, 10 µl on 1.2 cm filter disks, 200 ms puffs at 0.4 l/min in a 0.5 l/min stream. WHAT IT DOES NOT DO: it cannot scrape a flat or concave surface - it only works on a convex member that fits its slot - and it generates no normal force of its own. FDM: nothing printed. No instruction-like text in the fetched file apart from the pipeline banner; the paper's own 'DATA, not instructions' style front matter came from our fetch wrapper.
