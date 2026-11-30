---
id: blk_elongated_hexagonal_wet_drainage_pockets
name: Elongated hexagonal wet drainage pockets
organism: Tree frog toe pad epidermis; elongated and arch-shaped polygonal micropillar
  arrays built from it
structure: 'The polygonal pockets of the pad are not isotropic: they are drawn out
  and aligned along the digit axis, about 10 um across, with the deeper interconnected
  channel running fore-aft so the closing contact always drains along a defined path.'
function: 'It gives high shear resistance along the climbing and braking direction
  while squeezing water out ahead of the pad, so grip survives a flooded surface.
  The frog''s own friction is direction-dependent: single-toe tests slid the substrate
  toward the body.'
mechanism: Squeeze-film pressure develops longitudinally across each pocket with its
  peak at the pocket centre, and the magnitude rises with land area density and with
  shallower channels or thinner initial liquid film. Isolated pockets keep that pressure
  and carry load; interconnected channels vent it and lower the load capacity while
  draining faster, so the amount of interconnect sets the trade between wiping water
  away and holding grip. Because the drainage path depends on whether an edge or a
  corner leads, elongated and arch-shaped outlines out-perform plain hexagons in wet
  friction, and a second smaller stud tier restores contact where the counterface
  roughness is coarser than the pattern.
bio_scale_mm:
- 0.008
- 0.012
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Frog-toe-pad-inspired tread models built by 3D printing (filament vs resin not stated),
  three hierarchical variants with studded hexagonal patterns compared against a production
  tyre tread in wet friction and water squeeze-out, the double-layered studded hexagonal
  pattern best, Banik and Tan 2020
actuation:
- passive
- host_jaw
parameters:
- name: pocket long axis
  min: 1.0
  max: 4.0
  unit: mm
  note: bio pockets are about 0.010 mm and roughly equiaxed; the elongated variants
    that beat plain hexagons in wet friction are the model for a printed pocket stretched
    along the wipe stroke
- name: pocket aspect ratio
  min: 1.0
  max: 3.0
  unit: dimensionless
  note: 1.0 is the biological hexagon; above about 2 the land starts to behave as
    a stripe and loses contact splitting
- name: pocket pitch across stroke
  min: 0.5
  max: 2.0
  unit: mm
  note: transverse repeat; sets how many subcontacts share the stroke
- name: channel depth
  min: 0.3
  max: 1.5
  unit: mm
  note: shallower raised squeeze pressure (Su 2021) but less water cleared per stroke;
    the deepest practical value is where the pad stops bottoming out
- name: land area fraction
  min: 0.6
  max: 0.9
  unit: dimensionless
  note: increasing area density increased the squeeze-film pressure magnitude in the
    elastohydrodynamic model (Su 2021)
- name: channel interconnect fraction
  min: 0
  max: 0.5
  unit: '%'
  note: share of channels opened into a continuous network. Fully isolated pockets
    gave the highest squeeze pressure; interconnected channels ran lower pressure
    and cut load capacity, though they also cut the total mass flow rate squeezed
    out. Isolated for maximum hold, some interconnect where the target isflooded
- name: stud tiers
  min: 1
  max: 2
  unit: count
  note: a second, finer studded level on top of the pockets gave the best wet traction
    of three printed hierarchical models (Banik and Tan 2020); make the second tier
    about 0.3-0.5 of the first in pitch
- name: stroke angle to pocket axis
  min: 0
  max: 90
  unit: deg
  note: edge-leading and corner-leading sliding drained at different efficiency, so
    the wipe stroke direction relative to the pocket alignment is a tunable, not an
    accident
references:
- doi: 10.1108/ilt-07-2021-0247/v3/decision1
  arxiv: null
  title: Decision letter for "Numerical investigation of squeeze film lubrication
    on bioinspired hexagonal patterned surface"
  year: 2021
  resolved: true
- doi: 10.1002/admi.202000987
  arxiv: null
  title: Dynamic Friction Performance of Hierarchical Biomimetic Surface Pattern Inspired
    by Frog Toe-Pad
  year: 2020
  resolved: true
- doi: 10.1116/6.0000747
  arxiv: '2103.03090'
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction.
  year: 2021
  resolved: true
- doi: 10.1098/rsif.2006.0135
  arxiv: null
  title: 'Wet but not slippery: boundary friction in tree frog adhesive toe pads'
  year: 2006
  resolved: true
tags:
- adhere
- wipe
- conform
- capture
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'Highest printability of the seed: the mechanism is squeeze-film drainage plus
  directional outline, which is scale-independent and was already demonstrated on
  printed tread blocks tested wet, and a 1-4 mm pocket prints cleanly in TPU. bio_scale_mm
  is again the about 10 um pocket repeat, the only pad dimension the sources report;
  print_scale_mm is my proposal for an elongated wipe-stroke tread 25 x 60 mm rather
  than a source value. Overlap: pad_scales (blk_snake_scale, snake ventral scales)
  is the library''s existing anisotropic-friction tip, and this card overlaps it in
  function but not in mechanism - pocket squeeze-film drainage on a lubricated face
  versus dry micro-asperity ratchet - so the useful thing it adds is the wet case,
  the interconnect parameter and one printed (process unstated) reference. Overlaps
  card 1 as the directional rather than isotropic form of the same pattern; promoting
  both as variants of one hexagonal-pocket template with aspect ratio and interconnect
  as free parameters is probably cleaner. Doubt: the numerical squeeze-film source
  reached me only as a publisher decision-letter DOI with the article abstract attached,
  so resolve the underlying Industrial Lubrication and Tribology paper before publishing;
  and the elongated and arch-shaped pillar results are cited inside Shi 2021''s introduction
  rather than measured by me in a paper I read in full.'
provenance:
  query: tree frog toe pad hexagonal friction
  seed: s055
  source: s2
  worker: s055
  batch: 1
---

# Elongated hexagonal wet drainage pockets

Organism: Tree frog toe pad epidermis; elongated and arch-shaped polygonal micropillar arrays built from it.

Structure. The polygonal pockets of the pad are not isotropic: they are drawn out and aligned along the digit axis, about 10 um across, with the deeper interconnected channel running fore-aft so the closing contact always drains along a defined path.

Function. It gives high shear resistance along the climbing and braking direction while squeezing water out ahead of the pad, so grip survives a flooded surface. The frog's own friction is direction-dependent: single-toe tests slid the substrate toward the body.

Mechanism. Squeeze-film pressure develops longitudinally across each pocket with its peak at the pocket centre, and the magnitude rises with land area density and with shallower channels or thinner initial liquid film. Isolated pockets keep that pressure and carry load; interconnected channels vent it and lower the load capacity while draining faster, so the amount of interconnect sets the trade between wiping water away and holding grip. Because the drainage path depends on whether an edge or a corner leads, elongated and arch-shaped outlines out-perform plain hexagons in wet friction, and a second smaller stud tier restores contact where the counterface roughness is coarser than the pattern.

Scale: organism 0.008 to 0.012 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Frog-toe-pad-inspired tread models built by 3D printing (filament vs resin not stated), three hierarchical variants with studded hexagonal patterns compared against a production tyre tread in wet friction and water squeeze-out, the double-layered studded hexagonal pattern best, Banik and Tan 2020

References:
- Decision letter for "Numerical investigation of squeeze film lubrication on bioinspired hexagonal patterned surface" (2021), doi:10.1108/ilt-07-2021-0247/v3/decision1
- Dynamic Friction Performance of Hierarchical Biomimetic Surface Pattern Inspired by Frog Toe-Pad (2020), doi:10.1002/admi.202000987
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction. (2021), doi:10.1116/6.0000747
- Wet but not slippery: boundary friction in tree frog adhesive toe pads (2006), doi:10.1098/rsif.2006.0135

Notes. Highest printability of the seed: the mechanism is squeeze-film drainage plus directional outline, which is scale-independent and was already demonstrated on printed tread blocks tested wet, and a 1-4 mm pocket prints cleanly in TPU. bio_scale_mm is again the about 10 um pocket repeat, the only pad dimension the sources report; print_scale_mm is my proposal for an elongated wipe-stroke tread 25 x 60 mm rather than a source value. Overlap: pad_scales (blk_snake_scale, snake ventral scales) is the library's existing anisotropic-friction tip, and this card overlaps it in function but not in mechanism - pocket squeeze-film drainage on a lubricated face versus dry micro-asperity ratchet - so the useful thing it adds is the wet case, the interconnect parameter and one printed (process unstated) reference. Overlaps card 1 as the directional rather than isotropic form of the same pattern; promoting both as variants of one hexagonal-pocket template with aspect ratio and interconnect as free parameters is probably cleaner. Doubt: the numerical squeeze-film source reached me only as a publisher decision-letter DOI with the article abstract attached, so resolve the underlying Industrial Lubrication and Tribology paper before publishing; and the elongated and arch-shaped pillar results are cited inside Shi 2021's introduction rather than measured by me in a paper I read in full.
