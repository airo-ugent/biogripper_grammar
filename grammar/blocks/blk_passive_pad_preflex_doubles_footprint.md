---
id: blk_passive_pad_preflex_doubles_footprint
name: Passive pad preflex doubles footprint
organism: Oecophylla smaragdina (weaver ant) and Carausius morosus (Indian stick insect),
  tarsal adhesive pads
structure: A thin, soft, fluid-bearing cuticle shell bonded to a very light tarsus
  that contains no muscles of its own - its only actuator is a remote flexor tendon,
  with elastic recoil, possibly resilin, returning the claws. The whole pretarsus
  is engineered to be light because the leg must cycle fast.
function: 'It is a safety mechanism: when a wind gust or raindrop jerks the substrate
  away, the foot silently opens up a larger sticky footprint and holds on, without
  waiting for the nervous system. Because of it the animal can afford to walk on a
  small, cheap contact area, even upside down.'
mechanism: 'A sudden shear or proximal pull loads the pad, which thins and bulges
  sideways: in the stick insect the internal cuticle fibrils reorient in a near-constant-volume
  system, and in the ant the arcus does the same job mechanically. Contact area more
  than doubles within the first millisecond, mostly by lateral widening (width x1.5-1.7
  against length x0.9-1.1), and the size of the effect falls off as the load moves
  off the tarsal axis. The reaction is passive, so it needs no energy and no sensing,
  though it is direction-selective and guards one axis at a time.'
bio_scale_mm:
- 0.05
- 0.08
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: lateral widening factor
  min: 1.5
  max: 1.7
  unit: ratio
  note: pad width after vs before the perturbation (stick insects 1.5 +/- 0.5, ants
    1.7 +/- 2.1)
- name: proximo-distal length factor
  min: 0.9
  max: 1.1
  unit: ratio
  note: the contact does not stretch fore-aft; the gain is sideways
- name: trigger shear displacement
  min: 0.05
  max: 0.74
  unit: mm
  note: coverslip displaced 733 +/- 437 um within 1.72 +/- 1.0 ms, about 10-14x the
    pad contact length
- name: slip before the pad holds
  min: 14
  max: 22
  unit: '% of pad length'
  note: sliding observed during the rapid substrate movement
- name: peak substrate velocity
  min: 0.29
  max: 0.51
  unit: m/s
  note: 0.51 +/- 0.22 m/s in the perturbation rig
- name: pad volume change under load
  min: 0
  max: 0
  unit: '%'
  note: 'constant-volume assumption for the stick-insect pad: near-incompressible
    skin, so thinning must produce widening'
- name: printed soft-skin thickness
  min: 2
  max: 6
  unit: mm
  note: PROPOSED - thick enough that a shear load bulges the skin sideways instead
    of shearing it whole
- name: printed pad face diameter
  min: 20
  max: 50
  unit: mm
  note: PROPOSED - single replaceable fingertip land
references:
- doi: 10.1098/rspb.2012.2868
  arxiv: null
  title: Rapid preflexes in smooth adhesive pads of insects prevent sudden detachment
  year: 2013
  resolved: true
- doi: 10.1039/c5sm01496d
  arxiv: null
  title: Rate-dependence of wet biological adhesives and the function of the pad secretion
    in insects
  year: 2015
  resolved: true
- doi: 10.1093/icb/42.6.1100
  arxiv: null
  title: 'An Integrative Study of Insect Adhesion: Mechanics and Wet Adhesion of Pretarsal
    Pads in Ants'
  year: 2002
  resolved: true
tags:
- adhere
- conform
- wipe
- grasp
confidence: 0.72
status: verified
restricted: false
notes: 'OVERLAP: a plain soft fingertip pad, so it lands in the pad_plain family (blk_printed_foam_tpu_pad_with_taped_friction,
  blk_infill_graded_tpu_friction_face, blk_tpu_fingertip_cap_over_rigid_link); its
  new content is the claim that the footprint should GROW when sheared, which none
  of those bricks specifies as a design target. Worth a test brick: press a TPU disc
  and measure whether the footprint widens. The mechanism is elastomeric, so Federle''s
  own observation that rubbery deformation of the pad cuticle carries the load, plus
  Labonte''s finding that wet pads behave like dry elastomers, argue it survives the
  move to dry printed rubber. FDM EVIDENCE GAP: no printed version in any source of
  this seed; confidence is my printability judgement. Distinct from the arcus card:
  this one needs no link or extra actuator, only compliant geometry.'
provenance:
  query: insect smooth adhesive pad arolium
  seed: g019
  source: openalex
  worker: g019
  batch: 3
---

# Passive pad preflex doubles footprint

Organism: Oecophylla smaragdina (weaver ant) and Carausius morosus (Indian stick insect), tarsal adhesive pads.

Structure. A thin, soft, fluid-bearing cuticle shell bonded to a very light tarsus that contains no muscles of its own - its only actuator is a remote flexor tendon, with elastic recoil, possibly resilin, returning the claws. The whole pretarsus is engineered to be light because the leg must cycle fast.

Function. It is a safety mechanism: when a wind gust or raindrop jerks the substrate away, the foot silently opens up a larger sticky footprint and holds on, without waiting for the nervous system. Because of it the animal can afford to walk on a small, cheap contact area, even upside down.

Mechanism. A sudden shear or proximal pull loads the pad, which thins and bulges sideways: in the stick insect the internal cuticle fibrils reorient in a near-constant-volume system, and in the ant the arcus does the same job mechanically. Contact area more than doubles within the first millisecond, mostly by lateral widening (width x1.5-1.7 against length x0.9-1.1), and the size of the effect falls off as the load moves off the tarsal axis. The reaction is passive, so it needs no energy and no sensing, though it is direction-selective and guards one axis at a time.

Scale: organism 0.05 to 0.08 mm; proposed brick 20 to 50 mm.

References:
- Rapid preflexes in smooth adhesive pads of insects prevent sudden detachment (2013), doi:10.1098/rspb.2012.2868
- Rate-dependence of wet biological adhesives and the function of the pad secretion in insects (2015), doi:10.1039/c5sm01496d
- An Integrative Study of Insect Adhesion: Mechanics and Wet Adhesion of Pretarsal Pads in Ants (2002), doi:10.1093/icb/42.6.1100

Notes. OVERLAP: a plain soft fingertip pad, so it lands in the pad_plain family (blk_printed_foam_tpu_pad_with_taped_friction, blk_infill_graded_tpu_friction_face, blk_tpu_fingertip_cap_over_rigid_link); its new content is the claim that the footprint should GROW when sheared, which none of those bricks specifies as a design target. Worth a test brick: press a TPU disc and measure whether the footprint widens. The mechanism is elastomeric, so Federle's own observation that rubbery deformation of the pad cuticle carries the load, plus Labonte's finding that wet pads behave like dry elastomers, argue it survives the move to dry printed rubber. FDM EVIDENCE GAP: no printed version in any source of this seed; confidence is my printability judgement. Distinct from the arcus card: this one needs no link or extra actuator, only compliant geometry.
