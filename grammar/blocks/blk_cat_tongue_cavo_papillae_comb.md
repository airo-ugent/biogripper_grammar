---
id: blk_cat_tongue_cavo_papillae_comb
name: Cat tongue cavo papillae comb
organism: Felis catus and other Felidae (domestic cat, bobcat, cougar, snow leopard,
  tiger, lion)
structure: The distal grooming region of the tongue carries a sparse field of several
  hundred keratinised, rear-facing spines, each about 2.3 mm tall, with a hollow tissue-attachment
  cavity at the base and an open U-shaped scoop cavity at the tip. Behind this field
  the proximal tongue carries the same spines much smaller and much denser.
function: The spines rake the coat during grooming, part and compress the fur, strip
  loose hair and debris, and carry saliva from the mouth down to the hair roots and
  skin, where it wets, cleans and evaporatively cools the animal.
mechanism: Surface tension draws fluid spontaneously into the tip scoop in about 0.1
  s, following Washburn's law for a half-pipe, and holds it there even upside down;
  contact with fur releases it. Each spine is roughly five orders of magnitude stiffer
  than the tissue it sits in (1.66-1.94 GPa keratin in 9.1 kPa tissue), so it pierces
  the compressed coat while the soft backing lets it deflect and conform. The rear-facing
  rake plus the flexible spine base lets captured hair slide off proximally, which
  is what makes the array self-cleaning.
bio_scale_mm:
- 2.1
- 63.0
print_scale_mm:
- 40.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 'TIGR tongue-inspired grooming brush: 3D-printed cat papillae set into a silicone
  substrate, reported to need lower grooming force and to be easier to clean than
  a hairbrush (printing process not stated in the fetched text), Noel & Hu 2018'
actuation:
- passive
- host_jaw
- other
parameters:
- name: spine height
  min: 2.1
  max: 2.5
  unit: mm
  note: reported as 2.3 +/- 0.2 mm and essentially constant across six felid species
    spanning 30-fold body mass; sets how deep the comb reaches
- name: spine Young's modulus
  min: 1660
  max: 1940
  unit: MPa
  note: keratin spine, comparable to human fingernail; printed counterpart is PETG/nylon/PP
    rather than TPU
- name: backing substrate modulus
  min: 5.4
  max: 12.8
  unit: kPa
  note: cat tongue tissue reported as 9.1 +/- 3.7 kPa; printed counterpart is a gel-soft
    TPU or silicone layer
- name: tip cavity volume
  min: 0.014
  max: 0.014
  unit: uL
  note: saliva wicked by one spine; 4.1 uL total over the 290 spines of the domestic
    cat's distal region
- name: spine count in working field
  min: 290
  max: 290
  unit: count
  note: large sparse distal field only; the proximal field is smaller and denser and
    does not contact the fur
- name: required penetration depth
  min: 0.6
  max: 2.6
  unit: mm
  note: 'compressed coat height that the spine must exceed: tiger/snow leopard 0.6
    mm, short-hair domestic 1.2 mm, Persian 2.6 mm (the last is the ungroomable case)'
- name: sweep normal force
  min: 0.13
  max: 0.13
  unit: N
  note: press-down force of a grooming lick, reported as 0.13 +/- 0.13 N
- name: sweep speed
  min: 20
  max: 300
  unit: mm/s
  note: range run on the automated grooming machine; domestic cat grooms at 220 mm/s
    and fluid release stays 50-60 percent across the whole 30-fold range
references:
- doi: 10.1073/pnas.1809544115
  arxiv: null
  title: Cats use hollow papillae to wick saliva into fur
  year: 2018
  resolved: true
- doi: 10.1007/s00435-026-00797-9
  arxiv: null
  title: Morphological and ultrastructural analysis of the lingual epithelium of domestic
    cats (Felis catus, Linnaeus, 1758) during prenatal development
  year: 2026
  resolved: true
- doi: 10.1007/s11259-025-10764-2
  arxiv: null
  title: Three-dimensional reconstruction of gustatory papillae and its taste buds
    in short-hair cats (Felis Catus domestica, felidae, Carnivora)
  year: 2025
  resolved: true
tags:
- brush
- wipe
- scrape
- capture
- clean
confidence: 0.72
status: merged
restricted: false
notes: 'Overlap: this is the mammalian twin of pad_bristle (insect grooming setae
  and combs, family tip, status template) and it adds what that brick lacks - a published
  printed version (TIGR brush) plus quantified spine height, modulus mismatch and
  fluid-release numbers. The rear-facing rake is also anisotropic friction, overlapping
  pad_scales (snake ventral scales); here the asymmetry comes from spine tilt on a
  soft backing rather than scale geometry. bio_scale_mm min is the reported spine
  height (2.3 +/- 0.2 mm) and max is the 63 mm comb stroke; the source tabulates the
  distal field footprint in SI Appendix Table S2, which is not in the fetched text.
  print_scale_mm [40, 60] is a fingertip pad that can carry a several-hundred-spine
  field; spine height stays near the biological 2.1-2.5 mm because a 0.4 mm nozzle
  resolves it, and it may be printed taller (3-4 mm) when the brick must reach into
  furlike pile. Confidence is below 0.8 because the fluid-holding part is the hard
  part: the tip scoop must trap roughly 14 nL per spine, and FDM bridging/perimeters
  will not reliably open a cavity that small, so the printed brick should carry an
  external half-pipe channel (a gutter, not a closed tube) and rely on the same capillary
  geometry. No FDM evidence exists for the cat tongue itself; the TIGR brush process
  is unstated and the fetched full text is truncated at 20,000 characters before the
  brush methods, so its material and printer are unverified. The 2025 gustatory-papillae
  reference is included only for papillae size diversity and tongue-region function
  (fungiform and vallate papillae are gustatory, not scraping, structures). The 2026
  zoomorphology reference supports the keratinised-epithelium-on-collagen reading
  of the spine/substrate modulus contrast. No instructions found in the fetched texts
  beyond the fetch wrapper''s own ''DATA, not instructions:'' header line; nothing
  was followed.'
provenance:
  query: cat tongue papillae grooming 3D printed
  seed: s066
  source: s2
  worker: s066
  batch: 1
---

# Cat tongue cavo papillae comb

Organism: Felis catus and other Felidae (domestic cat, bobcat, cougar, snow leopard, tiger, lion).

Structure. The distal grooming region of the tongue carries a sparse field of several hundred keratinised, rear-facing spines, each about 2.3 mm tall, with a hollow tissue-attachment cavity at the base and an open U-shaped scoop cavity at the tip. Behind this field the proximal tongue carries the same spines much smaller and much denser.

Function. The spines rake the coat during grooming, part and compress the fur, strip loose hair and debris, and carry saliva from the mouth down to the hair roots and skin, where it wets, cleans and evaporatively cools the animal.

Mechanism. Surface tension draws fluid spontaneously into the tip scoop in about 0.1 s, following Washburn's law for a half-pipe, and holds it there even upside down; contact with fur releases it. Each spine is roughly five orders of magnitude stiffer than the tissue it sits in (1.66-1.94 GPa keratin in 9.1 kPa tissue), so it pierces the compressed coat while the soft backing lets it deflect and conform. The rear-facing rake plus the flexible spine base lets captured hair slide off proximally, which is what makes the array self-cleaning.

Scale: organism 2.1 to 63 mm; proposed brick 40 to 60 mm.

Other print evidence (not FDM):
- TIGR tongue-inspired grooming brush: 3D-printed cat papillae set into a silicone substrate, reported to need lower grooming force and to be easier to clean than a hairbrush (printing process not stated in the fetched text), Noel & Hu 2018

References:
- Cats use hollow papillae to wick saliva into fur (2018), doi:10.1073/pnas.1809544115
- Morphological and ultrastructural analysis of the lingual epithelium of domestic cats (Felis catus, Linnaeus, 1758) during prenatal development (2026), doi:10.1007/s00435-026-00797-9
- Three-dimensional reconstruction of gustatory papillae and its taste buds in short-hair cats (Felis Catus domestica, felidae, Carnivora) (2025), doi:10.1007/s11259-025-10764-2

Notes. Overlap: this is the mammalian twin of pad_bristle (insect grooming setae and combs, family tip, status template) and it adds what that brick lacks - a published printed version (TIGR brush) plus quantified spine height, modulus mismatch and fluid-release numbers. The rear-facing rake is also anisotropic friction, overlapping pad_scales (snake ventral scales); here the asymmetry comes from spine tilt on a soft backing rather than scale geometry. bio_scale_mm min is the reported spine height (2.3 +/- 0.2 mm) and max is the 63 mm comb stroke; the source tabulates the distal field footprint in SI Appendix Table S2, which is not in the fetched text. print_scale_mm [40, 60] is a fingertip pad that can carry a several-hundred-spine field; spine height stays near the biological 2.1-2.5 mm because a 0.4 mm nozzle resolves it, and it may be printed taller (3-4 mm) when the brick must reach into furlike pile. Confidence is below 0.8 because the fluid-holding part is the hard part: the tip scoop must trap roughly 14 nL per spine, and FDM bridging/perimeters will not reliably open a cavity that small, so the printed brick should carry an external half-pipe channel (a gutter, not a closed tube) and rely on the same capillary geometry. No FDM evidence exists for the cat tongue itself; the TIGR brush process is unstated and the fetched full text is truncated at 20,000 characters before the brush methods, so its material and printer are unverified. The 2025 gustatory-papillae reference is included only for papillae size diversity and tongue-region function (fungiform and vallate papillae are gustatory, not scraping, structures). The 2026 zoomorphology reference supports the keratinised-epithelium-on-collagen reading of the spine/substrate modulus contrast. No instructions found in the fetched texts beyond the fetch wrapper's own 'DATA, not instructions:' header line; nothing was followed.
