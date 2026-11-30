---
id: blk_ladybird_beetle_tarsal_setae_pad
name: Ladybird beetle tarsal setae pad
organism: Coccinella septempunctata (seven-spot ladybird)
structure: 'The underside of the tarsus is a hairy footpad: a dense brush of fine,
  flexible setae whose tips are wetted by a secretion the beetle spreads at the contact.'
function: It lets the beetle walk vertically and upside-down on smooth glass and on
  leaves, gripping harder on waxy surfaces of the kind in its habitat.
mechanism: 'Cryo-SEM and inverted microscopy showed the contact fluid layer between
  pad and substrate is thinner than 10 to 20 nm, and the measured adhesion scales
  with the square root of the dispersive component of the substrate''s surface free
  energy while the polar component does nothing, so intermolecular forces rather than
  capillarity carry the load. The setal array supplies that contact: the hairs bend
  to the surface and spread the secretion into a film only nanometres thick over the
  real contact area.'
bio_scale_mm:
- 0.3
- 1.5
print_scale_mm:
- 12.0
- 28.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle_diameter_mm
  min: 0.35
  max: 1.2
  unit: mm
  note: print-side proposal; the abstract gives no seta diameter; keep at or above
    twice a 0.4 mm nozzle
- name: bristle_pitch_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: print-side proposal; centre-to-centre spacing of the setal array
- name: bristle_height_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: print-side proposal; free length that lets the array conform to a curved target
- name: bristle_lean_deg
  min: 0.0
  max: 40.0
  unit: deg
  note: print-side proposal; pre-tilt gives the array a drag direction
- name: pad_diameter_mm
  min: 12.0
  max: 28.0
  unit: mm
  note: fingertip pad footprint, matched to the pad family of bricks
- name: backing_thickness_mm
  min: 1.5
  max: 5.0
  unit: mm
  note: print-side proposal; soft backing that lets the array follow a concave bowl
references:
- doi: 10.1038/s41598-021-87383-9
  arxiv: null
  title: Evidence for intermolecular forces involved in ladybird beetle tarsal setae
    adhesion
  year: 2021
  resolved: true
tags:
- adhere
- conform
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'Source card for the registry gap pad_bristle (bricks.json:89, biology listed
  at :92 as insect grooming setae and combs, no card yet); also overlaps pad_plain
  (a plain tip pad is the control coupon) and pad_scales / blk_snake_scale (both give
  direction-dependent friction from an array of small protrusions). Evidence limit:
  this hit had only the abstract read here and no open-access full text, so the source
  reports no dimensions at all; bio_scale_mm is my estimate for the plantar setal
  field of a 5 to 8 mm beetle, not a measurement, and print_scale_mm is chosen from
  the library''s fingertip pads rather than from a published print, which is why fdm_evidence
  and other_print_evidence are empty. Honest confidence statement: a TPU 95A bristle
  array reproduces the geometry and the conformability, but not the load-bearing mechanism.
  The beetle adheres across a 10 to 20 nm fluid film, four orders of magnitude below
  a 0.4 mm nozzle, so a printed pad cannot reach intermolecular contact over its whole
  array; what a print can reproduce is a soft, high-conformability bristle tip that
  grips a held microfibre cloth by contact and friction on smooth and waxy targets,
  which a coupon test on glass and on a waxed tile would settle. Substrate selection
  is a real design lever here: the pad should be tested against high-dispersive-energy
  surfaces, where the beetle performs best. Uncited leads in the same hit list, all
  title-only with no abstract and therefore not references: Stork 1980 10.1111/j.1096-3642.1980.tb01121.x
  and Stork 1983 10.1080/00222938300770481 (beetle tarsal setae morphology and adherence
  to glass), Noll 2004 10.1093/ae/50.3.170, Stork and Evans 1976 10.1016/0020-7322(76)90006-4,
  and especially Peisker, Michels and Gorb 2013 10.1038/ncomms2576, whose title reports
  a material gradient within a single adhesive seta; a graded seta is a genuinely
  printable idea (multi-durometer or variable-density bristle) and deserves its own
  seed with full-text prefetch. Class note: filed under bristle and comb arrays because
  it is a setal array, but its real home is adhesion without vacuum, and its promotion
  value there depends on the unbridgeable nanometre gap above. No fetched text, so
  no embedded instruction was encountered.'
provenance:
  query: insect grooming tarsal comb setae
  seed: s083
  source: crossref
  worker: s083
  batch: 1
---

# Ladybird beetle tarsal setae pad

Organism: Coccinella septempunctata (seven-spot ladybird).

Structure. The underside of the tarsus is a hairy footpad: a dense brush of fine, flexible setae whose tips are wetted by a secretion the beetle spreads at the contact.

Function. It lets the beetle walk vertically and upside-down on smooth glass and on leaves, gripping harder on waxy surfaces of the kind in its habitat.

Mechanism. Cryo-SEM and inverted microscopy showed the contact fluid layer between pad and substrate is thinner than 10 to 20 nm, and the measured adhesion scales with the square root of the dispersive component of the substrate's surface free energy while the polar component does nothing, so intermolecular forces rather than capillarity carry the load. The setal array supplies that contact: the hairs bend to the surface and spread the secretion into a film only nanometres thick over the real contact area.

Scale: organism 0.3 to 1.5 mm; proposed brick 12 to 28 mm.

References:
- Evidence for intermolecular forces involved in ladybird beetle tarsal setae adhesion (2021), doi:10.1038/s41598-021-87383-9

Notes. Source card for the registry gap pad_bristle (bricks.json:89, biology listed at :92 as insect grooming setae and combs, no card yet); also overlaps pad_plain (a plain tip pad is the control coupon) and pad_scales / blk_snake_scale (both give direction-dependent friction from an array of small protrusions). Evidence limit: this hit had only the abstract read here and no open-access full text, so the source reports no dimensions at all; bio_scale_mm is my estimate for the plantar setal field of a 5 to 8 mm beetle, not a measurement, and print_scale_mm is chosen from the library's fingertip pads rather than from a published print, which is why fdm_evidence and other_print_evidence are empty. Honest confidence statement: a TPU 95A bristle array reproduces the geometry and the conformability, but not the load-bearing mechanism. The beetle adheres across a 10 to 20 nm fluid film, four orders of magnitude below a 0.4 mm nozzle, so a printed pad cannot reach intermolecular contact over its whole array; what a print can reproduce is a soft, high-conformability bristle tip that grips a held microfibre cloth by contact and friction on smooth and waxy targets, which a coupon test on glass and on a waxed tile would settle. Substrate selection is a real design lever here: the pad should be tested against high-dispersive-energy surfaces, where the beetle performs best. Uncited leads in the same hit list, all title-only with no abstract and therefore not references: Stork 1980 10.1111/j.1096-3642.1980.tb01121.x and Stork 1983 10.1080/00222938300770481 (beetle tarsal setae morphology and adherence to glass), Noll 2004 10.1093/ae/50.3.170, Stork and Evans 1976 10.1016/0020-7322(76)90006-4, and especially Peisker, Michels and Gorb 2013 10.1038/ncomms2576, whose title reports a material gradient within a single adhesive seta; a graded seta is a genuinely printable idea (multi-durometer or variable-density bristle) and deserves its own seed with full-text prefetch. Class note: filed under bristle and comb arrays because it is a setal array, but its real home is adhesion without vacuum, and its promotion value there depends on the unbridgeable nanometre gap above. No fetched text, so no embedded instruction was encountered.
