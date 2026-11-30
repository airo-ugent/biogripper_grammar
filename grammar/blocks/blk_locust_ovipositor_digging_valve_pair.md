---
id: blk_locust_ovipositor_digging_valve_pair
name: Locust ovipositor digging valve pair
organism: Acrididae locust, female (genus/species not named in the abstract I read)
structure: The tip of the egg-laying organ is made of two pairs of stiffened (sclerotized)
  cuticular plates called valves, a dorsal pair that does the tunnel digging and a
  ventral pair that plugs the bore. The organ is slender and tapered and emerges from
  an abdomen that lengthens as insertion proceeds.
function: The female drives this organ down into soil to deposit eggs well below the
  surface, where they are shielded from predators and incubate under better conditions.
  It excavates by parting and shuffling granular material sideways rather than by
  drilling or by carrying cuttings back out.
mechanism: The dorsal valves load the soil along two axes, one parallel to the direction
  of advance and one across it, and the cross-axis strokes are the working strokes
  that shuffle and compress the granular medium. The plates are markedly stiffer across
  that working axis than along the advance direction, so the tip can open a slit at
  low insertion force while still resisting sideways buckling against packed soil.
  Within the animal's normal force range the valves only bend elastically and do not
  fail, and wetter, more compliant cuticle trades stiffness for resistance to breaking.
bio_scale_mm:
- 8.0
- 20.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- host_jaw
- passive
parameters:
- name: valve length
  min: 40
  max: 120
  unit: mm
  note: proposed template range; the source reports no dimensions
- name: tip wedge half-angle
  min: 5
  max: 20
  unit: deg
  note: proposed parting taper for granular media; value not in source
- name: base-to-tip thickness taper
  min: 3
  max: 8
  unit: ratio
  note: proposed; stiff root blending into a thin sliding tip
- name: working-to-advance stiffness ratio
  min: 3
  max: 20
  unit: ratio
  note: source states the direction dependence without a number; the upper bound borrows
    the ~19x stiffness spread the same paper measures between mature and pre-mature
    valves
- name: soft resilient layer fraction
  min: 0.2
  max: 0.5
  unit: fraction of section thickness
  note: proposed bilayer standing in for the hydrated cuticle, which lowers stiffness
    but raises damage tolerance
- name: reciprocating stroke amplitude
  min: 2
  max: 10
  unit: mm
  note: the source identifies two orthogonal stroke axes but gives no amplitudes;
    range proposed
- name: insertion force
  min: null
  max: null
  unit: N
  note: abstract says only 'within the physiological force range and beyond'; no values
    in what I read
- name: clearance to gap wall
  min: 0.5
  max: 3
  unit: mm
  note: proposed; the compliant advance axis needs room to part material inside a
    narrow gap
references:
- doi: 10.1101/2021.12.22.473831
  arxiv: null
  title: 'The Biomechanics of the Locust Ovipositor Valves: a Unique Digging Apparatus'
  year: 2021
  resolved: true
tags:
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: adds a directional-stiffness rule to `taper` (brittle-star/seahorse
  tapers, SpiRobs) and `log_spiral`, both of which taper a profile but do not make
  the section stiff across one axis and compliant along the other; `flexure` gives
  hinges, not this anisotropic flat-plate behaviour. Print scale 40-120 mm chosen
  so the probe reaches behind a pipe or into a bowl rim and corner without exceeding
  150 mm (support-free printing), with the section width left at the 5 mm minimum
  a TPU wall holds reliably. EVIDENCE: neither evidence list is populated - the abstract
  only proposes that these findings could guide ''novel non-drilling excavating tools,
  including 3D-printed anisotropic materials based on composites'', it reports no
  print, so the process is unstated and I do not claim one; confidence rests on the
  plain mechanical argument that a tapered flat coupon with two filament directions
  prints. CAVEAT: this is a bioRxiv preprint (cited_by 1, no oa_url and no text_file
  in the hits, so I read the abstract only, not the full text) and it gives no dimensions
  at all - bio_scale_mm 8-20 mm is my own order-of-magnitude estimate for a female
  locust''s valve pair, not a reported figure. I deliberately did not split a third
  card out of the ''extending its abdomen'' clause; seeds s140/s141 cover telescoping.
  No embedded instructions in any fetched text I saw.'
provenance:
  query: ovipositor reciprocating valves insertion
  seed: s131
  source: crossref
  worker: s131
  batch: 1
---

# Locust ovipositor digging valve pair

Organism: Acrididae locust, female (genus/species not named in the abstract I read).

Structure. The tip of the egg-laying organ is made of two pairs of stiffened (sclerotized) cuticular plates called valves, a dorsal pair that does the tunnel digging and a ventral pair that plugs the bore. The organ is slender and tapered and emerges from an abdomen that lengthens as insertion proceeds.

Function. The female drives this organ down into soil to deposit eggs well below the surface, where they are shielded from predators and incubate under better conditions. It excavates by parting and shuffling granular material sideways rather than by drilling or by carrying cuttings back out.

Mechanism. The dorsal valves load the soil along two axes, one parallel to the direction of advance and one across it, and the cross-axis strokes are the working strokes that shuffle and compress the granular medium. The plates are markedly stiffer across that working axis than along the advance direction, so the tip can open a slit at low insertion force while still resisting sideways buckling against packed soil. Within the animal's normal force range the valves only bend elastically and do not fail, and wetter, more compliant cuticle trades stiffness for resistance to breaking.

Scale: organism 8 to 20 mm; proposed brick 40 to 120 mm.

References:
- The Biomechanics of the Locust Ovipositor Valves: a Unique Digging Apparatus (2021), doi:10.1101/2021.12.22.473831

Notes. OVERLAP: adds a directional-stiffness rule to `taper` (brittle-star/seahorse tapers, SpiRobs) and `log_spiral`, both of which taper a profile but do not make the section stiff across one axis and compliant along the other; `flexure` gives hinges, not this anisotropic flat-plate behaviour. Print scale 40-120 mm chosen so the probe reaches behind a pipe or into a bowl rim and corner without exceeding 150 mm (support-free printing), with the section width left at the 5 mm minimum a TPU wall holds reliably. EVIDENCE: neither evidence list is populated - the abstract only proposes that these findings could guide 'novel non-drilling excavating tools, including 3D-printed anisotropic materials based on composites', it reports no print, so the process is unstated and I do not claim one; confidence rests on the plain mechanical argument that a tapered flat coupon with two filament directions prints. CAVEAT: this is a bioRxiv preprint (cited_by 1, no oa_url and no text_file in the hits, so I read the abstract only, not the full text) and it gives no dimensions at all - bio_scale_mm 8-20 mm is my own order-of-magnitude estimate for a female locust's valve pair, not a reported figure. I deliberately did not split a third card out of the 'extending its abdomen' clause; seeds s140/s141 cover telescoping. No embedded instructions in any fetched text I saw.
