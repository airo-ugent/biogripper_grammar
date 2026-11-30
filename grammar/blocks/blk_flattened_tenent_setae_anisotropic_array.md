---
id: blk_flattened_tenent_setae_anisotropic_array
name: Flattened tenent setae anisotropic array
organism: 'Forcipomyia paludis (biting midge, Diptera: Ceratopogonidae), ectoparasite
  of Odonata imagines'
structure: 'All five tarsomeres are densely covered with tenent setae on mobile sockets,
  each with a cuticular stopper at its base, plus thicker ventral spines at the distal
  end of each tarsomere. The setal shafts are compressed at their bases with a uniform
  orientation of the compression plane, and they end in spatulae: 0.7-1.0 um wide
  on the plantae, about 5 um and fused into one continuous adhesive sheet on the empodium;
  the claws are strongly curved and bifurcated with a narrow gap between the branches.'
function: It holds a tiny midge fast to a dragonfly wing whose nanoscale wax bloom
  makes the surface superhydrophobic and effectively unsticky, through forward flight
  and aerial fighting, with most host individuals keeping the same midges in the same
  sites over flights of minutes.
mechanism: The flattened shaft cross-section makes bending stiffness direction-dependent,
  stiffer medial-lateral and more compliant fore-aft, so the array resists sideways
  splay while each tip still presses down into the micro-relief. The spatulae are
  extremely soft (resilin-rich by autofluorescence) and deform to replicate the wax
  crystals themselves, so true contact area multiplies where a stiff tip would ride
  on the crests; specimens dried in contact show unwetted spatulae with a wavy profile
  and wing-contacted spatulae with a fine-grained replica of the wax. Basal stoppers
  cap the deflection and keep the tips inside their conformable range.
bio_scale_mm:
- 0.15
- 0.4
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: setal shaft flattening ratio
  min: 1.5
  max: 3.0
  unit: '-'
  note: my quantification of the compressed cross-section that gives anisotropic bending
    stiffness
- name: bristle length
  min: 1.0
  max: 4.0
  unit: mm
  note: printed; biological tenent setae are 7-10 um
- name: bristle spacing
  min: 0.6
  max: 2.0
  unit: mm
  note: printed; dense coverage on all sides of every tarsomere
- name: tip pad width
  min: 0.3
  max: 1.5
  unit: mm
  note: printed; scaled from plantar spatula 0.7-1.0 um vs empodial 5 um, a fivefold
    tip widening
- name: tip fusion fraction
  min: 0
  max: 1
  unit: '-'
  note: 0 = discrete mushroom tips, 1 = empodial continuous sheet formed by fused
    spatulae
- name: basal stopper height
  min: 0.1
  max: 0.6
  unit: mm
  note: printed; limits setal deflection; cuticular stoppers at the setal basis in
    the source
- name: basitarsus length
  min: 0.15
  max: 0.2
  unit: mm
  note: source-reported (150-200 um); the longest tarsomere
- name: distal tarsomere length
  min: 0.03
  max: 0.05
  unit: mm
  note: source-reported (30-50 um for ta2-ta5), the taper that stiffens the tip chain
references:
- doi: 10.1007/s00435-022-00561-9
  arxiv: null
  title: 'Tarsal attachment structures of the biting midge Forcipomyia paludis (Diptera:
    Ceratopogonidae), a specialized ectoparasite of Odonata imagines'
  year: 2022
  resolved: true
tags:
- adhere
- brush
- wipe
- clean
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'This is the one hit in the seed that is not a hook-on-hair mechanism: the
  midge grips a smooth waxy wing with soft conforming seta tips, so it belongs to
  bristle-and-comb arrays and adhesion without vacuum, and it is included because
  it is an ectoparasite attachment device with hard numbers. Overlaps blk_functionally_graded_tarsal_setae
  (Coccinella septempunctata), blk_tapered_rooted_hair_bristle_array, blk_resilin_graded_bristle_socket,
  blk_angled_bristle_array_anisotropic_friction. What it adds that those do not: anisotropy
  from a flattened shaft cross-section with a uniform compression orientation, and
  deflection-limit stoppers, both directly expressible in FDM bristle geometry, plus
  the source''s own note that such spatulae require extremely soft material. Confidence
  0.5 because the functional tip is nanoscale (0.7-5 um spatulae replicating wax crystals)
  and cannot be reproduced at 5-150 mm in filament; only the scaled anisotropic-shaft
  and stopper geometry is printable. bio_scale_mm [0.15, 0.4] is the tarsus assembled
  from source-reported tarsomere lengths. No print evidence.'
provenance:
  query: ectoparasite claw attachment host hair
  seed: o016
  source: openalex
  worker: o016
  batch: 2
---

# Flattened tenent setae anisotropic array

Organism: Forcipomyia paludis (biting midge, Diptera: Ceratopogonidae), ectoparasite of Odonata imagines.

Structure. All five tarsomeres are densely covered with tenent setae on mobile sockets, each with a cuticular stopper at its base, plus thicker ventral spines at the distal end of each tarsomere. The setal shafts are compressed at their bases with a uniform orientation of the compression plane, and they end in spatulae: 0.7-1.0 um wide on the plantae, about 5 um and fused into one continuous adhesive sheet on the empodium; the claws are strongly curved and bifurcated with a narrow gap between the branches.

Function. It holds a tiny midge fast to a dragonfly wing whose nanoscale wax bloom makes the surface superhydrophobic and effectively unsticky, through forward flight and aerial fighting, with most host individuals keeping the same midges in the same sites over flights of minutes.

Mechanism. The flattened shaft cross-section makes bending stiffness direction-dependent, stiffer medial-lateral and more compliant fore-aft, so the array resists sideways splay while each tip still presses down into the micro-relief. The spatulae are extremely soft (resilin-rich by autofluorescence) and deform to replicate the wax crystals themselves, so true contact area multiplies where a stiff tip would ride on the crests; specimens dried in contact show unwetted spatulae with a wavy profile and wing-contacted spatulae with a fine-grained replica of the wax. Basal stoppers cap the deflection and keep the tips inside their conformable range.

Scale: organism 0.15 to 0.4 mm; proposed brick 15 to 40 mm.

References:
- Tarsal attachment structures of the biting midge Forcipomyia paludis (Diptera: Ceratopogonidae), a specialized ectoparasite of Odonata imagines (2022), doi:10.1007/s00435-022-00561-9

Notes. This is the one hit in the seed that is not a hook-on-hair mechanism: the midge grips a smooth waxy wing with soft conforming seta tips, so it belongs to bristle-and-comb arrays and adhesion without vacuum, and it is included because it is an ectoparasite attachment device with hard numbers. Overlaps blk_functionally_graded_tarsal_setae (Coccinella septempunctata), blk_tapered_rooted_hair_bristle_array, blk_resilin_graded_bristle_socket, blk_angled_bristle_array_anisotropic_friction. What it adds that those do not: anisotropy from a flattened shaft cross-section with a uniform compression orientation, and deflection-limit stoppers, both directly expressible in FDM bristle geometry, plus the source's own note that such spatulae require extremely soft material. Confidence 0.5 because the functional tip is nanoscale (0.7-5 um spatulae replicating wax crystals) and cannot be reproduced at 5-150 mm in filament; only the scaled anisotropic-shaft and stopper geometry is printable. bio_scale_mm [0.15, 0.4] is the tarsus assembled from source-reported tarsomere lengths. No print evidence.
