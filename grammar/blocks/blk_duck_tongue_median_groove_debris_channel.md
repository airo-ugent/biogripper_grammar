---
id: blk_duck_tongue_median_groove_debris_channel
name: Duck tongue median-groove debris channel
organism: Anas platyrhynchos f. domestica (domestic duck)
structure: A shallow median groove runs down the dorsal body of the tongue and ends,
  caudally, in two symmetrical mucosal elevations with jagged crests - the left and
  right lingual combs - which turn forward and merge into the serrated rostral edge
  of the triangular lingual prominence; the prominence carries two rows of pointed
  conical papillae (8+8 in the first row, 6+6 in the second) whose tips bend backward
  over the flat surface of the tongue root.
function: 'These are the intra-oral transport structures: they move material captured
  at the bill sieve throatward while the water is driven out sideways, and they shuttle
  solid food over the tongue during grazing and pecking.'
mechanism: The raised combs press against the palate and close the sides of the tongue,
  so the groove becomes a walled valley with only two exits - forward past the serrated
  prominence edge and backward to the throat. A reciprocating tongue driven on the
  entoglossum pushes slurry along the valley (the paper describes over- and under-tongue
  transport), and the backward-bent papillae and jagged comb crests rake the solids
  throatward and keep them from washing back out sideways. Mucus from the rostral
  and caudal lingual glands lowers friction on the sliding bed, and because the whole
  valley is soft tissue over a fat cushion it seals against an uneven palate instead
  of bridging, which is what makes the transport directional rather than merely a
  channel.
bio_scale_mm:
- 8.0
- 49.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: channel_length_mm
  min: 49
  max: null
  unit: mm
  note: length of the tongue body with the lingual prominence (apex 8 mm and root
    6 mm reported separately)
- name: channel_width_mm
  min: 8
  max: 18
  unit: mm
  note: width across the lingual prominence (0.8-1.8 cm) and tongue body (17 mm)
- name: valve_papillae_per_row
  min: 12
  max: 16
  unit: papillae
  note: second row 12 and first row 16 on the prominence, split left and right
- name: ridge_rake_angle_deg
  min: 20
  max: 45
  unit: deg
  note: taken from the measured papilla angles on the same organ
- name: comb_crest_pitch_mm
  min: null
  max: null
  unit: mm
  note: not reported; the jagged comb crests are described but not measured. Nearest
    measured pitch on the organ is the 0.9-1.8 mm spacing of the rostral gland openings
- name: skin_thickness_mm
  min: 0.076
  max: 0.229
  unit: mm
  note: keratin layer within orthokeratinised epithelium lining the comb and groove
- name: print_channel_depth_mm
  min: 1.5
  max: 4
  unit: mm
  note: print-side proposal, at least two TPU walls deep so the valley survives jaw
    closure
- name: print_ridge_wall_mm
  min: 0.8
  max: 2
  unit: mm
  note: print-side proposal from the repo TPU min_wall floor
references:
- doi: 10.1007/s00435-016-0302-2
  arxiv: null
  title: 'Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos
    f. domestica, Anatidae): LM and SEM study'
  year: 2016
  resolved: true
tags:
- capture
- clean
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Companion to the two cards above and structurally distinct: this brick conveys
  and retains what a sieve caught instead of sieving it. No existing brick does this
  (pad_pocket is a sensing pocket, route is tendon routing), so treat as a new tip/pad
  variant; overlap with pad_bristle only in that both are arrays on a pad. print_scale_mm
  [20, 45] upscales the biological channel (8-18 mm wide) because the printed ribs
  must stay at or above the 0.8 mm TPU min-wall and the brick must span a fingertip
  pad (8-30 mm) or a finger segment; a monolithic TPU pad with a longitudinal valley,
  two lateral ribs with jagged crests and a backward-raked tooth row at the distal
  end would collect debris drawn in as the jaw closes and bank it in a pocket behind
  the ribs. Printability argument only - no source printed it; the risk is the rib
  overhang, which needs bristles-up orientation like pad_bristle. Doubts: the pumping/flow
  claims rest on the paper''s framing of over- and under-tongue transport, which it
  attributes to Kooloos 1986 and Kooloos et al. 1989; those are in the hit set but
  with empty abstract fields, so I could not cite them under the reference rule and
  the flow mechanism should be re-checked against a comparative-mechanics source.
  All measurements come from eight domestic duck tongues (one breed, six-month-old
  females), so absolute counts are single-species values, and the dry-cleaning use
  case departs from the animal''s wet, mucus-lubricated one: without the lubrication
  the printed valley may stick to fibrous media (cloth, sponge) rather than convey
  debris, so the card is worth a coupon test against a cloth target (M1, M3) before
  promotion. No embedded instructions found beyond the fetcher''s banner line.'
provenance:
  query: duck bill lamellae filter feeding
  seed: s104
  source: openalex
  worker: s104
  batch: 1
---

# Duck tongue median-groove debris channel

Organism: Anas platyrhynchos f. domestica (domestic duck).

Structure. A shallow median groove runs down the dorsal body of the tongue and ends, caudally, in two symmetrical mucosal elevations with jagged crests - the left and right lingual combs - which turn forward and merge into the serrated rostral edge of the triangular lingual prominence; the prominence carries two rows of pointed conical papillae (8+8 in the first row, 6+6 in the second) whose tips bend backward over the flat surface of the tongue root.

Function. These are the intra-oral transport structures: they move material captured at the bill sieve throatward while the water is driven out sideways, and they shuttle solid food over the tongue during grazing and pecking.

Mechanism. The raised combs press against the palate and close the sides of the tongue, so the groove becomes a walled valley with only two exits - forward past the serrated prominence edge and backward to the throat. A reciprocating tongue driven on the entoglossum pushes slurry along the valley (the paper describes over- and under-tongue transport), and the backward-bent papillae and jagged comb crests rake the solids throatward and keep them from washing back out sideways. Mucus from the rostral and caudal lingual glands lowers friction on the sliding bed, and because the whole valley is soft tissue over a fat cushion it seals against an uneven palate instead of bridging, which is what makes the transport directional rather than merely a channel.

Scale: organism 8 to 49 mm; proposed brick 20 to 45 mm.

References:
- Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos f. domestica, Anatidae): LM and SEM study (2016), doi:10.1007/s00435-016-0302-2

Notes. Companion to the two cards above and structurally distinct: this brick conveys and retains what a sieve caught instead of sieving it. No existing brick does this (pad_pocket is a sensing pocket, route is tendon routing), so treat as a new tip/pad variant; overlap with pad_bristle only in that both are arrays on a pad. print_scale_mm [20, 45] upscales the biological channel (8-18 mm wide) because the printed ribs must stay at or above the 0.8 mm TPU min-wall and the brick must span a fingertip pad (8-30 mm) or a finger segment; a monolithic TPU pad with a longitudinal valley, two lateral ribs with jagged crests and a backward-raked tooth row at the distal end would collect debris drawn in as the jaw closes and bank it in a pocket behind the ribs. Printability argument only - no source printed it; the risk is the rib overhang, which needs bristles-up orientation like pad_bristle. Doubts: the pumping/flow claims rest on the paper's framing of over- and under-tongue transport, which it attributes to Kooloos 1986 and Kooloos et al. 1989; those are in the hit set but with empty abstract fields, so I could not cite them under the reference rule and the flow mechanism should be re-checked against a comparative-mechanics source. All measurements come from eight domestic duck tongues (one breed, six-month-old females), so absolute counts are single-species values, and the dry-cleaning use case departs from the animal's wet, mucus-lubricated one: without the lubrication the printed valley may stick to fibrous media (cloth, sponge) rather than convey debris, so the card is worth a coupon test against a cloth target (M1, M3) before promotion. No embedded instructions found beyond the fetcher's banner line.
