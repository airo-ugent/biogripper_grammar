---
id: blk_claw_rim_with_soft_pad_synergy
name: Claw rim with soft pad synergy
organism: Insecta tarsi (pretarsal claws combined with arolium / plantular adhesive
  pads)
structure: A continuous soft adhesive pad set between and just proximal to a pair
  of rigid hooked claws, all carried on the same tarsal tip so the two organs contact
  the same protrusion at once.
function: 'Keeps the animal attached across the whole range of surface coarseness:
  the pad carries the load on large smooth asperities and fine surfaces, the claws
  on coarse ones, and where a protrusion is comparable to the whole tarsus both work
  together.'
mechanism: 'Pad adhesion scales with real contact area, which by Hertz grows in proportion
  to the protrusion radius, so pad lateral force rose from 0.60 N at R = 7 mm to 1.39
  N at R = 15 mm while the claw''s force fell from 4.17 N toward about 1.5 N over
  the same span. Used together the two organs beat claw alone, pad alone and even
  their arithmetic sum (4.46 N lateral and -0.71 N normal at R = 7 mm; 1.81 mJ dissipated
  before detachment versus 1.64 mJ for the claw and 0.07 mJ for the pad), because
  the hooks fix the pad''s position and preload while the pad holds the claw tips
  loaded into the asperity. The complementary roughness rule comes from bed bugs on
  PMMA: attachment is minimal at Ra 0.2-0.4 µm and rises on both sides of that window
  (0.8-2.5 mN, safety factor up to 133).'
bio_scale_mm:
- 0.05
- 2.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: protrusion radius covered
  min: 7.0
  max: 15.0
  unit: mm
  note: steel spheres on which the hybrid claw-plus-pad device was tested
- name: claws per hybrid unit
  min: 2
  max: 4
  unit: '-'
  note: the tested device had two front claws plus the pad
- name: pad lateral force
  min: 0.6
  max: 1.39
  unit: N
  note: grows with protrusion radius because contact area does
- name: hybrid lateral force
  min: 1.52
  max: 4.46
  unit: N
  note: claws plus pad; exceeds claw, pad or their sum at small protrusion radii
- name: hybrid normal force
  min: -0.71
  max: -0.16
  unit: N
  note: negative is pull-away from the surface; strongest at R = 7 mm
- name: energy dissipated before detachment
  min: 0.07
  max: 1.81
  unit: mJ
  note: pad 0.07 mJ, claw 1.64 mJ, hybrid 1.81 mJ at R = 7 mm
- name: fine roughness dead window
  min: 0.2
  max: 0.4
  unit: µm
  note: Ra on PMMA where bed-bug attachment was minimal; attachment rose below and
    above it (Dwyer-Joyce 2024)
references:
- doi: 10.1038/srep26219
  arxiv: null
  title: The synergy between the insect-inspired claws and adhesive pads increases
    the attachment ability on various rough surfaces
  year: 2016
  resolved: true
- doi: 10.1111/phen.12471
  arxiv: null
  title: Surface wettability affects attachment of male bed bugs Cimex lectularius
    to rough Perspex substrates
  year: 2024
  resolved: true
tags:
- adhere
- conform
- grasp
confidence: 0.74
status: verified
restricted: false
notes: 'This is the design rule for one brick rather than a second hook brick: a compliant
  TPU fingertip pad whose rim carries a band of rigid hook teeth, sized so the hooks
  cover coarse targets and the pad covers smooth curved ones - directly relevant to
  the batch-1 targets (wiping a glazed tile needs the pad, a grouted or brushed surface
  needs the rim). Overlaps recorded: pad_plain and pad_scales (tip family) plus the
  conforming-pads seeds s055/s060 (tree-frog toe pads, conformable pads) - the unique
  content here is the measured crossover plus the fact that the hybrid exceeds the
  sum of its parts, which neither of those seeds carries. Evidence caveats: Song et
  al.''s device is a built biomimetic tarsus but its materials and manufacturing are
  not in the first 20,000 characters I read (the Methods section was cut), so the
  evidence lists stay empty and the pad is described only through its measured forces
  and the Hertz relation. The bed-bug paper supplies a roughness window only, not
  a mechanism to print; I include it because the crossover datum is what tells a template
  author where hooks stop working. bio_scale_mm is my estimate for an insect tarsal
  tip (claws plus pad); print_scale_mm is proposed for a cobot fingertip pad. The
  wettability/superhydrophobic-coating result in the same paper (attachment down to
  0.2 mN on coated PMMA) is a surface-chemistry lead for a self-cleaning or repelling
  texture and is out of class here - I left it out of the cards and pass it to the
  curator as a possible seed.'
provenance:
  query: insect claw interlocking rough surface attachment
  seed: s114
  source: s2
  worker: s114
  batch: 1
---

# Claw rim with soft pad synergy

Organism: Insecta tarsi (pretarsal claws combined with arolium / plantular adhesive pads).

Structure. A continuous soft adhesive pad set between and just proximal to a pair of rigid hooked claws, all carried on the same tarsal tip so the two organs contact the same protrusion at once.

Function. Keeps the animal attached across the whole range of surface coarseness: the pad carries the load on large smooth asperities and fine surfaces, the claws on coarse ones, and where a protrusion is comparable to the whole tarsus both work together.

Mechanism. Pad adhesion scales with real contact area, which by Hertz grows in proportion to the protrusion radius, so pad lateral force rose from 0.60 N at R = 7 mm to 1.39 N at R = 15 mm while the claw's force fell from 4.17 N toward about 1.5 N over the same span. Used together the two organs beat claw alone, pad alone and even their arithmetic sum (4.46 N lateral and -0.71 N normal at R = 7 mm; 1.81 mJ dissipated before detachment versus 1.64 mJ for the claw and 0.07 mJ for the pad), because the hooks fix the pad's position and preload while the pad holds the claw tips loaded into the asperity. The complementary roughness rule comes from bed bugs on PMMA: attachment is minimal at Ra 0.2-0.4 µm and rises on both sides of that window (0.8-2.5 mN, safety factor up to 133).

Scale: organism 0.05 to 2 mm; proposed brick 20 to 60 mm.

References:
- The synergy between the insect-inspired claws and adhesive pads increases the attachment ability on various rough surfaces (2016), doi:10.1038/srep26219
- Surface wettability affects attachment of male bed bugs Cimex lectularius to rough Perspex substrates (2024), doi:10.1111/phen.12471

Notes. This is the design rule for one brick rather than a second hook brick: a compliant TPU fingertip pad whose rim carries a band of rigid hook teeth, sized so the hooks cover coarse targets and the pad covers smooth curved ones - directly relevant to the batch-1 targets (wiping a glazed tile needs the pad, a grouted or brushed surface needs the rim). Overlaps recorded: pad_plain and pad_scales (tip family) plus the conforming-pads seeds s055/s060 (tree-frog toe pads, conformable pads) - the unique content here is the measured crossover plus the fact that the hybrid exceeds the sum of its parts, which neither of those seeds carries. Evidence caveats: Song et al.'s device is a built biomimetic tarsus but its materials and manufacturing are not in the first 20,000 characters I read (the Methods section was cut), so the evidence lists stay empty and the pad is described only through its measured forces and the Hertz relation. The bed-bug paper supplies a roughness window only, not a mechanism to print; I include it because the crossover datum is what tells a template author where hooks stop working. bio_scale_mm is my estimate for an insect tarsal tip (claws plus pad); print_scale_mm is proposed for a cobot fingertip pad. The wettability/superhydrophobic-coating result in the same paper (attachment down to 0.2 mN on coated PMMA) is a surface-chemistry lead for a self-cleaning or repelling texture and is out of class here - I left it out of the cards and pass it to the curator as a possible seed.
