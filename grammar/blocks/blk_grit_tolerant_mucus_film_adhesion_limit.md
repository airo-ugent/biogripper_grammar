---
id: blk_grit_tolerant_mucus_film_adhesion_limit
name: Grit-tolerant mucus-film adhesion limit
organism: Cornu aspersum (garden snail), foot sole and its mucus layer
structure: 'Terrestrial gastropods crawl monaxically by direct pedal waves: smooth-muscle
  contractions send a series of waves along the ventral foot and those waves act through
  a thin mucus layer the sole itself secretes. The animals were run over substrates
  of graded abrasive particle size and at different orientations.'
function: 'It is the failure-mode half of the fluid-film brick: the same sole that
  sticks and propels on smooth or fine-textured surfaces slows sharply as the grit
  gets coarser, which bounds where a mucus-analogue wiping pad is allowed to be used.'
mechanism: 'Pembury Smith & Ruxton 2021 found substrate texture and substrate orientation
  dominate crawling speed while body size and the presence of a conspecific trail
  do not, and speed fell in clear inverse proportion to abrasive particle size on
  sandpaper. The authors attribute this to substrate attributes interfering with mucus
  adhesion or with mucus production - once the asperities drain the film, the wave
  can no longer build the squeeze-film pressure that card 1 depends on. For a printed
  pad the rule is: keep the interstitial film thicker than the substrate asperities,
  or bridge them with a finer secondary texture, and expect fluid-film adhesion to
  fail on coarse grit whatever the shore hardness.'
bio_scale_mm:
- 15.0
- 40.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: substrate asperity (grit) size still adhered to
  min: 0.1
  max: 2
  unit: mm
  note: graded sandpaper; the abstract gives no grit numbers, so this is the printable
    test span I propose (scout estimate)
- name: interstitial film thickness
  min: 0.1
  max: 2
  unit: mm
  note: must exceed the asperity height to stay continuous (scout inference from the
    film-drainage hypothesis)
- name: surface inclination
  min: 0
  max: 180
  unit: deg
  note: substrate orientation strongly affected speed (Pembury Smith & Ruxton 2021);
    inclines also load the film
- name: 'duty: fraction of pad loaded in the high-friction phase'
  min: 0.5
  max: 1
  unit: '-'
  note: continuous-adhesion gaits keep most of the sole adhered at once (Liu 2026);
    sizing is mine
references:
- doi: 10.1111/jzo.12865
  arxiv: null
  title: How fast is a snail’s pace? The influences of size and substrate on gastropod
    speed of locomotion
  year: 2021
  resolved: true
- doi: 10.1126/sciadv.aea2598
  arxiv: null
  title: Bioinspired milliscale near-boundary undulatory motion for fluid transport
    and adhesive locomotion
  year: 2026
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_mucus_channel_fluid_reservoir_pad already puts a fluid-supplying
  reservoir in the pad, and the pad_plain family supplies compliant TPU pads; this
  card is not a new texture but the sizing and rejection rule for those bricks (film
  thicker than asperities, else the mechanism is gone), plus a printed test matrix
  on graded grit. Honest weakness: it is a correlation study on one species and the
  film-drainage explanation is the authors'' own hypothesis, not a measured film thickness;
  the incline result is reported as an effect on speed without a threshold angle.
  bio_scale_mm [15, 40] is my estimate of a Cornu aspersum footprint - the abstract
  reports no dimensions. Nothing was printed in any source here, so no print evidence.'
provenance:
  query: snail foot adhesive locomotion pedal waves
  seed: b038
  source: s2
  worker: b038
  batch: 3
---

# Grit-tolerant mucus-film adhesion limit

Organism: Cornu aspersum (garden snail), foot sole and its mucus layer.

Structure. Terrestrial gastropods crawl monaxically by direct pedal waves: smooth-muscle contractions send a series of waves along the ventral foot and those waves act through a thin mucus layer the sole itself secretes. The animals were run over substrates of graded abrasive particle size and at different orientations.

Function. It is the failure-mode half of the fluid-film brick: the same sole that sticks and propels on smooth or fine-textured surfaces slows sharply as the grit gets coarser, which bounds where a mucus-analogue wiping pad is allowed to be used.

Mechanism. Pembury Smith & Ruxton 2021 found substrate texture and substrate orientation dominate crawling speed while body size and the presence of a conspecific trail do not, and speed fell in clear inverse proportion to abrasive particle size on sandpaper. The authors attribute this to substrate attributes interfering with mucus adhesion or with mucus production - once the asperities drain the film, the wave can no longer build the squeeze-film pressure that card 1 depends on. For a printed pad the rule is: keep the interstitial film thicker than the substrate asperities, or bridge them with a finer secondary texture, and expect fluid-film adhesion to fail on coarse grit whatever the shore hardness.

Scale: organism 15 to 40 mm; proposed brick 40 to 80 mm.

References:
- How fast is a snail’s pace? The influences of size and substrate on gastropod speed of locomotion (2021), doi:10.1111/jzo.12865
- Bioinspired milliscale near-boundary undulatory motion for fluid transport and adhesive locomotion (2026), doi:10.1126/sciadv.aea2598

Notes. Overlap: blk_mucus_channel_fluid_reservoir_pad already puts a fluid-supplying reservoir in the pad, and the pad_plain family supplies compliant TPU pads; this card is not a new texture but the sizing and rejection rule for those bricks (film thicker than asperities, else the mechanism is gone), plus a printed test matrix on graded grit. Honest weakness: it is a correlation study on one species and the film-drainage explanation is the authors' own hypothesis, not a measured film thickness; the incline result is reported as an effect on speed without a threshold angle. bio_scale_mm [15, 40] is my estimate of a Cornu aspersum footprint - the abstract reports no dimensions. Nothing was printed in any source here, so no print evidence.
