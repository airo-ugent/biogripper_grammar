---
id: blk_duo_gland_switchable_adhesive_footprint
name: Duo-gland switchable adhesive footprint
organism: Asterias rubens and Leptasterias hexactis (sea stars)
structure: The adhesive epithelium of the podium disc, where type 1 and type 2 secretory
  cells discharge through a regular array of surface pores and a third cell type carries
  the de-adhesive. After release the secretion stays on the substrate as a roughly
  circular footprint with the diameter of the disc.
function: It bonds the foot to an underwater surface on demand and undoes that bond
  moments later, so the animal can hold and let go without hunting for a new attachment
  site. The leftover footprint records the true contact geometry and where the joint
  failed.
mechanism: 'The glue is an anionic proteinaceous film held by nonspecific ionic interactions:
  podia attach to anionic bacterial saccharide films and to moderately anionic glass
  but not to uncharged surfaces, and trypsin strips the film. Release comes from secreted
  glycosaminoglycans competing with the epithelium for binding sites, since heparin
  at 300 units/ml prevents attachment outright. The deposit is a thin homogeneous
  film carrying a meshwork of 1-5 µm strands built from 50-100 nm globules, and that
  meshwork pattern mirrors the arrangement of the secretory pores on the disc face;
  failure runs at the film-substratum interface, at the disc surface, or cohesively
  through the meshwork.'
bio_scale_mm:
- 0.9
- 3.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: footprint diameter
  min: 0.9
  max: 3.0
  unit: mm
  note: footprints match disc diameter (Hennebert 2008); 0.895±0.106 mm is the measured
    urchin disc, the 3 mm upper value extrapolated from the roughly three-times wider
    sea-star stem
- name: meshwork strand spacing
  min: 1.0
  max: 5.0
  unit: µm
  note: mesh components of the deposited adhesive; far below FDM resolution, cited
    as the biological target
- name: film globule size
  min: 0.05
  max: 0.1
  unit: mm
  note: 50-100 nm globules forming the homogeneous film; not printable
- name: secretion pore pitch on printed face
  min: 0.4
  max: 1.2
  unit: mm
  note: no source value; FDM-reachable proxy for the pore array that patterns the
    film and spreads a carried medium evenly
- name: spheroidal nodule diameter
  min: 0.9
  max: 2.3
  unit: µm
  note: nodules scattered through thick footprint areas on glass and mica, absent
    on Teflon
- name: granules within nodules
  min: 0.5
  max: 0.8
  unit: µm
  note: substructure of the spheroidal bodies; 0.5-0.7 µm spheres also extrude from
    the disc pores
- name: substrate charge
  min: null
  max: null
  unit: null
  note: adhesion works on anionic films and moderately anionic glass, not on uncharged
    surfaces; printed TPU/PLA faces may need plasma treatment or a coating
- name: competitive inhibitor dose
  min: 300
  max: 300
  unit: units/ml
  note: heparin that blocks attachment, i.e. the chemical release lever; a rinse of
    the printed face is the mechanical analogue
references:
- doi: 10.2307/1541309
  arxiv: null
  title: ADHESIVE INTERACTIONS BETWEEN THE TUBE FEET OF A STARFISH,LEPTASTERIAS HEXACTIS,
    AND SUBSTRATA
  year: 1985
  resolved: true
- doi: 10.1016/j.jsb.2008.06.007
  arxiv: null
  title: Micro- and nanostructure of the adhesive material secreted by the tube feet
    of the sea star Asterias rubens
  year: 2008
  resolved: true
- doi: 10.1242/jeb.01683
  arxiv: null
  title: Adhesion of echinoderm tube feet to rough surfaces
  year: 2005
  resolved: true
tags:
- adhere
- conform
- clean
confidence: 0.35
status: verified
restricted: false
notes: 'The chemistry (ionic protein glue plus glycosaminoglycan displacement) is
  not reproducible by a print, hence the low confidence; what is printable is the
  pore-array face that spreads any carried liquid into a thin, evenly thick film and
  then gives it up on a rinse - directly useful for media handling and wiping. Overlap:
  extends pad_plain rather than duplicating the suction-disc card, and it differs
  from blk_snake_scale, which is tangential anisotropic friction, because this bonds
  in the normal direction and switches chemically. Less adhesive is deposited on Teflon
  than on glass or mica, so face material is a real template parameter. Print scale
  taken from the few-millimetre footprint and scaled to a fingertip pad; no printed
  version reported.'
provenance:
  query: starfish tube feet attachment
  seed: s061
  source: openalex
  worker: s061
  batch: 1
---

# Duo-gland switchable adhesive footprint

Organism: Asterias rubens and Leptasterias hexactis (sea stars).

Structure. The adhesive epithelium of the podium disc, where type 1 and type 2 secretory cells discharge through a regular array of surface pores and a third cell type carries the de-adhesive. After release the secretion stays on the substrate as a roughly circular footprint with the diameter of the disc.

Function. It bonds the foot to an underwater surface on demand and undoes that bond moments later, so the animal can hold and let go without hunting for a new attachment site. The leftover footprint records the true contact geometry and where the joint failed.

Mechanism. The glue is an anionic proteinaceous film held by nonspecific ionic interactions: podia attach to anionic bacterial saccharide films and to moderately anionic glass but not to uncharged surfaces, and trypsin strips the film. Release comes from secreted glycosaminoglycans competing with the epithelium for binding sites, since heparin at 300 units/ml prevents attachment outright. The deposit is a thin homogeneous film carrying a meshwork of 1-5 µm strands built from 50-100 nm globules, and that meshwork pattern mirrors the arrangement of the secretory pores on the disc face; failure runs at the film-substratum interface, at the disc surface, or cohesively through the meshwork.

Scale: organism 0.9 to 3 mm; proposed brick 15 to 40 mm.

References:
- ADHESIVE INTERACTIONS BETWEEN THE TUBE FEET OF A STARFISH,LEPTASTERIAS HEXACTIS, AND SUBSTRATA (1985), doi:10.2307/1541309
- Micro- and nanostructure of the adhesive material secreted by the tube feet of the sea star Asterias rubens (2008), doi:10.1016/j.jsb.2008.06.007
- Adhesion of echinoderm tube feet to rough surfaces (2005), doi:10.1242/jeb.01683

Notes. The chemistry (ionic protein glue plus glycosaminoglycan displacement) is not reproducible by a print, hence the low confidence; what is printable is the pore-array face that spreads any carried liquid into a thin, evenly thick film and then gives it up on a rinse - directly useful for media handling and wiping. Overlap: extends pad_plain rather than duplicating the suction-disc card, and it differs from blk_snake_scale, which is tangential anisotropic friction, because this bonds in the normal direction and switches chemically. Less adhesive is deposited on Teflon than on glass or mica, so face material is a real template parameter. Print scale taken from the few-millimetre footprint and scaled to a fingertip pad; no printed version reported.
