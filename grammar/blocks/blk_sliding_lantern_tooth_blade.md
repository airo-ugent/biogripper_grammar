---
id: blk_sliding_lantern_tooth_blade
name: Sliding lantern tooth blade
organism: Scaphechinus mirabilis (sand dollar); lantern teeth of Echinoidea
structure: 'One of five lantern teeth: an elongated trapezoid with a single pointed
  working end (3.98 x 0.97 x 0.38 mm in S. mirabilis), seated in a tooth groove on
  the pyramid and divided into an embedded part and a projection part. The embedded
  part carries the dental ligament and the dental promoter muscle, and the projection
  part runs through the tooth slide, with only its apical end protruding.'
function: The tooth is the lantern's working scraping and crushing edge, worn down
  at its distal end by continuous contact with rock and sediment. In this infaunal
  species it crushes sediment and food particles inside the lantern instead of grazing
  exposed rock.
mechanism: 'The tooth rides in a groove on the pyramid, so it is a constrained sliding
  blade rather than a hinged jaw: ligament and promoter muscle hold and advance it
  while the lantern presses the assembly against the substrate. Its body is 15-20
  stacked calcareous lamellae, so a worn distal tip keeps exposing fresh material.
  A printed version is a replaceable blade cartridge sliding in a printed dovetail,
  preloaded by an elastomer band and pushed clear of the slide by the host finger''s
  own stroke or a pull line.'
bio_scale_mm:
- 0.38
- 3.98
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: blade length
  min: 20
  max: 45
  unit: mm
  note: biological tooth 3.98 mm (Kim 2026), printed at 5-11x so the edge survives
    handling
- name: blade width
  min: 5
  max: 12
  unit: mm
  note: tooth width 0.97 mm at the same scale factor
- name: blade thickness
  min: 1.5
  max: 6
  unit: mm
  note: tooth thickness 0.38 mm; keep the source length:thickness ratio near 10:1
    so the edge stays thin
- name: lamellation count
  min: 15
  max: 20
  unit: layers
  note: tooth is 15-20 calcareous lamellae (Kim 2026); print as alternating stiff/soft
    layers or shell/infill bands
- name: embedment fraction
  min: null
  max: null
  unit: fraction of blade length
  note: source splits the tooth into embedded and projection parts (basal and apical)
    but gives no ratio
- name: protrusion stroke
  min: 5
  max: 20
  unit: mm
  note: design value; only the apical projection part works in the source
- name: blade angle to worked surface
  min: 0
  max: 90
  unit: deg
  note: clypeasteroid teeth lie parallel to the substrate and crush; regular echinoids
    protrude the lantern and scrape (Kim 2026)
- name: slide clearance
  min: 0.1
  max: 0.4
  unit: mm
  note: design value for FDM practice, not from a source; teeth run in pyramid grooves
    in the biology
references:
- doi: 10.3390/ani16172733
  arxiv: null
  title: 'Micromorphology of the Aristotle’s Lantern in the Sand Dollar, Scaphechinus
    mirabilis (Echinoidea: Echinolampadacea): Insights from Scanning Electron Microscopy
    and Three-Dimensional X-Ray Microscopy'
  year: 2026
  resolved: true
tags:
- scrape
- wipe
- clean
confidence: 0.75
status: verified
restricted: false
notes: New tip brick; the registry has no scraping tip (pad_plain, pad_bristle, pad_scales,
  tip_bistable only), so this is not a duplicate and it fills the batch requirement
  of at least one scraping-and-wiping card. print_scale_mm [20,45] chosen by scaling
  the 3.98 mm tooth 5-11x so the cutting edge is thicker than one extrusion width;
  no source in this hit set printed any lantern part, so both evidence lists are empty
  and confidence rests on the plain mechanical argument (a blade in a slot prints
  trivially in PETG or TPU). Self-sharpening by differential wear is my inference
  from the worn distal end plus the 15-20 lamellae, not a claim of the paper. Related
  to pad_scales in spirit (directional surface work) but mechanically different; a
  natural pairing with the protrusible lantern card below, whose five sectors would
  each carry one of these cartridges.
provenance:
  query: sea urchin Aristotle's lantern grasping
  seed: s070
  source: s2
  worker: s070
  batch: 1
---

# Sliding lantern tooth blade

Organism: Scaphechinus mirabilis (sand dollar); lantern teeth of Echinoidea.

Structure. One of five lantern teeth: an elongated trapezoid with a single pointed working end (3.98 x 0.97 x 0.38 mm in S. mirabilis), seated in a tooth groove on the pyramid and divided into an embedded part and a projection part. The embedded part carries the dental ligament and the dental promoter muscle, and the projection part runs through the tooth slide, with only its apical end protruding.

Function. The tooth is the lantern's working scraping and crushing edge, worn down at its distal end by continuous contact with rock and sediment. In this infaunal species it crushes sediment and food particles inside the lantern instead of grazing exposed rock.

Mechanism. The tooth rides in a groove on the pyramid, so it is a constrained sliding blade rather than a hinged jaw: ligament and promoter muscle hold and advance it while the lantern presses the assembly against the substrate. Its body is 15-20 stacked calcareous lamellae, so a worn distal tip keeps exposing fresh material. A printed version is a replaceable blade cartridge sliding in a printed dovetail, preloaded by an elastomer band and pushed clear of the slide by the host finger's own stroke or a pull line.

Scale: organism 0.38 to 3.98 mm; proposed brick 20 to 45 mm.

References:
- Micromorphology of the Aristotle’s Lantern in the Sand Dollar, Scaphechinus mirabilis (Echinoidea: Echinolampadacea): Insights from Scanning Electron Microscopy and Three-Dimensional X-Ray Microscopy (2026), doi:10.3390/ani16172733

Notes. New tip brick; the registry has no scraping tip (pad_plain, pad_bristle, pad_scales, tip_bistable only), so this is not a duplicate and it fills the batch requirement of at least one scraping-and-wiping card. print_scale_mm [20,45] chosen by scaling the 3.98 mm tooth 5-11x so the cutting edge is thicker than one extrusion width; no source in this hit set printed any lantern part, so both evidence lists are empty and confidence rests on the plain mechanical argument (a blade in a slot prints trivially in PETG or TPU). Self-sharpening by differential wear is my inference from the worn distal end plus the 15-20 lamellae, not a claim of the paper. Related to pad_scales in spirit (directional surface work) but mechanically different; a natural pairing with the protrusible lantern card below, whose five sectors would each carry one of these cartridges.
