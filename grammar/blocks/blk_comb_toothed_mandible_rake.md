---
id: blk_comb_toothed_mandible_rake
name: Comb-toothed mandible rake
organism: Vulcanolepas verenae (vent stalked barnacle), Cirripedia trophi
structure: A tridentoid mandible in which the second and third teeth are comb-shaped
  plates, each carrying more than 30 sharp spines along a cutting edge that occupies
  about half the whole mandible length, with a circular inferior angle built from
  a series of large sharp spines. Beside it the maxillule has a straight cutting edge
  fringed with dense simple setae and the labrum carries a single row of small sharp
  teeth.
function: Strips and rakes particulate matter and cropped bacterial filaments off
  the cirral setae and moves the collected material into the mouth; the setal fringe
  of the maxillule keeps the comb from clogging.
mechanism: 'A rigid row of fine teeth acts as a combined rake and sieve: fluid passes
  between the teeth while material snagged on the bristles upstream is dragged off,
  consolidated and delivered forward. Because the toothed edge takes up half the element,
  the structure is mostly comb rather than gripping mass, so it works by contact geometry
  and not by force. The dense setal fringe behaves as a wiper that clears the comb
  between strokes.'
bio_scale_mm:
- 0.3
- 0.6
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- tendon
parameters:
- name: spines_per_cutting_edge
  min: 30
  max: 45
  unit: count
  note: Reported as more than 30 sharp spines on the cutting edge of each of the second
    and third mandibular teeth; the upper value is my extrapolation
- name: cutting_edge_fraction_of_element
  min: 0.5
  max: 0.5
  unit: ratio
  note: Each of the two combed cutting edges occupies about half the mandible's total
    length
- name: mandible_length_bio
  min: 0.3
  max: 0.6
  unit: mm
  note: Not stated in the text; read off the 500 um scale bar on the mandible, maxilla
    and maxillule figures. Order-of-magnitude only
- name: printed_comb_length
  min: 30
  max: 60
  unit: mm
  note: Proposal; a fingertip-width rake edge
- name: printed_tooth_pitch
  min: 0.8
  max: 2
  unit: mm
  note: Proposal; gives 20-60 teeth across the comb, matching the biological tooth
    count at print scale
- name: printed_tooth_depth
  min: 1
  max: 3
  unit: mm
  note: Proposal; pitch to depth near 1:1.5 keeps teeth standing up in TPU and sharp
    in PETG
- name: printed_backplate_thickness
  min: 1.5
  max: 3
  unit: mm
  note: Proposal; the toothed edge is a thin plate, which is what makes it printable
    as one part
- name: wiper_fringe_density
  min: null
  max: null
  unit: per mm
  note: Source says dense simple type setae with no count - needs a printed coupon
    sweep
references:
- doi: 10.1007/s12526-020-01144-x
  arxiv: null
  title: A new deep-sea hot vent stalked barnacle from the Mariana Trough with notes
    on the feeding ecology of Vulcanolepas
  year: 2021
  resolved: true
tags:
- scrape
- brush
- capture
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'Overlaps pad_bristle and the scraping and wiping organs class more than the
  capture class; its role in this seed is the delivery half of the chain, the element
  that strips what a net or felt has caught and moves it clear of the working surface,
  which is exactly where a cleaning gripper clogs. Highest confidence of the four
  because a 30-60 mm comb with 0.8-2 mm teeth is a single printed part in PETG or
  TPU and the mechanism is pure geometry. bio_scale_mm is estimated from figure scale
  bars rather than reported in the text, which is the main reason not to promote it
  without a second source. Caveat: this card rests on a species description whose
  arthropod characters are given in um-scale figure panels, so the tooth counts are
  reliable and the tooth spacing is not.'
provenance:
  query: barnacle cirri feeding net
  seed: s103
  source: s2
  worker: s103
  batch: 1
---

# Comb-toothed mandible rake

Organism: Vulcanolepas verenae (vent stalked barnacle), Cirripedia trophi.

Structure. A tridentoid mandible in which the second and third teeth are comb-shaped plates, each carrying more than 30 sharp spines along a cutting edge that occupies about half the whole mandible length, with a circular inferior angle built from a series of large sharp spines. Beside it the maxillule has a straight cutting edge fringed with dense simple setae and the labrum carries a single row of small sharp teeth.

Function. Strips and rakes particulate matter and cropped bacterial filaments off the cirral setae and moves the collected material into the mouth; the setal fringe of the maxillule keeps the comb from clogging.

Mechanism. A rigid row of fine teeth acts as a combined rake and sieve: fluid passes between the teeth while material snagged on the bristles upstream is dragged off, consolidated and delivered forward. Because the toothed edge takes up half the element, the structure is mostly comb rather than gripping mass, so it works by contact geometry and not by force. The dense setal fringe behaves as a wiper that clears the comb between strokes.

Scale: organism 0.3 to 0.6 mm; proposed brick 30 to 60 mm.

References:
- A new deep-sea hot vent stalked barnacle from the Mariana Trough with notes on the feeding ecology of Vulcanolepas (2021), doi:10.1007/s12526-020-01144-x

Notes. Overlaps pad_bristle and the scraping and wiping organs class more than the capture class; its role in this seed is the delivery half of the chain, the element that strips what a net or felt has caught and moves it clear of the working surface, which is exactly where a cleaning gripper clogs. Highest confidence of the four because a 30-60 mm comb with 0.8-2 mm teeth is a single printed part in PETG or TPU and the mechanism is pure geometry. bio_scale_mm is estimated from figure scale bars rather than reported in the text, which is the main reason not to promote it without a second source. Caveat: this card rests on a species description whose arthropod characters are given in um-scale figure panels, so the tooth counts are reliable and the tooth spacing is not.
