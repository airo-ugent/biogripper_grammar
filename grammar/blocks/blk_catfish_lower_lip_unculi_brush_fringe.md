---
id: blk_catfish_lower_lip_unculi_brush_fringe
name: Catfish lower-lip unculi brush fringe
organism: Loricariidae (suckermouth armoured catfishes), enlarged lower lip with papillae
  carrying keratinous unicellular epidermal brushes known as unculi
structure: The lower lip is hypertrophied into a soft pad whose papillae each carry
  a brush of fine keratinised unicellular filaments. It surrounds and leads the tooth
  rows and forms the rim of the ventral oral disc, and it develops alongside the first
  bicuspid teeth in larvae.
function: Adds a brushing and wiping fringe around the scraping edge that grips the
  substrate, sweeps the loosened film inward and helps seal the sucker, reaching into
  pits and scratches that the tooth row only bridges.
mechanism: The filaments are fine and compliant, so they bend flat onto the surface
  and read its micro relief while the stiffer teeth span it. Being mounted on a soft
  lip the whole fringe can press into a depression and recover its shape after each
  stroke. The action is passive, the working stroke is the sliding of the mouth over
  the substrate rather than movement of individual filaments.
bio_scale_mm:
- 4.0
- 30.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: fringe_length_mm
  min: 20
  max: 50
  unit: mm
  note: proposed span of the fringe strip along the lip rim
- name: filament_height_mm
  min: 1
  max: 6
  unit: mm
  note: proposed, scaled up orders of magnitude from unicellular filaments
- name: filament_diameter_mm
  min: 0.3
  max: 1
  unit: mm
  note: proposed, near the FDM floor for TPU
- name: filament_pitch_mm
  min: 0.8
  max: 3
  unit: mm
  note: proposed spacing
- name: lip_pad_thickness_mm
  min: 1.5
  max: 5
  unit: mm
  note: proposed compliant substrate carrying the fringe
- name: rake_deg
  min: 0
  max: 40
  unit: deg
  note: proposed lean of the filaments toward the scrape direction
- name: papillae_rows
  min: 1
  max: 4
  unit: count
  note: proposed number of fringe rows across the lip pad
references:
- doi: 10.1002/jmor.10547
  arxiv: null
  title: Morphology and development of teeth and epidermal brushes in loricariid catfishes
  year: 2007
  resolved: true
- doi: 10.1002/jez.656
  arxiv: null
  title: 'Suckermouth armored catfish resolve the paradox of simultaneous respiration
    and suction attachment: a kinematic study of Pterygoplichthys disjunctivus'
  year: 2010
  resolved: true
- doi: 10.1098/rsos.220713
  arxiv: null
  title: Evolutionary integration and modularity in the diversity of the suckermouth
    armoured catfishes
  year: 2022
  resolved: true
tags:
- brush
- wipe
- scrape
- clean
- conform
confidence: 0.75
status: parked
restricted: false
notes: 'Mechanically it wipes and brushes the substrate with a passive fringe of compliant
  filaments that follows micro relief ahead of and around a stiffer scraping edge;
  it does not remove hard deposits, which the tooth rows do, and it does not sweep
  actively, since no muscle in the filaments and no return stroke is described. Measured
  values: the 2007 source reports an enlarged lower lip carrying papillae with keratinous
  unicellular epidermal brushes or unculi, curved usually asymmetrically bicuspid
  teeth, teeth and probably unculi assisting in scraping food off substrates, and
  the first unculi 2 days after first exogenous feeding; the 2010 source reports lateral
  inflow furrows in the lip disc whose openings are controlled by the maxillary barbels;
  the 2022 source reports a ventral oral disc used both in feeding and to adhere to
  objects. No filament length, diameter, spacing, stiffness or contact force is reported
  anywhere in these sources. Scale honesty: unculi are single cell keratin structures
  of micrometre order, so a printed filament of 0.3 to 1 mm is a gross scale up, this
  is an analogy of a bristle fringe and not a reproduction of the unculus, and I report
  it as a weak copy with a usable fringe geometry. bio_scale_mm 4 to 30 is my estimate
  for the lower lip pad as an operating unit; print_scale_mm 20 to 50 chosen to sit
  as a fringe on the front rim of an existing pad brick, pad_bristle at length 8 to
  30 mm, bristle height 2 to 8 mm and bristle diameter 0.6 to 1.2 mm. Overlap: heavy
  with pad_bristle, whose cat tongue cavo papillae comb, tapered rooted hair bristle
  array, anchor drop printed hairline pile and z lift drawn upright printed hair already
  cover the same idea, and some with pad_scales in that both are directional surface
  filaments; its added value is a second organism and the point that the fringe lives
  on a soft pad that also seals. Both evidence lists are empty, neither source printed
  anything.'
provenance:
  query: suckermouth catfish teeth scraping
  seed: a01
  source: openalex
  worker: a01
  batch: 5
---

# Catfish lower-lip unculi brush fringe

Organism: Loricariidae (suckermouth armoured catfishes), enlarged lower lip with papillae carrying keratinous unicellular epidermal brushes known as unculi.

Structure. The lower lip is hypertrophied into a soft pad whose papillae each carry a brush of fine keratinised unicellular filaments. It surrounds and leads the tooth rows and forms the rim of the ventral oral disc, and it develops alongside the first bicuspid teeth in larvae.

Function. Adds a brushing and wiping fringe around the scraping edge that grips the substrate, sweeps the loosened film inward and helps seal the sucker, reaching into pits and scratches that the tooth row only bridges.

Mechanism. The filaments are fine and compliant, so they bend flat onto the surface and read its micro relief while the stiffer teeth span it. Being mounted on a soft lip the whole fringe can press into a depression and recover its shape after each stroke. The action is passive, the working stroke is the sliding of the mouth over the substrate rather than movement of individual filaments.

Scale: organism 4 to 30 mm; proposed brick 20 to 50 mm.

References:
- Morphology and development of teeth and epidermal brushes in loricariid catfishes (2007), doi:10.1002/jmor.10547
- Suckermouth armored catfish resolve the paradox of simultaneous respiration and suction attachment: a kinematic study of Pterygoplichthys disjunctivus (2010), doi:10.1002/jez.656
- Evolutionary integration and modularity in the diversity of the suckermouth armoured catfishes (2022), doi:10.1098/rsos.220713

Notes. Mechanically it wipes and brushes the substrate with a passive fringe of compliant filaments that follows micro relief ahead of and around a stiffer scraping edge; it does not remove hard deposits, which the tooth rows do, and it does not sweep actively, since no muscle in the filaments and no return stroke is described. Measured values: the 2007 source reports an enlarged lower lip carrying papillae with keratinous unicellular epidermal brushes or unculi, curved usually asymmetrically bicuspid teeth, teeth and probably unculi assisting in scraping food off substrates, and the first unculi 2 days after first exogenous feeding; the 2010 source reports lateral inflow furrows in the lip disc whose openings are controlled by the maxillary barbels; the 2022 source reports a ventral oral disc used both in feeding and to adhere to objects. No filament length, diameter, spacing, stiffness or contact force is reported anywhere in these sources. Scale honesty: unculi are single cell keratin structures of micrometre order, so a printed filament of 0.3 to 1 mm is a gross scale up, this is an analogy of a bristle fringe and not a reproduction of the unculus, and I report it as a weak copy with a usable fringe geometry. bio_scale_mm 4 to 30 is my estimate for the lower lip pad as an operating unit; print_scale_mm 20 to 50 chosen to sit as a fringe on the front rim of an existing pad brick, pad_bristle at length 8 to 30 mm, bristle height 2 to 8 mm and bristle diameter 0.6 to 1.2 mm. Overlap: heavy with pad_bristle, whose cat tongue cavo papillae comb, tapered rooted hair bristle array, anchor drop printed hairline pile and z lift drawn upright printed hair already cover the same idea, and some with pad_scales in that both are directional surface filaments; its added value is a second organism and the point that the fringe lives on a soft pad that also seals. Both evidence lists are empty, neither source printed anything.
