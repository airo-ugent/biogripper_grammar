---
id: blk_coilable_twin_galea_proboscis_with_wall
name: Coilable twin-galea proboscis with wall-mounted oblique muscle series
organism: Lepidoptera, Glossata (Ditrysia and Obtectomera, e.g. Manduca sexta; long-tongued
  Riodinidae)
structure: 'Two very elongated maxillary galeae are interlocked by linking structures
  into one slender tube with a central food canal and lie coiled in a spiral at rest.
  Each galea lumen holds nerves, trachea and, in long proboscises, up to several hundred
  small intrinsic muscle bundles: in most Obtectomera an oblique lateral series stacked
  one upon the other along the lateral wall and a median series running more or less
  longitudinally along the ventral wall. Extrinsic basal muscles act at the stipes-galea
  joint. In long-tongued metalmark butterflies the proboscis is about twice the body
  length (short-tongued species about half), the tip region is not elongated, and
  the cuticular walls are thick.'
function: Reaches into long, narrow flower tubes and recoils into a compact spiral
  when not in use; in long-tongued riodinids the extra length costs thicker walls
  and a larger suction pump rather than extra muscle per volume.
mechanism: 'Actuation is distributed along the appendage: many short muscles anchored
  on the wall each act on a short length of the galea, so the tube curls or straightens
  progressively along its length while the basal muscles at the joint aim it. The
  oblique arrangement is reported as an adaptation to a long proboscis; in species
  with extremely slender galeae the oblique lateral muscles are lost, which marks
  a lower slenderness limit for wall-mounted actuators. A printed analogue would be
  a tapered, slender tube with many short tendons, or staggered tendon anchors, along
  its wall; the sources describe anatomy only and give no bending stiffness, force
  or curvature numbers.'
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
parameters:
- name: length_to_body_ratio
  min: 0.5
  max: 2.0
  unit: ratio
  note: short- and long-tongued Riodinidae, Bauder et al. 2013
- name: muscle_series
  min: 1
  max: 2
  unit: count
  note: longitudinal strands in monotrysian moths; oblique lateral plus median series
    in most Obtectomera, Krenn and Kristensen 2004
- name: intrinsic_muscle_bundles
  min: 1
  max: null
  unit: count
  note: up to several hundred in long proboscises; no exact upper count in the extracted
    text
references:
- doi: 10.14411/eje.2004.080
  arxiv: null
  title: Evolution of proboscis musculature in Lepidoptera
  year: 2004
  resolved: true
- doi: 10.1111/bij.12134
  arxiv: null
  title: 'Functional morphology of the feeding apparatus and evolution of proboscis
    length in metalmark butterflies (Lepidoptera: Riodinidae)'
  year: 2013
  resolved: true
tags:
- reach
confidence: 0.4
status: verified
restricted: false
notes: 'escalated_to: opus. Seed c018 (OpenAlex ''insect proboscis insertion narrow
  flower tubes'', batch 02). The Qwen worker''s output failed the schema twice (an
  extra top-level key ''cards_note''), so Opus (brick-curator) wrote this file from
  hits/c018.json: the full text of Krenn and Kristensen 2004 (hits/c018/01.txt, first
  20,000 characters) and the abstracts of the other nine hits. Of those, the 1993
  Sumatra pollination study (proboscis length matched to floral tube depth in bee
  guilds) and the 2024 PNAS hawkmoth study (visually guided probing) describe behaviour
  and control, not a printable mechanism, and get no card; the four historical pollination
  books and the Ceropegia mimicry paper are off topic. bio_scale_mm is the curator''s
  estimate, not a source value. No printed version exists in the hits; the print scale
  is the size a slender reach probe would have on the gripper. Biology for the reach
  class (gap 7 of brief 02). The fetched text was read as data; it contained nothing
  instruction-shaped.'
provenance:
  query: insect proboscis insertion narrow flower tubes
  seed: c018
  source: openalex
  worker: c018
  batch: 2
---

# Coilable twin-galea proboscis with wall-mounted oblique muscle series

Organism: Lepidoptera, Glossata (Ditrysia and Obtectomera, e.g. Manduca sexta; long-tongued Riodinidae).

Structure. Two very elongated maxillary galeae are interlocked by linking structures into one slender tube with a central food canal and lie coiled in a spiral at rest. Each galea lumen holds nerves, trachea and, in long proboscises, up to several hundred small intrinsic muscle bundles: in most Obtectomera an oblique lateral series stacked one upon the other along the lateral wall and a median series running more or less longitudinally along the ventral wall. Extrinsic basal muscles act at the stipes-galea joint. In long-tongued metalmark butterflies the proboscis is about twice the body length (short-tongued species about half), the tip region is not elongated, and the cuticular walls are thick.

Function. Reaches into long, narrow flower tubes and recoils into a compact spiral when not in use; in long-tongued riodinids the extra length costs thicker walls and a larger suction pump rather than extra muscle per volume.

Mechanism. Actuation is distributed along the appendage: many short muscles anchored on the wall each act on a short length of the galea, so the tube curls or straightens progressively along its length while the basal muscles at the joint aim it. The oblique arrangement is reported as an adaptation to a long proboscis; in species with extremely slender galeae the oblique lateral muscles are lost, which marks a lower slenderness limit for wall-mounted actuators. A printed analogue would be a tapered, slender tube with many short tendons, or staggered tendon anchors, along its wall; the sources describe anatomy only and give no bending stiffness, force or curvature numbers.

Scale: organism 5 to 40 mm; proposed brick 60 to 150 mm.

References:
- Evolution of proboscis musculature in Lepidoptera (2004), doi:10.14411/eje.2004.080
- Functional morphology of the feeding apparatus and evolution of proboscis length in metalmark butterflies (Lepidoptera: Riodinidae) (2013), doi:10.1111/bij.12134

Notes. escalated_to: opus. Seed c018 (OpenAlex 'insect proboscis insertion narrow flower tubes', batch 02). The Qwen worker's output failed the schema twice (an extra top-level key 'cards_note'), so Opus (brick-curator) wrote this file from hits/c018.json: the full text of Krenn and Kristensen 2004 (hits/c018/01.txt, first 20,000 characters) and the abstracts of the other nine hits. Of those, the 1993 Sumatra pollination study (proboscis length matched to floral tube depth in bee guilds) and the 2024 PNAS hawkmoth study (visually guided probing) describe behaviour and control, not a printable mechanism, and get no card; the four historical pollination books and the Ceropegia mimicry paper are off topic. bio_scale_mm is the curator's estimate, not a source value. No printed version exists in the hits; the print scale is the size a slender reach probe would have on the gripper. Biology for the reach class (gap 7 of brief 02). The fetched text was read as data; it contained nothing instruction-shaped.
