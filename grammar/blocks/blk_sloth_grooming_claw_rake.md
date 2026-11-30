---
id: blk_sloth_grooming_claw_rake
name: Sloth grooming claw rake
organism: Bradypus variegatus and Choloepus hoffmanni (three- and two-toed sloths)
structure: Each digit ends in a long, strongly curved claw that over-reaches the pad,
  and during self-groom the foreclaw is driven into the coat as a single rake tine.
  Gilmore et al. report food wedged on the roof of the mouth being dislodged with
  a foreclaw, and Carder et al. code self-groom as scraping the fur surface back and
  forth with the claws.
function: Removes food left on the face and nose, dislodges material wedged on the
  palate, and scratches the abdomen, lower neck and anogenital region. Bouts last
  1 to 6 min, usually at night after a long inactive period.
mechanism: 'The claw acts as a curved cantilever: its tip passes the skin while the
  stiffer shaft lags behind, so the stroke drags pelage and debris rather than cutting
  tissue. Several near-parallel claws on one limb set a fixed tine spacing that catches
  particles between them and carries them outward on the return half of the stroke.
  Penetration depth is set by digit flexion, and the same hook shape lets the limb
  hold a branch while the other limb grooms.'
bio_scale_mm:
- 30.0
- 70.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: claw_tine_height_mm
  min: 15
  max: 30
  unit: mm
  note: estimate; no source reports claw length (adult body mass 4.01-5.72 kg in Gilmore
    2001)
- name: tine_spacing_mm
  min: 5
  max: 12
  unit: mm
  note: spacing between parallel claws of one limb; debris-trapping gap, estimated
- name: tip_radius_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: sources report sharp nails (Moreno and Plese 2006) with no radius; printed
    tip kept rounded so it wipes without cutting the cleaned surface
- name: hook_curvature_radius_mm
  min: 8
  max: 25
  unit: mm
  note: curved cantilever that lets the tip clear the surface while the shaft engages;
    estimated
- name: coat_penetration_mm
  min: 3
  max: 15
  unit: mm
  note: depth of tine engagement with the pile; coat depth unreported, hair widths
    0.05-0.4 mm (Gilmore 2001)
- name: grooming_bout_duration_s
  min: 60
  max: 360
  unit: s
  note: 1-6 min reported by Meritt as reviewed by Gilmore et al. 2001; sets duty cycle
    for a wiping pass
references:
- doi: 10.1590/s0100-879x2001000100002
  arxiv: null
  title: 'Sloth biology: an update on their physiological ecology, behavior and role
    as vectors of arthropods and arboviruses'
  year: 2001
  resolved: true
- doi: 10.3390/ani8110216
  arxiv: null
  title: The Impact of 'Selfie' Tourism on the Behaviour and Welfare of Brown-Throated
    Three-Toed Sloths
  year: 2018
  resolved: true
- doi: 10.1896/1413-4411.7.1.10
  arxiv: null
  title: The Illegal Traffic in Sloths and Threats to Their Survival in Colombia
  year: 2006
  resolved: true
tags:
- scrape
- brush
- capture
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps pad_bristle (insect grooming setae and combs) but is the coarse end
  of that family: 3-4 widely spaced curved tines instead of a dense setae field, so
  it is far more forgiving at FDM scale. No printed or robotic sloth-claw analogue
  exists in these hits, so fdm_evidence and other_print_evidence are empty and print_scale_mm
  is my own choice: 45 mm for a clip-on tip brick carrying three tines on a cobot
  finger, 90 mm for a full finger-length rake, with the 15-30 mm tines inside that
  envelope. bio_scale_mm [30, 70] is an estimate scaled from the reported 4.01-5.72
  kg adult masses; the sources give no claw length. actuation is likewise my proposal,
  not the sources'' - they describe animal use only. Moreno and Plese record clipped
  and mutilated nails in the trade and ectoparasite skin disease in 8 of 277 rescued
  sloths, which is indirect functional evidence that the claw set is the grooming
  organ. No instruction-like content in the fetched texts beyond publisher download
  and terms-of-use boilerplate.'
provenance:
  query: sloth claw grooming
  seed: s080
  source: openalex
  worker: s080
  batch: 1
---

# Sloth grooming claw rake

Organism: Bradypus variegatus and Choloepus hoffmanni (three- and two-toed sloths).

Structure. Each digit ends in a long, strongly curved claw that over-reaches the pad, and during self-groom the foreclaw is driven into the coat as a single rake tine. Gilmore et al. report food wedged on the roof of the mouth being dislodged with a foreclaw, and Carder et al. code self-groom as scraping the fur surface back and forth with the claws.

Function. Removes food left on the face and nose, dislodges material wedged on the palate, and scratches the abdomen, lower neck and anogenital region. Bouts last 1 to 6 min, usually at night after a long inactive period.

Mechanism. The claw acts as a curved cantilever: its tip passes the skin while the stiffer shaft lags behind, so the stroke drags pelage and debris rather than cutting tissue. Several near-parallel claws on one limb set a fixed tine spacing that catches particles between them and carries them outward on the return half of the stroke. Penetration depth is set by digit flexion, and the same hook shape lets the limb hold a branch while the other limb grooms.

Scale: organism 30 to 70 mm; proposed brick 45 to 90 mm.

References:
- Sloth biology: an update on their physiological ecology, behavior and role as vectors of arthropods and arboviruses (2001), doi:10.1590/s0100-879x2001000100002
- The Impact of 'Selfie' Tourism on the Behaviour and Welfare of Brown-Throated Three-Toed Sloths (2018), doi:10.3390/ani8110216
- The Illegal Traffic in Sloths and Threats to Their Survival in Colombia (2006), doi:10.1896/1413-4411.7.1.10

Notes. Overlaps pad_bristle (insect grooming setae and combs) but is the coarse end of that family: 3-4 widely spaced curved tines instead of a dense setae field, so it is far more forgiving at FDM scale. No printed or robotic sloth-claw analogue exists in these hits, so fdm_evidence and other_print_evidence are empty and print_scale_mm is my own choice: 45 mm for a clip-on tip brick carrying three tines on a cobot finger, 90 mm for a full finger-length rake, with the 15-30 mm tines inside that envelope. bio_scale_mm [30, 70] is an estimate scaled from the reported 4.01-5.72 kg adult masses; the sources give no claw length. actuation is likewise my proposal, not the sources' - they describe animal use only. Moreno and Plese record clipped and mutilated nails in the trade and ectoparasite skin disease in 8 of 277 rescued sloths, which is indirect functional evidence that the claw set is the grooming organ. No instruction-like content in the fetched texts beyond publisher download and terms-of-use boilerplate.
