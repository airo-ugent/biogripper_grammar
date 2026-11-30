---
id: blk_beetle_mushroom_shaped_fibrillar_pad
name: Beetle mushroom-shaped fibrillar pad
organism: Chrysomelidae (leaf beetles), male tarsal adhesive hairs
structure: Hexagonally packed elastomer pillars about 0.1 mm tall, each tipped by
  a thin lateral contact plate roughly 0.05 mm across, the plates covering about 43-48%
  of the apparent area and carried on a compliant backing film 0.3-0.9 mm thick. The
  backside of the same cast element is a smooth control.
function: Lets a beetle attach and run on smooth vertical and inverted surfaces with
  almost no preload and detach cleanly with no residue. Its artificial analogue is
  the working reference design for reversible glue-free pick-and-place attachment.
mechanism: The flared tip removes the edge stress concentration of a flat punch, so
  contact stress is nearly uniform and on pull-off a crack nucleates under the middle
  of the plate and must propagate outward while the perimeter is still in contact
  (mode II failure), which multiplies the work of detachment. Intermolecular van der
  Waals attraction supplies most of the force; a suction component appears only at
  fast retraction and is worth at most about 10 per cent, so the pad still works in
  reduced pressure. Against a rough counterface the pillar field keeps load shared
  across asperity summits, so it stays adhesive over a wide band of topography where
  a flat pad of the same polymer is already dead - up to about 40 times the smooth
  pull-off, and there is a material-specific critical roughness above which neither
  texture adheres.
bio_scale_mm:
- 0.1
- 2.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Two-part polyvinylsiloxane (PVS) mushroom array cast into a holed template by Gottlieb
  binder and tested as 2 mm discs (moulded replication, not filament printing), Kasem
  & Varenberg 2013
- PVS mushroom microstructure discs 2 mm in diameter and 1 mm high, structured side
  of a cast tape, tested on glass (moulded, not printed), Heepe et al. 2010
actuation:
- passive
- host_jaw
parameters:
- name: pillar_height
  min: 0.1
  max: 0.1
  unit: mm
  note: as-built master; a printed TPU surrogate would need ~1-3 mm, well above the
    source value
- name: contact_plate_diameter
  min: 0.05
  max: 0.05
  unit: mm
  note: pillar diameter is not reported, so the flare ratio cannot be computed from
    these sources
- name: contact_plate_area_density
  min: 43
  max: 48
  unit: '%'
  note: 'apparent-area coverage: 43% (Heepe 2010), 48% (Kasem 2013)'
- name: backing_film_thickness
  min: 0.3
  max: 0.9
  unit: mm
  note: 0.3 mm cast tape vs 900 um support film; thicker backing softens the pad
- name: pad_youngs_modulus
  min: 3
  max: 3
  unit: MPa
  note: PVS bulk; structuring the surface was found to shift the visco-elastic response
- name: normal_preload
  min: 60
  max: 90
  unit: mN
  note: on a 2 mm disc (about 29 kPa nominal); flat-on-flat pull-off reported as preload-insensitive
- name: separation_velocity
  min: 0.01
  max: 0.8
  unit: mm/s
  note: 10 um/s for a single element, up to 800 um/s for arrays; the suction share
    grows with velocity
- name: counterface_roughness_Ra
  min: 0.193
  max: 4.363
  unit: um
  note: adhesion tolerates this whole band but Ra alone does not predict it; use the
    integrative asperity parameter Ri
references:
- doi: 10.1098/rsif.2010.0420
  arxiv: null
  title: Suction component in adhesion of mushroom-shaped microstructure
  year: 2010
  resolved: true
- doi: 10.1098/rsif.2013.0620
  arxiv: null
  title: Effect of counterface roughness on adhesion of mushroom-shaped microstructure
  year: 2013
  resolved: true
- doi: 10.3762/bjnano.5.103
  arxiv: null
  title: Direct observation of microcavitation in underwater adhesion of mushroom-shaped
    adhesive microstructure
  year: 2014
  resolved: true
tags:
- adhere
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'Flagship card of the seed; the library has no adhesion brick yet, so this
  is a new tip-family texture rather than a duplicate. It is a structured variant
  of pad_plain (same footprint, same mounting) and shares a pillar field with pad_bristle
  but the pillars are adhesive elements, not grooming bristles. print_scale_mm: no
  source gives a brick size, so I chose a fingertip-pad footprint comparable to the
  existing tip bricks (pad_plain, pad_scales); the sources'' own functional units
  were 2 mm test discs, and the largest robotic versions cited in Kasem & Varenberg
  2013 are an adhesive-tape pad on a 120 g climbing robot and a person-scale mount
  on a glass ceiling - a 20-40 mm pad simply holds many 2 mm patches. Confidence is
  deliberately low: ~100 um mushroom tips are below FDM feature resolution (overhanging
  flared plate, ~200-400 um practical minimum), and the van der Waals share does not
  scale up, so an FDM print reproduces the conformability and crack-trapping geometry
  at 1-3 mm pitch, not gecko-grade tack; a moulded insert printed as a master and
  cast in silicone is the faithful route. bio_scale_mm is the artificial analogue''s
  element height to test-patch diameter, because none of the papers I read dimensions
  the beetle''s tarsal hair field itself; the organism attribution (male chrysomelid
  tarsal hairs) is stated in the two read full texts. The original MSAMS fabrication
  and underwater papers (10.1098/rsif.2006.0164, 10.1098/rsif.2007.1171, 10.1098/rsif.2007.1201,
  10.1098/rsif.2007.0222) appear only as reference-list entries inside fetched full
  texts, so I did not read them and excluded them as references.'
provenance:
  query: mushroom-shaped microstructures adhesion
  seed: s127
  source: openalex
  worker: s127
  batch: 1
---

# Beetle mushroom-shaped fibrillar pad

Organism: Chrysomelidae (leaf beetles), male tarsal adhesive hairs.

Structure. Hexagonally packed elastomer pillars about 0.1 mm tall, each tipped by a thin lateral contact plate roughly 0.05 mm across, the plates covering about 43-48% of the apparent area and carried on a compliant backing film 0.3-0.9 mm thick. The backside of the same cast element is a smooth control.

Function. Lets a beetle attach and run on smooth vertical and inverted surfaces with almost no preload and detach cleanly with no residue. Its artificial analogue is the working reference design for reversible glue-free pick-and-place attachment.

Mechanism. The flared tip removes the edge stress concentration of a flat punch, so contact stress is nearly uniform and on pull-off a crack nucleates under the middle of the plate and must propagate outward while the perimeter is still in contact (mode II failure), which multiplies the work of detachment. Intermolecular van der Waals attraction supplies most of the force; a suction component appears only at fast retraction and is worth at most about 10 per cent, so the pad still works in reduced pressure. Against a rough counterface the pillar field keeps load shared across asperity summits, so it stays adhesive over a wide band of topography where a flat pad of the same polymer is already dead - up to about 40 times the smooth pull-off, and there is a material-specific critical roughness above which neither texture adheres.

Scale: organism 0.1 to 2 mm; proposed brick 20 to 40 mm.

Other print evidence (not FDM):
- Two-part polyvinylsiloxane (PVS) mushroom array cast into a holed template by Gottlieb binder and tested as 2 mm discs (moulded replication, not filament printing), Kasem & Varenberg 2013
- PVS mushroom microstructure discs 2 mm in diameter and 1 mm high, structured side of a cast tape, tested on glass (moulded, not printed), Heepe et al. 2010

References:
- Suction component in adhesion of mushroom-shaped microstructure (2010), doi:10.1098/rsif.2010.0420
- Effect of counterface roughness on adhesion of mushroom-shaped microstructure (2013), doi:10.1098/rsif.2013.0620
- Direct observation of microcavitation in underwater adhesion of mushroom-shaped adhesive microstructure (2014), doi:10.3762/bjnano.5.103

Notes. Flagship card of the seed; the library has no adhesion brick yet, so this is a new tip-family texture rather than a duplicate. It is a structured variant of pad_plain (same footprint, same mounting) and shares a pillar field with pad_bristle but the pillars are adhesive elements, not grooming bristles. print_scale_mm: no source gives a brick size, so I chose a fingertip-pad footprint comparable to the existing tip bricks (pad_plain, pad_scales); the sources' own functional units were 2 mm test discs, and the largest robotic versions cited in Kasem & Varenberg 2013 are an adhesive-tape pad on a 120 g climbing robot and a person-scale mount on a glass ceiling - a 20-40 mm pad simply holds many 2 mm patches. Confidence is deliberately low: ~100 um mushroom tips are below FDM feature resolution (overhanging flared plate, ~200-400 um practical minimum), and the van der Waals share does not scale up, so an FDM print reproduces the conformability and crack-trapping geometry at 1-3 mm pitch, not gecko-grade tack; a moulded insert printed as a master and cast in silicone is the faithful route. bio_scale_mm is the artificial analogue's element height to test-patch diameter, because none of the papers I read dimensions the beetle's tarsal hair field itself; the organism attribution (male chrysomelid tarsal hairs) is stated in the two read full texts. The original MSAMS fabrication and underwater papers (10.1098/rsif.2006.0164, 10.1098/rsif.2007.1171, 10.1098/rsif.2007.1201, 10.1098/rsif.2007.0222) appear only as reference-list entries inside fetched full texts, so I did not read them and excluded them as references.
