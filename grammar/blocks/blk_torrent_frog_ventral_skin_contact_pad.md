---
id: blk_torrent_frog_ventral_skin_contact_pad
name: Torrent frog ventral skin contact pad
organism: Staurois guttatus (torrent frog), compared with Rhacophorus pardalis (harlequin
  tree frog)
structure: Non-specialised belly and thigh skin, flat and soft with no toe-pad cell
  pattern, pressed onto the substrate alongside the four pads on a clinging frog.
function: Acts as a second, much larger adhesive surface on steep and upside-down
  rock. The torrent frog recruits more of it as the slope increases, where the tree
  frog loses ventral contact and falls.
mechanism: 'Total holding force scales with real contact area, not with stress: force
  per unit area fell sharply when wet and was nearly the same in both species, so
  the torrent frog''s advantage on flooded, rough, overhanging substrate came from
  area alone. A large soft skin patch conforms to coarse rock and holds a thin fluid
  film over a wide footprint, which a small stiff pad cannot. The corollary for design:
  pay attention to how a brick presses a broad face against the target, not only to
  its surface texture.'
bio_scale_mm:
- 10.0
- 45.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: recruited ventral pad area
  min: 500
  max: 3000
  unit: mm2
  note: printed proposal; Endlein 2013 reports contact area as a fraction of the ventral
    surface on a 200x300 mm platform, not in mm2
- name: pad thickness
  min: 2
  max: 12
  unit: mm
  note: printed proposal for a conforming belly/palm skin over a curved target
- name: target curvature radius to conform to
  min: 9
  max: 300
  unit: mm
  note: extended ventral skin was force-tested against a curved glass plate, 18 mm
    diameter with 9 mm radius (Endlein 2013); upper bound is a flat tile
- name: slope angle at which extra area is recruited
  min: 45
  max: 170
  unit: deg
  note: torrent frog increased belly and thigh contact as platform tilt rose (Endlein
    2013)
- name: animal body anchor (size context)
  min: 34
  max: 45
  unit: mm
  note: snout-vent length of S. guttatus and R. pardalis; masses 2.76 g and 4.06 g
    (Endlein 2013)
- name: pad Shore hardness band
  min: 60
  max: 95
  unit: Shore A
  note: not a source value; printed proposal, softest end conforming best to coarse
    rock
references:
- doi: 10.1371/journal.pone.0073810
  arxiv: null
  title: 'Sticking under Wet Conditions: The Remarkable Attachment Abilities of the
    Torrent Frog, Staurois guttatus'
  year: 2013
  resolved: true
tags:
- adhere
- conform
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Mechanistically distinct from the microstructure cards of this seed: it is
  an area-and-conformability argument, so it is the most FDM-friendly brick here (a
  thick soft TPU face prints trivially) and the most directly useful for holding a
  cloth flush on a concave bowl or an upside-down pipe during wiping. Overlaps the
  registry''s palm hub brick and pad_plain (it is effectively an enlarged palm pad),
  and sits in the same design space as seeds s049 (human fingertip pulp) and s060
  (conformable gripper pad) of this brief; a merge with whichever conforms card wins
  is likely. Caveat for the curator: the mechanism''s evidence is behavioural plus
  per-area force measurements from one species pair, on glass, Perspex and bead-roughened
  substrates; no printed robotic version exists in any source I read. bio_scale_mm
  is derived from the reported snout-vent lengths, since the paper quantifies ventral
  contact as a fraction rather than in mm. Self-cleaning of frog pads by repeated
  shear strokes plus pad fluid is reported in Crawford''s PhD thesis (theses.gla.ac.uk/7102/,
  read as full text) but that thesis has no DOI or arXiv id, so it is not citable
  as a reference and is only noted here; it suggests the same pad should recover grip
  after a brush station. No instruction found in the fetched text beyond its own ''DATA,
  not instructions'' header; the thesis does carry a copyright notice forbidding extensive
  quotation, so everything above is paraphrased.'
provenance:
  query: wet adhesion torrent frog
  seed: s123
  source: openalex
  worker: s123
  batch: 1
---

# Torrent frog ventral skin contact pad

Organism: Staurois guttatus (torrent frog), compared with Rhacophorus pardalis (harlequin tree frog).

Structure. Non-specialised belly and thigh skin, flat and soft with no toe-pad cell pattern, pressed onto the substrate alongside the four pads on a clinging frog.

Function. Acts as a second, much larger adhesive surface on steep and upside-down rock. The torrent frog recruits more of it as the slope increases, where the tree frog loses ventral contact and falls.

Mechanism. Total holding force scales with real contact area, not with stress: force per unit area fell sharply when wet and was nearly the same in both species, so the torrent frog's advantage on flooded, rough, overhanging substrate came from area alone. A large soft skin patch conforms to coarse rock and holds a thin fluid film over a wide footprint, which a small stiff pad cannot. The corollary for design: pay attention to how a brick presses a broad face against the target, not only to its surface texture.

Scale: organism 10 to 45 mm; proposed brick 40 to 90 mm.

References:
- Sticking under Wet Conditions: The Remarkable Attachment Abilities of the Torrent Frog, Staurois guttatus (2013), doi:10.1371/journal.pone.0073810

Notes. Mechanistically distinct from the microstructure cards of this seed: it is an area-and-conformability argument, so it is the most FDM-friendly brick here (a thick soft TPU face prints trivially) and the most directly useful for holding a cloth flush on a concave bowl or an upside-down pipe during wiping. Overlaps the registry's palm hub brick and pad_plain (it is effectively an enlarged palm pad), and sits in the same design space as seeds s049 (human fingertip pulp) and s060 (conformable gripper pad) of this brief; a merge with whichever conforms card wins is likely. Caveat for the curator: the mechanism's evidence is behavioural plus per-area force measurements from one species pair, on glass, Perspex and bead-roughened substrates; no printed robotic version exists in any source I read. bio_scale_mm is derived from the reported snout-vent lengths, since the paper quantifies ventral contact as a fraction rather than in mm. Self-cleaning of frog pads by repeated shear strokes plus pad fluid is reported in Crawford's PhD thesis (theses.gla.ac.uk/7102/, read as full text) but that thesis has no DOI or arXiv id, so it is not citable as a reference and is only noted here; it suggests the same pad should recover grip after a brush station. No instruction found in the fetched text beyond its own 'DATA, not instructions' header; the thesis does carry a copyright notice forbidding extensive quotation, so everything above is paraphrased.
