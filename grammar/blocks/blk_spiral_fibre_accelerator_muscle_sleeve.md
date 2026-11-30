---
id: blk_spiral_fibre_accelerator_muscle_sleeve
name: Spiral-fibre accelerator muscle sleeve
organism: Chamaeleo (chameleonids)
structure: A thick cylindrical sphincter muscle enveloping the tongue bone, whose
  fibres run in near-transverse planes but curve into spiral-shaped arcs from the
  outer to the inner boundary, packed closely enough for high power density.
function: 'It is the primary actuator of the strike: contracting radially, it builds
  intramuscular pressure and elongates along the bone, launching the tongue and then
  serving as the sliding mass that runs off the tip.'
mechanism: Volume-conserving radial shortening raises intramuscular pressure; a negative
  pressure gradient from base to tip drives elongation and forward acceleration (van
  Leeuwen 1997). The spiral arc geometry keeps strain and work output uniform in every
  cross-section and suppresses the torsional motion that would otherwise waste energy
  during the fast extension. A model built on those requirements plus mechanical stability
  reproduces the observed curved fibre shapes and predicts that shrinking the inner
  radius toward the tip raises the normal stress on the bone.
bio_scale_mm:
- 10.3
- 49.3
print_scale_mm:
- 30.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- tendon
- passive
parameters:
- name: fibre_plane_deviation
  min: null
  max: null
  unit: deg
  note: fibres lie in transverse planes with 'small deviations' forming spiral arcs;
    the arc angle is not numerically reported - sweep 0-45 deg
- name: sleeve_inner_outer_radius_ratio
  min: null
  max: null
  unit: '-'
  note: model predicts normal stress rises as the inner radius shrinks toward the
    tip; taper this ratio along the sleeve
- name: active_sleeve_fraction
  min: 63
  max: null
  unit: '% of sleeve length'
  note: posterior 63% is the sphincter-like projecting region; the anterior part fires
    only after launch
- name: extension_phase
  min: 83
  max: 185
  unit: ms
  note: duration of longitudinal extension with lateral constriction before it runs
    off the mandrel
- name: peak_acceleration
  min: 286
  max: 2590
  unit: m/s2
  note: Anderson 2016, large to small species (29-264 g)
- name: peak_mass_specific_power
  min: 1410
  max: 14040
  unit: W/kg
  note: Anderson 2016 Table 1; vertebrate muscle alone is credited with ~1,121 W/kg
    max
- name: torsional_waste
  min: null
  max: null
  unit: '-'
  note: 'design target: extension without significant torsion - a printed sleeve needs
    counter-handed helical pairs to cancel torque'
- name: wall_thickness
  min: null
  max: null
  unit: mm
  note: not reported; set by the pressurised-sleeve burst limit of the chosen filament
references:
- doi: 10.1098/rstb.1997.0039
  arxiv: null
  title: Why the chameleon has spiral–shaped muscle fibres in its tongue
  year: 1997
  resolved: true
- doi: 10.1242/jeb.168.1.23
  arxiv: null
  title: 'The Mechanism of Tongue Projection in Chameleons: II. Role of Shape Change
    in a Muscular Hydrostat'
  year: 1992
  resolved: true
- doi: 10.1038/srep18625
  arxiv: null
  title: 'Off like a shot: scaling of ballistic tongue projection reveals extremely
    high performance in small chameleons'
  year: 2016
  resolved: true
- doi: 10.1098/rspa.2016.0030
  arxiv: null
  title: The elastic secrets of the chameleon tongue
  year: 2016
  resolved: true
tags:
- reach
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Print scale 30-100 mm is a finger-length contractile sleeve (ID ~10-25 mm)
  that could be driven by the host jaw''s own pneumatic/hydraulic supply. The brick
  is the pressurised helical-wound tube that lengthens instead of bulking, i.e. a
  fluidic-analogue of the accelerator muscle; FDM can do this with continuous-filament
  helical inlay in a TPU matrix, but reproducing the bidirectional spiral arcs with
  uniform strain is the hard part, hence 0.55. Overlap: partial with brick ''log_spiral''
  (blk_log_spiral, octopus/trunk muscular hydrostat, SpiRobs) - same hydrostat principle,
  but that brick bends under tendon pull while this one translates along a mandrel
  under internal pressure, so it belongs on the reach chain, not the segment chain.
  Also relates to ''route'' (tendon) only insofar as the tendon-driven variant needs
  an inextensible inner liner. Doubt: van Leeuwen''s fibre geometry comes from a model
  plus histology, no print or robot is cited anywhere in this hit set.'
provenance:
  query: chameleon tongue projection
  seed: s139
  source: openalex
  worker: s139
  batch: 1
---

# Spiral-fibre accelerator muscle sleeve

Organism: Chamaeleo (chameleonids).

Structure. A thick cylindrical sphincter muscle enveloping the tongue bone, whose fibres run in near-transverse planes but curve into spiral-shaped arcs from the outer to the inner boundary, packed closely enough for high power density.

Function. It is the primary actuator of the strike: contracting radially, it builds intramuscular pressure and elongates along the bone, launching the tongue and then serving as the sliding mass that runs off the tip.

Mechanism. Volume-conserving radial shortening raises intramuscular pressure; a negative pressure gradient from base to tip drives elongation and forward acceleration (van Leeuwen 1997). The spiral arc geometry keeps strain and work output uniform in every cross-section and suppresses the torsional motion that would otherwise waste energy during the fast extension. A model built on those requirements plus mechanical stability reproduces the observed curved fibre shapes and predicts that shrinking the inner radius toward the tip raises the normal stress on the bone.

Scale: organism 10.3 to 49.3 mm; proposed brick 30 to 100 mm.

References:
- Why the chameleon has spiral–shaped muscle fibres in its tongue (1997), doi:10.1098/rstb.1997.0039
- The Mechanism of Tongue Projection in Chameleons: II. Role of Shape Change in a Muscular Hydrostat (1992), doi:10.1242/jeb.168.1.23
- Off like a shot: scaling of ballistic tongue projection reveals extremely high performance in small chameleons (2016), doi:10.1038/srep18625
- The elastic secrets of the chameleon tongue (2016), doi:10.1098/rspa.2016.0030

Notes. Print scale 30-100 mm is a finger-length contractile sleeve (ID ~10-25 mm) that could be driven by the host jaw's own pneumatic/hydraulic supply. The brick is the pressurised helical-wound tube that lengthens instead of bulking, i.e. a fluidic-analogue of the accelerator muscle; FDM can do this with continuous-filament helical inlay in a TPU matrix, but reproducing the bidirectional spiral arcs with uniform strain is the hard part, hence 0.55. Overlap: partial with brick 'log_spiral' (blk_log_spiral, octopus/trunk muscular hydrostat, SpiRobs) - same hydrostat principle, but that brick bends under tendon pull while this one translates along a mandrel under internal pressure, so it belongs on the reach chain, not the segment chain. Also relates to 'route' (tendon) only insofar as the tendon-driven variant needs an inextensible inner liner. Doubt: van Leeuwen's fibre geometry comes from a model plus histology, no print or robot is cited anywhere in this hit set.
