---
id: blk_serrate_cirral_setae_zipper
name: Serrate cirral setae zipper
organism: Amphibalanus improvisus (bay barnacle)
structure: The rami of the posterior cirri (IV-VI) are lined with stiff serrate setae,
  each bearing a row of fine denticles along one edge, arranged as interleaving banks
  on each ramus. The anterior cirri (I-III) add intrinsic and newly described flexor
  muscles in both endo- and exopod, giving them finer independent articulation for
  handling what the net delivers.
function: Keeps six feathered leg-pairs from entangling as they are repeatedly flicked
  out and back, while the same external cuticle structures serve grooming, food capture,
  and support for the musculature that moves the cirri.
mechanism: 'On the opening stroke the denticle rows on neighbouring setae catch one
  another, so the setal banks key apart into an evenly spaced mesh instead of matting
  - described in the source as a zipper-like effect observed on high-speed video.
  On the fast return stroke the teeth are loaded against their rake direction and
  slide past each other, releasing the mesh and stripping material off the setae as
  it closes. Net result is asymmetric friction in a bristle array: it locks open under
  load and sheds its catch when reversed.'
bio_scale_mm:
- 1.26
- 1.6
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: cirri_pairs_with_serrate_setae
  min: 3
  max: 3
  unit: count
  note: Cirri IV-VI in the abstract; the other three pairs carry fine setae
- name: printed_bristle_length
  min: 5
  max: 15
  unit: mm
  note: Proposal; bristles on a 45-90 mm tip
- name: printed_bristle_pitch
  min: 2
  max: 6
  unit: mm
  note: Proposal; sets mesh opening. No setal spacing is reported in this seed
- name: printed_denticle_pitch
  min: 0.5
  max: 1.2
  unit: mm
  note: Proposal; the interlock feature, near the practical floor for a 0.4 mm TPU
    nozzle
- name: denticle_rake_angle
  min: 30
  max: 60
  unit: deg
  note: Proposal by analogy to one-way ratchet teeth; the source says serrate but
    gives no angle
- name: stroke_time_asymmetry
  min: 3
  max: 10
  unit: ratio
  note: Slow deploy and fast release, from the feeding rhythm reported in Miller 2007;
    the interlock only self-strips if the closing stroke is faster
- name: interlock_holding_torque
  min: null
  max: null
  unit: N.mm
  note: Not reported; would have to be measured on printed test coupons
references:
- doi: 10.1002/jmor.21517
  arxiv: null
  title: 'Functional morphology of cirri in the barnacle Amphibalanus improvisus (crustacea:
    Balanidae)'
  year: 2022
  resolved: true
- doi: 10.3354/meps07099
  arxiv: null
  title: 'Feeding in extreme flows: behavior compensates for mechanical constraints
    in barnacle cirri'
  year: 2007
  resolved: true
tags:
- capture
- brush
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Built from the abstract only (SEM, muCT and high-speed video); the abstract
  itself states possible implications for bio-inspired robotics. Consequence: no dimension
  is given for the setae, so bio_scale_mm borrows the cirrus VI ramus length reported
  by Miller 2007 for the same organ in another barnacle, and every geometric parameter
  except the pair count is my proposal, flagged as such. Overlaps pad_bristle (insect
  grooming setae and combs) - this card adds a different function for a bristle array:
  mutual keying so a dense brush opens into a regular mesh and self-strips on reversal,
  which is the failure mode any printed debris brush has. Also related to ratchet
  (avian tendon lock) in that the locking is tooth geometry, but here it is lateral
  between bristles and reversible each cycle. Doubt worth resolving before promotion:
  it may be geometric keying rather than true denticle-on-denticle ratcheting, and
  printed TPU barbs at 0.5-1.2 mm pitch may smear shut rather than click. The flexor-muscle
  half of the same paper (variable articulation of anterior cirri for food handling)
  is a separate segment-joint lead, not carded here because it duplicates vertebra
  and fin_ray.'
provenance:
  query: barnacle cirri feeding net
  seed: s103
  source: s2
  worker: s103
  batch: 1
---

# Serrate cirral setae zipper

Organism: Amphibalanus improvisus (bay barnacle).

Structure. The rami of the posterior cirri (IV-VI) are lined with stiff serrate setae, each bearing a row of fine denticles along one edge, arranged as interleaving banks on each ramus. The anterior cirri (I-III) add intrinsic and newly described flexor muscles in both endo- and exopod, giving them finer independent articulation for handling what the net delivers.

Function. Keeps six feathered leg-pairs from entangling as they are repeatedly flicked out and back, while the same external cuticle structures serve grooming, food capture, and support for the musculature that moves the cirri.

Mechanism. On the opening stroke the denticle rows on neighbouring setae catch one another, so the setal banks key apart into an evenly spaced mesh instead of matting - described in the source as a zipper-like effect observed on high-speed video. On the fast return stroke the teeth are loaded against their rake direction and slide past each other, releasing the mesh and stripping material off the setae as it closes. Net result is asymmetric friction in a bristle array: it locks open under load and sheds its catch when reversed.

Scale: organism 1.26 to 1.6 mm; proposed brick 45 to 90 mm.

References:
- Functional morphology of cirri in the barnacle Amphibalanus improvisus (crustacea: Balanidae) (2022), doi:10.1002/jmor.21517
- Feeding in extreme flows: behavior compensates for mechanical constraints in barnacle cirri (2007), doi:10.3354/meps07099

Notes. Built from the abstract only (SEM, muCT and high-speed video); the abstract itself states possible implications for bio-inspired robotics. Consequence: no dimension is given for the setae, so bio_scale_mm borrows the cirrus VI ramus length reported by Miller 2007 for the same organ in another barnacle, and every geometric parameter except the pair count is my proposal, flagged as such. Overlaps pad_bristle (insect grooming setae and combs) - this card adds a different function for a bristle array: mutual keying so a dense brush opens into a regular mesh and self-strips on reversal, which is the failure mode any printed debris brush has. Also related to ratchet (avian tendon lock) in that the locking is tooth geometry, but here it is lateral between bristles and reversible each cycle. Doubt worth resolving before promotion: it may be geometric keying rather than true denticle-on-denticle ratcheting, and printed TPU barbs at 0.5-1.2 mm pitch may smear shut rather than click. The flexor-muscle half of the same paper (variable articulation of anterior cirri for food handling) is a separate segment-joint lead, not carded here because it duplicates vertebra and fin_ray.
