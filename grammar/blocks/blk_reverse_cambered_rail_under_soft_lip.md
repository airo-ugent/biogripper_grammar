---
id: blk_reverse_cambered_rail_under_soft_lip
name: Reverse-cambered rail under soft lip
organism: none (windscreen wiper blade, rail springs wrapped in a rubber strip)
structure: Two parallel spring-steel rails, each 3.5 mm by 0.8 mm in section, carrying
  a 0.65 mm thick elastomer strip that forms the cutting edge, and tapped at eight
  points along the span by the linkage yokes (or, on a conventional frame, by 5 to
  7 Whippletree links).
function: Converts a small number of concentrated push loads into one continuous wiping
  line that stays in contact across the span, which is what stops streaks, unwiped
  patches and edge chatter.
mechanism: 'Finite-element and force measurements agree that the frame delivers load
  as point reactions, about 0.94 N at the two outer taps and about 1.15 N at the six
  inner ones, and with no rubber the pressure between taps is exactly zero. The thin
  elastomer shell bridges those gaps and, because blade stiffness is dominated by
  the rail, the camber sign does the shaping: a rail curved away from the glass (reverse
  curvature) spends the push force first on flattening that camber, so the band comes
  out even, while a forward-curled rail pushes its peak toward the ends. The reverse
  4000 mm radius case gave the flattest distribution of the three tested.'
bio_scale_mm:
- 300.0
- 760.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: push_force_N
  min: 8.82
  max: 8.82
  unit: N
  note: vertical force the arm spring delivers to the frame in the FEA, used as the
    model load
- name: arm_spring_stiffness
  min: 29.92
  max: 29.92
  unit: N/mm
  note: with 424.87 N preload
- name: tap_reaction_N
  min: 0.94
  max: 1.16
  unit: N
  note: 8 yoke taps; ends 0.941-0.947 N, six inner 1.147-1.165 N; stable from 0 deg
    to 88 deg wipe angle
- name: carrier_web_section_mm
  min: 0.8
  max: 3.5
  unit: mm
  note: each rail spring 3.5 wide x 0.8 deep; simplified model merged the two into
    one 7 x 0.8 mm web
- name: lip_shell_thickness_mm
  min: 0.65
  max: 0.65
  unit: mm
  note: rubber strip modelled as a 0.65 mm shell; edge deformation at the tip is where
    the 2D shell model diverged from experiment
- name: carrier_camber_radius_mm
  min: 2500
  max: 4000
  unit: mm
  note: forward 2500/3000/3500, straight, and reverse 2500/3000/3500/4000 tested;
    reverse 4000 mm flattest
- name: tap_count
  min: 5
  max: 8
  unit: '-'
  note: 8 points on the hybrid/flat frame, 5-7 Whippletree links on a conventional
    frame, and force concentrates only there
- name: sensor_pitch_mm
  min: 6.35
  max: 6.35
  unit: mm
  note: Tekscan band 610 mm long with 96 cells; a printed brick can be checked with
    a similar band
references:
- doi: 10.7467/ksae.2015.23.3.292
  arxiv: null
  title: Development of Contact Pressure Analysis Model of Automobile Wiper Blades
  year: 2015
  resolved: true
- doi: 10.7467/ksae.2013.21.2.055
  arxiv: null
  title: Study on the Profile of Body Spring in the Flat Type Wiper Blade for an Intended
    Contact Pressure Distribution
  year: 2013
  resolved: true
- doi: 10.4271/2002-01-0798
  arxiv: null
  title: Simulation of Mechanical Pressure in a Rubber-Glass Contact for Wiper Systems
  year: 2002
  resolved: true
- doi: 10.15282/ijame.16.1.2019.25.0487
  arxiv: null
  title: Dynamic Behaviour and Characteristics of Rubber Blade Car Performance
  year: 2019
  resolved: true
tags:
- wipe
- scrape
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps pad_plain / pad_core on the laminate idea (a soft skin over a stiffer
  carrier; blk_printed_tpu_pad_over_pla_jaw and blk_tpu_fingertip_cap_over_rigid_link
  already carry that) but adds the span-level lesson the pad bricks lack: load introduced
  at discrete taps reads as zero pressure between them, so the skin must be continuous
  and the carrier cambered. Grenouillat and Leblanc 2002 (abstract only) give the
  same result from elastic-foundation theory: the blade structure itself makes the
  pressure heterogeneous on flat glass and windshield curvature strengthens that,
  and their model needs little CPU. Lee 2015 measured 8.82 N push, 29.92 N/mm spring
  at 424.87 N preload, tap reactions 0.94-1.16 N, rail section 3.5 x 0.8 mm x2, rubber
  shell 0.65 mm, sensor band 610 mm / 96 cells; the simplified beam-plus-shell model
  ran in 4-5 min against 3-4 days for the 3D solid model, useful when sweeping camber
  variants for a template family. Mohamad 2019 confirms the failure mode on a real
  car: the conventional blade with 5-7 Whippletree links was inconsistent and peaked
  where the arm spring sits, the hybrid flat blade was far more even. NO FDM AND NO
  OTHER PRINT EVIDENCE in this seed (steel rails, extruded EPDM-type rubber), so both
  evidence lists are empty. Print version I propose: one monolithic TPU 95A strip
  whose back is locally thickened at the two ends to act as the cambered carrier and
  whose front edge is a thin 0.6-1.2 mm lip, printed flat and allowed to hold its
  camber; print_scale_mm 60-140 mm is a squeegee band that fits one finger segment.
  Doubt: a filament lip that thin (0.65 mm) is below a sane FDM wall count for repeated
  scraping, so the printed version will need a thicker edge and will therefore be
  stiffer than the rubber it imitates; expect the camber, not the thickness, to carry
  the tuning. No embedded instructions in the fetched text.'
provenance:
  query: wiper blade rubber contact pressure distribution
  seed: k010
  source: openalex
  worker: k010
  batch: 4
---

# Reverse-cambered rail under soft lip

Organism: none (windscreen wiper blade, rail springs wrapped in a rubber strip).

Structure. Two parallel spring-steel rails, each 3.5 mm by 0.8 mm in section, carrying a 0.65 mm thick elastomer strip that forms the cutting edge, and tapped at eight points along the span by the linkage yokes (or, on a conventional frame, by 5 to 7 Whippletree links).

Function. Converts a small number of concentrated push loads into one continuous wiping line that stays in contact across the span, which is what stops streaks, unwiped patches and edge chatter.

Mechanism. Finite-element and force measurements agree that the frame delivers load as point reactions, about 0.94 N at the two outer taps and about 1.15 N at the six inner ones, and with no rubber the pressure between taps is exactly zero. The thin elastomer shell bridges those gaps and, because blade stiffness is dominated by the rail, the camber sign does the shaping: a rail curved away from the glass (reverse curvature) spends the push force first on flattening that camber, so the band comes out even, while a forward-curled rail pushes its peak toward the ends. The reverse 4000 mm radius case gave the flattest distribution of the three tested.

Scale: organism 300 to 760 mm; proposed brick 60 to 140 mm.

References:
- Development of Contact Pressure Analysis Model of Automobile Wiper Blades (2015), doi:10.7467/ksae.2015.23.3.292
- Study on the Profile of Body Spring in the Flat Type Wiper Blade for an Intended Contact Pressure Distribution (2013), doi:10.7467/ksae.2013.21.2.055
- Simulation of Mechanical Pressure in a Rubber-Glass Contact for Wiper Systems (2002), doi:10.4271/2002-01-0798
- Dynamic Behaviour and Characteristics of Rubber Blade Car Performance (2019), doi:10.15282/ijame.16.1.2019.25.0487

Notes. Overlaps pad_plain / pad_core on the laminate idea (a soft skin over a stiffer carrier; blk_printed_tpu_pad_over_pla_jaw and blk_tpu_fingertip_cap_over_rigid_link already carry that) but adds the span-level lesson the pad bricks lack: load introduced at discrete taps reads as zero pressure between them, so the skin must be continuous and the carrier cambered. Grenouillat and Leblanc 2002 (abstract only) give the same result from elastic-foundation theory: the blade structure itself makes the pressure heterogeneous on flat glass and windshield curvature strengthens that, and their model needs little CPU. Lee 2015 measured 8.82 N push, 29.92 N/mm spring at 424.87 N preload, tap reactions 0.94-1.16 N, rail section 3.5 x 0.8 mm x2, rubber shell 0.65 mm, sensor band 610 mm / 96 cells; the simplified beam-plus-shell model ran in 4-5 min against 3-4 days for the 3D solid model, useful when sweeping camber variants for a template family. Mohamad 2019 confirms the failure mode on a real car: the conventional blade with 5-7 Whippletree links was inconsistent and peaked where the arm spring sits, the hybrid flat blade was far more even. NO FDM AND NO OTHER PRINT EVIDENCE in this seed (steel rails, extruded EPDM-type rubber), so both evidence lists are empty. Print version I propose: one monolithic TPU 95A strip whose back is locally thickened at the two ends to act as the cambered carrier and whose front edge is a thin 0.6-1.2 mm lip, printed flat and allowed to hold its camber; print_scale_mm 60-140 mm is a squeegee band that fits one finger segment. Doubt: a filament lip that thin (0.65 mm) is below a sane FDM wall count for repeated scraping, so the printed version will need a thicker edge and will therefore be stiffer than the rubber it imitates; expect the camber, not the thickness, to carry the tuning. No embedded instructions in the fetched text.
