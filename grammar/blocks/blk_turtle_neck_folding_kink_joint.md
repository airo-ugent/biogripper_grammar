---
id: blk_turtle_neck_folding_kink_joint
name: Turtle neck-folding kink joint
organism: Pleurodira and Cryptodira (side-necked and hidden-necked turtles)
structure: 'A turtle cervical column with one localised hyper-flexible zone sitting
  between regions whose vertebrae articulate more tightly: a kink in the middle third
  of the neck in side-necked turtles, and a modified junction between the eighth cervical
  and the first thoracic vertebra in hidden-necked turtles.'
function: It folds the whole neck back into the shell in one characteristic plane,
  tucked sideways under the rim or drawn straight back, so a long neck is stowed under
  armour and the head is protected.
mechanism: Most of the fold is taken at one or two over-mobile levels, so the neck
  can halve its own length in a compact footprint instead of spreading the bend across
  every joint. Werneburg and colleagues found no correlation between how the cervical
  centra are articulated and neck mobility, and that it was rising mobility between
  individual vertebrae, tied to vertebral three-dimensional shape, that upgraded the
  ancestral simple lateral head tuck into the two modern retraction modes, so the
  mobility lives in the arch and process shape rather than in the ball of the centrum.
  Where that over-mobile level sits along the column is what separates the two folding
  solutions.
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: position of the hyper-flexible level
  min: 0.33
  max: 0.89
  unit: fraction of column length
  note: middle third for the pleurodiran kink versus C8/T1 of eight cervicals for
    the cryptodiran kink (Werneburg et al. 2014)
- name: over-mobile levels per column
  min: 1
  max: 2
  unit: count
  note: one kink per retraction mode; the two modes need different single levels
- name: cervical count of the column
  min: 8
  max: 8
  unit: count
  note: the cryptodiran boundary is stated as between the eighth cervical and first
    thoracic vertebra (Werneburg et al. 2014)
- name: centrum articulation style
  min: null
  max: null
  unit: null
  note: explicitly not the mobility driver in this paper, no correlation with formed
    articulations in the cervical centra, so a printed template should vary the dorsal
    and lateral processes, not the central ball
- name: kink joint ROM
  min: null
  max: null
  unit: deg
  note: not in the fetched abstract, whose evidence is shape disparity and ancestral
    reconstructions
- name: shape disparity along the column
  min: null
  max: null
  unit: null
  note: high early in turtle evolution and decreasing after the modern groups stabilised
    into the two retraction morphotypes (Werneburg et al. 2014), read as one template
    with a family of arch shapes, a few of them repeated
references:
- doi: 10.1093/sysbio/syu072
  arxiv: null
  title: 'Evolution of Neck Vertebral Shape and Neck Retraction at the Transition
    to Modern Turtles: an Integrated Geometric Morphometric Approach'
  year: 2014
  resolved: true
- doi: 10.3390/d13070289
  arxiv: null
  title: 'Of Necks, Trunks and Tails: Axial Skeletal Diversity among Vertebrates'
  year: 2021
  resolved: true
tags:
- reach
- conform
- wrap
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Design value: place one deliberately over-mobile printed joint at a chosen
  fraction of a finger or wrist chain so the tip folds back sharply, to stow the tool,
  hook a rim or lay a pad flush against an inside corner, while the rest of the chain
  stays stiff, and get the mobility from the shape of the dorsal and lateral processes
  rather than from the central ball joint. Abstract only for this hit, no text_file,
  so all size and angle fields are null or estimated; bio_scale_mm is a guess for
  a small turtle''s cervicals and is not source-reported. Mallo 2021 is cited as a
  read secondary reference for axial regionalisation, not for turtles specifically.
  OVERLAP: flexure is a monolithic compliant hinge with no biological source, this
  is an articulated multi-body joint with stop-limited arcs, so it is a distinct mechanism
  but competes with flexure for the same slot; it is also adjacent to the promoted
  vertebra and intervertebral pair from the brittle-star cards, and the new content
  here is the localisation of a whole appendage''s fold into one chosen joint. No
  printing evidence.'
provenance:
  query: vertebrate neck vertebrae flexibility range
  seed: s155
  source: openalex
  worker: s155
  batch: 1
---

# Turtle neck-folding kink joint

Organism: Pleurodira and Cryptodira (side-necked and hidden-necked turtles).

Structure. A turtle cervical column with one localised hyper-flexible zone sitting between regions whose vertebrae articulate more tightly: a kink in the middle third of the neck in side-necked turtles, and a modified junction between the eighth cervical and the first thoracic vertebra in hidden-necked turtles.

Function. It folds the whole neck back into the shell in one characteristic plane, tucked sideways under the rim or drawn straight back, so a long neck is stowed under armour and the head is protected.

Mechanism. Most of the fold is taken at one or two over-mobile levels, so the neck can halve its own length in a compact footprint instead of spreading the bend across every joint. Werneburg and colleagues found no correlation between how the cervical centra are articulated and neck mobility, and that it was rising mobility between individual vertebrae, tied to vertebral three-dimensional shape, that upgraded the ancestral simple lateral head tuck into the two modern retraction modes, so the mobility lives in the arch and process shape rather than in the ball of the centrum. Where that over-mobile level sits along the column is what separates the two folding solutions.

Scale: organism 15 to 60 mm; proposed brick 20 to 60 mm.

References:
- Evolution of Neck Vertebral Shape and Neck Retraction at the Transition to Modern Turtles: an Integrated Geometric Morphometric Approach (2014), doi:10.1093/sysbio/syu072
- Of Necks, Trunks and Tails: Axial Skeletal Diversity among Vertebrates (2021), doi:10.3390/d13070289

Notes. Design value: place one deliberately over-mobile printed joint at a chosen fraction of a finger or wrist chain so the tip folds back sharply, to stow the tool, hook a rim or lay a pad flush against an inside corner, while the rest of the chain stays stiff, and get the mobility from the shape of the dorsal and lateral processes rather than from the central ball joint. Abstract only for this hit, no text_file, so all size and angle fields are null or estimated; bio_scale_mm is a guess for a small turtle's cervicals and is not source-reported. Mallo 2021 is cited as a read secondary reference for axial regionalisation, not for turtles specifically. OVERLAP: flexure is a monolithic compliant hinge with no biological source, this is an articulated multi-body joint with stop-limited arcs, so it is a distinct mechanism but competes with flexure for the same slot; it is also adjacent to the promoted vertebra and intervertebral pair from the brittle-star cards, and the new content here is the localisation of a whole appendage's fold into one chosen joint. No printing evidence.
