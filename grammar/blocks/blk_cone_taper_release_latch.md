---
id: blk_cone_taper_release_latch
name: Cone-taper release latch
organism: Chamaeleo jacksonii (Jackson's chameleon)
structure: The tongue bone is a mandrel that is parallel-sided for the posterior ~90%
  of its shaft and tapers only in a short rounded distal tip; the sphincter-like posterior
  63% of the accelerator muscle forms a tight sleeve around that shaft and does not
  touch the taper at rest.
function: 'It converts a muscle contraction into a timed, geometry-defined launch:
  the animal holds and preloads for ~185 ms and only then fires the tongue, with the
  burst ending on average 10.6 ms before projection starts.'
mechanism: Under contraction the sleeve extends longitudinally and constricts laterally,
  sliding at low normal stress along the parallel bore until its rim reaches the taper,
  where normal stress rises sharply and the sleeve can no longer pass without pushing
  stored energy out (van Leeuwen 1997). Release off the rounded tip is the trigger.
  In vitro, surrogate mandrels with no tapered tip delayed projection longer and a
  tip taper about four times as long as the natural one made it shorter, so taper
  length alone tunes the dwell (Wainwright & Bennett 1992 II).
bio_scale_mm:
- 10.3
- 49.3
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
- pneumatic
- tendon
parameters:
- name: parallel_bore_fraction
  min: 90
  max: null
  unit: '% of shaft length'
  note: posterior 90% of the mandrel is parallel-sided; only the tip tapers
- name: sleeve_region_fraction
  min: 63
  max: null
  unit: '% of muscle length'
  note: posterior 63% is the sphincter-like sliding portion that does the projecting
- name: taper_length_ratio
  min: 1
  max: 4
  unit: x natural tip taper
  note: surrogate tips 4x longer than natural shortened the delay-to-release; sweep
    this to set dwell
- name: dwell_before_release
  min: 83
  max: 185
  unit: ms
  note: 83 ms of elongation-plus-constriction in vitro, ~185 ms in vivo
- name: force_rise_time_90pct
  min: 110
  max: null
  unit: ms
  note: 'time for tetanically stimulated muscle to reach 90% peak force: the dwell
    exists to cover this'
- name: trigger_lead
  min: 10.6
  max: null
  unit: ms
  note: average interval between end of the loading burst and onset of projection
- name: normal_stress_gradient
  min: null
  max: null
  unit: '-'
  note: 'qualitative: low on the cylindrical part (free sliding), high over the taper
    (power stroke); a shrinking inner radius raises it'
- name: sleeve_bore_clearance
  min: null
  max: null
  unit: mm
  note: not reported; print with 0.1-0.4 mm interference and let TPU compliance make
    the seal
references:
- doi: 10.1242/jeb.168.1.23
  arxiv: null
  title: 'The Mechanism of Tongue Projection in Chameleons: II. Role of Shape Change
    in a Muscular Hydrostat'
  year: 1992
  resolved: true
- doi: 10.1098/rstb.1997.0039
  arxiv: null
  title: Why the chameleon has spiral–shaped muscle fibres in its tongue
  year: 1997
  resolved: true
- doi: 10.1242/jeb.168.1.1
  arxiv: null
  title: 'The Mechanism Of Tongue Projection In Chameleons: I. Electromyographic Tests
    Of Functional Hypotheses'
  year: 1992
  resolved: true
- doi: 10.1098/rspb.2003.2637
  arxiv: null
  title: Evidence for an elastic projection mechanism in the chameleon tongue
  year: 2004
  resolved: true
tags:
- reach
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Print scale is a small sub-brick (a TPU sleeve on a PLA/PETG tapered core,
  15-60 mm) because the useful output is the latch geometry, not a whole finger. Highest-confidence
  card of this seed: a sleeve-on-cone friction latch with a tunable release point
  is a standard engineering device (chuck/draw-batch taper) and prints directly in
  TPU over a rigid mandrel. Overlap: it reuses the same physical taper as brick ''taper''
  (brittle-star/seahorse/SpiRobs tapers, source blk_log_spiral), but there the taper
  grades compliance along a bending beam; here the taper is a trigger that sets dwell
  time and normal stress, and it adds the printed-evidence-free but parameter-rich
  90%/63%/4x geometry from Wainwright & Bennett 1992 II. Also overlaps ''ratchet''
  (blk_bird_tendon_lock) in role - hold-then-release - while differing in principle
  (friction ramp vs positive tendon catch). Doubt: the EMG/kinematic papers locate
  the delay, they do not measure sheath strain, so ''latch'' is my engineering reading
  of a biological timing device.'
provenance:
  query: chameleon tongue projection
  seed: s139
  source: openalex
  worker: s139
  batch: 1
---

# Cone-taper release latch

Organism: Chamaeleo jacksonii (Jackson's chameleon).

Structure. The tongue bone is a mandrel that is parallel-sided for the posterior ~90% of its shaft and tapers only in a short rounded distal tip; the sphincter-like posterior 63% of the accelerator muscle forms a tight sleeve around that shaft and does not touch the taper at rest.

Function. It converts a muscle contraction into a timed, geometry-defined launch: the animal holds and preloads for ~185 ms and only then fires the tongue, with the burst ending on average 10.6 ms before projection starts.

Mechanism. Under contraction the sleeve extends longitudinally and constricts laterally, sliding at low normal stress along the parallel bore until its rim reaches the taper, where normal stress rises sharply and the sleeve can no longer pass without pushing stored energy out (van Leeuwen 1997). Release off the rounded tip is the trigger. In vitro, surrogate mandrels with no tapered tip delayed projection longer and a tip taper about four times as long as the natural one made it shorter, so taper length alone tunes the dwell (Wainwright & Bennett 1992 II).

Scale: organism 10.3 to 49.3 mm; proposed brick 15 to 60 mm.

References:
- The Mechanism of Tongue Projection in Chameleons: II. Role of Shape Change in a Muscular Hydrostat (1992), doi:10.1242/jeb.168.1.23
- Why the chameleon has spiral–shaped muscle fibres in its tongue (1997), doi:10.1098/rstb.1997.0039
- The Mechanism Of Tongue Projection In Chameleons: I. Electromyographic Tests Of Functional Hypotheses (1992), doi:10.1242/jeb.168.1.1
- Evidence for an elastic projection mechanism in the chameleon tongue (2004), doi:10.1098/rspb.2003.2637

Notes. Print scale is a small sub-brick (a TPU sleeve on a PLA/PETG tapered core, 15-60 mm) because the useful output is the latch geometry, not a whole finger. Highest-confidence card of this seed: a sleeve-on-cone friction latch with a tunable release point is a standard engineering device (chuck/draw-batch taper) and prints directly in TPU over a rigid mandrel. Overlap: it reuses the same physical taper as brick 'taper' (brittle-star/seahorse/SpiRobs tapers, source blk_log_spiral), but there the taper grades compliance along a bending beam; here the taper is a trigger that sets dwell time and normal stress, and it adds the printed-evidence-free but parameter-rich 90%/63%/4x geometry from Wainwright & Bennett 1992 II. Also overlaps 'ratchet' (blk_bird_tendon_lock) in role - hold-then-release - while differing in principle (friction ramp vs positive tendon catch). Doubt: the EMG/kinematic papers locate the delay, they do not measure sheath strain, so 'latch' is my engineering reading of a biological timing device.
