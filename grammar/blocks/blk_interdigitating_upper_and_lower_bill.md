---
id: blk_interdigitating_upper_and_lower_bill
name: Interdigitating upper and lower bill lamellar rows
organism: Anatidae (ducks, geese, swans); the freckled duck (Stictonetta naevosa)
  as the extreme case with flamingo-like bill features
structure: Lamellae line the margins of the maxilla and of the mandible, so closing
  the jaws brings two bristle rows face to face across the food chamber, with the
  tongue and the ridged roof of the upper bill as the third and fourth surfaces of
  that channel.
function: Narrows the exit from the bill to a bristle wall while the jaws are nearly
  shut, so fluid is squeezed past the rows and the captured load stays inside and
  is transported towards the oesophagus.
mechanism: 'Each row is a compliant wall whose effective porosity depends on jaw gap:
  wide open, fluid enters without restriction; nearly shut, the two rows interleave
  and what remains between them is the flow area. Retention then comes from two deflectable
  combs instead of one fixed screen, so a lodged particle is pushed aside by the opposing
  filaments rather than blinding an aperture. The sources here tie the tongue and
  palatal structures to how the load is moved through the bill, which means the pumping
  and the sieving are separate elements that the jaws bring together.'
bio_scale_mm:
- 30.0
- 90.0
print_scale_mm:
- 45.0
- 85.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: jaw gap at which the two rows meet
  min: 1
  max: 10
  unit: mm
  note: Proposed; sets the closing stroke over which the face goes from open to sieving
- name: row height, upper jaw
  min: 3
  max: 10
  unit: mm
  note: Proposed, from the taller maxillary row described for filtering anatids
- name: row height, lower jaw
  min: 1.5
  max: 6
  unit: mm
  note: Proposed; shorter than the upper row so the pair interleaves rather than butt-contacts
- name: filament spacing, both rows
  min: 0.5
  max: 3.0
  unit: mm
  note: Proposed; FDM lower bound at 0.4 mm nozzle. Sources describe fine lamellae
    without a count
- name: row phase offset between jaws
  min: 0
  max: 50
  unit: '% of pitch'
  note: Proposed; 50 percent puts upper filaments between lower ones, 0 aligns them
    into open channels
- name: rows per jaw
  min: 1
  max: 2
  unit: count
  note: Sources attest lamellae on both jaws but do not count multiple rows on one
    jaw; two is a template option, not a claim
- name: insert length along the jaw margin
  min: 40
  max: 85
  unit: mm
  note: My estimate of an anatid bill margin scaled to a cobot fingertip
references:
- doi: 10.1515/orhu-2017-0004
  arxiv: null
  title: The cranial morphometrics of the wildfowl (Anatidae)
  year: 2017
  resolved: true
- doi: 10.1071/zo9850849
  arxiv: null
  title: An Experimental Investigation of Filter-Feeding on Zooplankton by Some Specialized
    Waterfowl.
  year: 1985
  resolved: true
- doi: 10.1371/journal.pone.0278737
  arxiv: null
  title: 'A new Paleogene fossil and a new dataset for waterfowl (Aves: Anseriformes)
    clarify phylogeny, ecological evolution, and avian evolution at the K-Pg Boundary'
  year: 2024
  resolved: true
tags:
- capture
- clean
- wipe
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: nearest existing bricks are blk_goose_lamellae_and_cone_shearing_pair
  (goose mandibular lamellae against palatal cones) and blk_duck_bill_lamellae_sieve_comb;
  blk_duck_tongue_papillae_filter_brush and blk_bill_tongue_organ_gate_load_ridges
  cover the tongue and palate faces I only reference in passing. The distinct element
  here is the MANDIBULAR row, which the literature in this seed states explicitly
  (''fine lamellae along the margins of the maxilla and mandible'', Pecsics 2017)
  but which the existing library seems to treat as upper-jaw only: a two-faced comb
  pair whose gap sets porosity, useful for holding cloth or a sponge between the rows
  during a wipe. The interleaving geometry, the phase offset and the gap-at-contact
  numbers are my engineering reading of that sentence, not a source measurement; the
  sources do not report the rows touching. Musser and Clarke 2024 is cited for rhamphothecal
  lamellae being an ancestral, family-wide anseriform feature, which is what makes
  the trait worth a generic brick rather than a species oddity. No printed or robotic
  analogue in any hit, so both evidence lists are empty. Kurk 2008''s statement that
  tongue and palate structures track food transport through the bill is the basis
  of my last mechanism sentence, but that hit has no DOI or arXiv id and cannot be
  referenced under the schema.'
provenance:
  query: anatid bill lamellae
  seed: rz007
  source: openalex
  worker: rz007
  batch: 3
---

# Interdigitating upper and lower bill lamellar rows

Organism: Anatidae (ducks, geese, swans); the freckled duck (Stictonetta naevosa) as the extreme case with flamingo-like bill features.

Structure. Lamellae line the margins of the maxilla and of the mandible, so closing the jaws brings two bristle rows face to face across the food chamber, with the tongue and the ridged roof of the upper bill as the third and fourth surfaces of that channel.

Function. Narrows the exit from the bill to a bristle wall while the jaws are nearly shut, so fluid is squeezed past the rows and the captured load stays inside and is transported towards the oesophagus.

Mechanism. Each row is a compliant wall whose effective porosity depends on jaw gap: wide open, fluid enters without restriction; nearly shut, the two rows interleave and what remains between them is the flow area. Retention then comes from two deflectable combs instead of one fixed screen, so a lodged particle is pushed aside by the opposing filaments rather than blinding an aperture. The sources here tie the tongue and palatal structures to how the load is moved through the bill, which means the pumping and the sieving are separate elements that the jaws bring together.

Scale: organism 30 to 90 mm; proposed brick 45 to 85 mm.

References:
- The cranial morphometrics of the wildfowl (Anatidae) (2017), doi:10.1515/orhu-2017-0004
- An Experimental Investigation of Filter-Feeding on Zooplankton by Some Specialized Waterfowl. (1985), doi:10.1071/zo9850849
- A new Paleogene fossil and a new dataset for waterfowl (Aves: Anseriformes) clarify phylogeny, ecological evolution, and avian evolution at the K-Pg Boundary (2024), doi:10.1371/journal.pone.0278737

Notes. OVERLAP: nearest existing bricks are blk_goose_lamellae_and_cone_shearing_pair (goose mandibular lamellae against palatal cones) and blk_duck_bill_lamellae_sieve_comb; blk_duck_tongue_papillae_filter_brush and blk_bill_tongue_organ_gate_load_ridges cover the tongue and palate faces I only reference in passing. The distinct element here is the MANDIBULAR row, which the literature in this seed states explicitly ('fine lamellae along the margins of the maxilla and mandible', Pecsics 2017) but which the existing library seems to treat as upper-jaw only: a two-faced comb pair whose gap sets porosity, useful for holding cloth or a sponge between the rows during a wipe. The interleaving geometry, the phase offset and the gap-at-contact numbers are my engineering reading of that sentence, not a source measurement; the sources do not report the rows touching. Musser and Clarke 2024 is cited for rhamphothecal lamellae being an ancestral, family-wide anseriform feature, which is what makes the trait worth a generic brick rather than a species oddity. No printed or robotic analogue in any hit, so both evidence lists are empty. Kurk 2008's statement that tongue and palate structures track food transport through the bill is the basis of my last mechanism sentence, but that hit has no DOI or arXiv id and cannot be referenced under the schema.
