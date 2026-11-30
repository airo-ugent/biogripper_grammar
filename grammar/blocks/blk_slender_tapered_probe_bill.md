---
id: blk_slender_tapered_probe_bill
name: Slender tapered probe bill
organism: Convergent in Apterygidae (kiwi), Scolopacidae (sandpipers, snipes, godwits,
  woodcocks) and Threskiornithidae (ibises, spoonbills)
structure: An elongated, narrow, high-aspect-ratio bill built on two thin bone tubes,
  the premaxilla above and the dentary below, carrying the mechanoreceptor clusters
  only in the bill-tip organ at the distal end. The three families are only distantly
  related, the paleognathous kiwi separated from the neognathous shorebirds and ibises
  by a deep phylogenetic divide.
function: It places the sensitive tip down a crevice, burrow or interstitial space
  in mud to reach invertebrates and small vertebrates buried beneath the substrate,
  or sweeps it laterally through the water column as spoonbills and aquatic ibises
  do. Detection works at some distance from the prey, so the animal neither has to
  see the item nor touch it directly.
mechanism: 'Geometry does the reaching: a long narrow tapered beam transmits an axial
  push into an opening far smaller than the animal''s head, while the loaded sensing
  zone stays confined to the tip and the shaft proximal to it is uninstrumented structure.
  That the same solution arose independently in three unrelated families is read by
  the source as the result of similar ecological selective pressures, which makes
  the slender-stiff-shaft-with-distal-tip-organ layout a strong prior for a corner-reaching
  brick.'
bio_scale_mm:
- 3.0
- 14.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: printed probe length
  min: 60
  max: 120
  unit: mm
  note: proposed reach for entering an inside corner or a gap, from the batch-02 task
    set; the supplied text gives no whole-bill length
- name: tip width
  min: 3
  max: 8
  unit: mm
  note: proposed; sets the narrowest gap the probe can enter
- name: sensing zone length
  min: 3
  max: 14
  unit: mm
  note: 'source: the bill-tip organ region actually sampled by the study'
- name: aspect ratio
  min: 15
  max: 40
  unit: ratio
  note: derived from the two proposed printed ranges; the source calls the bills elongated
    and narrow but reports no ratio
- name: taper half-angle
  min: 2
  max: 8
  unit: deg
  note: proposed; no taper angle appears in the supplied text
- name: whole bill length
  min: null
  max: null
  unit: mm
  note: not in the supplied text - only the 14 mm distal trimmings are stated
- name: axial buckling margin
  min: null
  max: null
  unit: N
  note: untested here; the main print risk of a 3-8 mm wide, 60-120 mm long element
    is elastic buckling under insertion load
references:
- doi: 10.1371/journal.pone.0080036
  arxiv: null
  title: 'The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions
    of the Brain: Comparisons with Shorebirds'
  year: 2013
  resolved: true
tags:
- reach
- wipe
- clean
confidence: 0.4
status: verified
restricted: false
notes: Overlaps blk_crevice_wedging_tapered_probe_tip (bricks.json:1227, earthworm
  crevice wedging - a wedging tip with no distal sensing zone) more than it overlaps
  brick taper (bricks.json family 'chain', brittle-star/seahorse and SpiRobs tapers),
  because taper is a flexible articulated chain whereas this card is a stiff slender
  beam with a loaded tip; also overlaps blk_antagonistic_pre_curved_tube_probe (bricks.json:484),
  which is a steered continuum and this card has no steering. Value here is zoological
  grounding for the class gap 'animals that probe crevices and narrow holes - probing
  bills' (brief-02.md:296 and the Scope list), plus the three-family convergence argument,
  which is the strongest single claim the seed supports. The biological half of the
  mechanism text is the source's; the beam-load reading and every printed number are
  mine. No printed or robotic version in the source, so empty evidence lists. Related
  seeds c014, c015 and c024 cover bird-bill probing and may return the same geometry;
  the curator may merge.
provenance:
  query: kiwi bill probing tip
  seed: c016
  source: crossref
  worker: c016
  batch: 2
---

# Slender tapered probe bill

Organism: Convergent in Apterygidae (kiwi), Scolopacidae (sandpipers, snipes, godwits, woodcocks) and Threskiornithidae (ibises, spoonbills).

Structure. An elongated, narrow, high-aspect-ratio bill built on two thin bone tubes, the premaxilla above and the dentary below, carrying the mechanoreceptor clusters only in the bill-tip organ at the distal end. The three families are only distantly related, the paleognathous kiwi separated from the neognathous shorebirds and ibises by a deep phylogenetic divide.

Function. It places the sensitive tip down a crevice, burrow or interstitial space in mud to reach invertebrates and small vertebrates buried beneath the substrate, or sweeps it laterally through the water column as spoonbills and aquatic ibises do. Detection works at some distance from the prey, so the animal neither has to see the item nor touch it directly.

Mechanism. Geometry does the reaching: a long narrow tapered beam transmits an axial push into an opening far smaller than the animal's head, while the loaded sensing zone stays confined to the tip and the shaft proximal to it is uninstrumented structure. That the same solution arose independently in three unrelated families is read by the source as the result of similar ecological selective pressures, which makes the slender-stiff-shaft-with-distal-tip-organ layout a strong prior for a corner-reaching brick.

Scale: organism 3 to 14 mm; proposed brick 60 to 120 mm.

References:
- The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions of the Brain: Comparisons with Shorebirds (2013), doi:10.1371/journal.pone.0080036

Notes. Overlaps blk_crevice_wedging_tapered_probe_tip (bricks.json:1227, earthworm crevice wedging - a wedging tip with no distal sensing zone) more than it overlaps brick taper (bricks.json family 'chain', brittle-star/seahorse and SpiRobs tapers), because taper is a flexible articulated chain whereas this card is a stiff slender beam with a loaded tip; also overlaps blk_antagonistic_pre_curved_tube_probe (bricks.json:484), which is a steered continuum and this card has no steering. Value here is zoological grounding for the class gap 'animals that probe crevices and narrow holes - probing bills' (brief-02.md:296 and the Scope list), plus the three-family convergence argument, which is the strongest single claim the seed supports. The biological half of the mechanism text is the source's; the beam-load reading and every printed number are mine. No printed or robotic version in the source, so empty evidence lists. Related seeds c014, c015 and c024 cover bird-bill probing and may return the same geometry; the curator may merge.
