---
id: blk_locust_self_honing_scissor_mandible_pair
name: Locust self-honing scissor mandible pair
organism: Schistocerca gregaria (desert locust)
structure: Two digger-shovel-shaped mandibles made of purely polymeric cuticle, each
  carrying a discrete zinc-enriched band along its cutting edge, mapped by dual-energy
  X-ray tomography. The two Zn bands lie on opposing faces so that the edges shear
  past one another during feeding.
function: Cuts soft, sheet-like food rather than hard bulk material. The mutual shearing
  sharpens the mouthparts as the animal feeds, so the tool does not have to be manufactured
  sharp and stays that way through a feeding bout.
mechanism: 'Each closing stroke makes a loaded sliding contact between the two hardened
  edge bands, which is the geometry of scissors or hedging shears: material is shaved
  off the bevel that faces its partner and the intersection line of the two bevels
  stays keen. Stiffening zinc only in a narrow band puts the hard material exactly
  where contact occurs and leaves the body tough and light.'
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hardened_band_width
  min: 0.3
  max: 2.0
  unit: mm
  note: width of the wear-resistant band at the edge; biology localises it, a printed
    brick localises it by insert or by a second extrusion
- name: shear_engagement_angle
  min: 20
  max: 60
  unit: deg
  note: angle between the two honing faces; too small and they wipe, too large and
    they jam
- name: shear_clearance
  min: 0.05
  max: 0.4
  unit: mm
  note: gap needed so the faces touch under load but do not rub when unloaded; FDM
    tolerance is the limiting accuracy
- name: blade_length
  min: 15
  max: 60
  unit: mm
  note: per blade; the pair must be printed as matched left/right parts
- name: blade_thickness
  min: 1.5
  max: 4.0
  unit: mm
  note: enough stiffness to hold contact pressure while permitting a small deflection
    that keeps the faces in contact
- name: stroke_count_before_resharpening
  min: 50
  max: 2000
  unit: cycles
  note: 'design target, not a source value: honing only works if the edge blunts between
    strokes'
references:
- doi: 10.1098/rsfs.2023.0069
  arxiv: null
  title: Desert locusts (Schistocerca gregaria) feed with self-sharpening, scissor-like
    mandibles
  year: 2024
  resolved: true
- doi: 10.1006/zjls.1997.0146
  arxiv: null
  title: Manganese and zinc in the ovipositors and mandibles of hymenopterous insects
  year: 1998
  resolved: true
tags:
- scrape
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'The honing principle transfers even though we cannot print zinc-doped cuticle;
  the printed analogue of the hardened band is a metal-filled or hard-PETG edge insert,
  which no source here demonstrates. bio_scale_mm inferred for adult locust mandibles
  - neither fetched text gives a length. Requires two matched parts (one per jaw),
  so unlike the other cards it is a paired brick, not a single one; the host gripper
  jaw motion supplies the shear, hence host_jaw. Risk: compliant TPU blades deflect
  more than the clearance, losing face contact; stiffer PETG keeps contact but blunts
  the wear asymmetry. Overlap: none with the promoted library; complements card 1
  (differential wear needs no partner blade, this one does).'
provenance:
  query: insect mandible cutting edge wear
  seed: s076
  source: openalex
  worker: s076
  batch: 1
---

# Locust self-honing scissor mandible pair

Organism: Schistocerca gregaria (desert locust).

Structure. Two digger-shovel-shaped mandibles made of purely polymeric cuticle, each carrying a discrete zinc-enriched band along its cutting edge, mapped by dual-energy X-ray tomography. The two Zn bands lie on opposing faces so that the edges shear past one another during feeding.

Function. Cuts soft, sheet-like food rather than hard bulk material. The mutual shearing sharpens the mouthparts as the animal feeds, so the tool does not have to be manufactured sharp and stays that way through a feeding bout.

Mechanism. Each closing stroke makes a loaded sliding contact between the two hardened edge bands, which is the geometry of scissors or hedging shears: material is shaved off the bevel that faces its partner and the intersection line of the two bevels stays keen. Stiffening zinc only in a narrow band puts the hard material exactly where contact occurs and leaves the body tough and light.

Scale: organism 2 to 5 mm; proposed brick 15 to 35 mm.

References:
- Desert locusts (Schistocerca gregaria) feed with self-sharpening, scissor-like mandibles (2024), doi:10.1098/rsfs.2023.0069
- Manganese and zinc in the ovipositors and mandibles of hymenopterous insects (1998), doi:10.1006/zjls.1997.0146

Notes. The honing principle transfers even though we cannot print zinc-doped cuticle; the printed analogue of the hardened band is a metal-filled or hard-PETG edge insert, which no source here demonstrates. bio_scale_mm inferred for adult locust mandibles - neither fetched text gives a length. Requires two matched parts (one per jaw), so unlike the other cards it is a paired brick, not a single one; the host gripper jaw motion supplies the shear, hence host_jaw. Risk: compliant TPU blades deflect more than the clearance, losing face contact; stiffer PETG keeps contact but blunts the wear asymmetry. Overlap: none with the promoted library; complements card 1 (differential wear needs no partner blade, this one does).
