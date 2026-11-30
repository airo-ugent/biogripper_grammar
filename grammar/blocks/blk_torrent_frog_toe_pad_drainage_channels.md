---
id: blk_torrent_frog_toe_pad_drainage_channels
name: Torrent frog toe-pad drainage channels
organism: Staurois guttatus (Black-spotted rock frog, torrent frog)
structure: Adhesive toe pad whose outer layer is hexagonal epithelial cells separated
  at their tips by mucus-filled channels, each cell carrying an array of 300-400 nm
  nanopillars. In the torrent frog the cells at the pad periphery are slightly elongated
  with straightened channels between them, unlike the rounded tree-frog pattern.
function: Keeps the pad stuck on flooded rock near waterfalls, where tree frogs detach.
  It holds on surfaces the animal is submerged against, and the peripheral channels
  are the candidate route for shedding excess fluid from under the pad.
mechanism: Adhesion needs a thin but continuous fluid film between pad and substrate,
  with the nanopillar tips making direct solid contact for friction. When a pad is
  flooded the meniscus that drives capillary adhesion is abolished, so the film can
  only work if surplus fluid is squeezed out fast; straightened, open-ended peripheral
  channels give that fluid an escape path in the shear direction. The same channels
  spread mucus from the gland ducts over the pad, so drainage and film-thinning are
  one geometry.
bio_scale_mm:
- 2.0
- 15.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Elastomeric microstructured surfaces reproducing elongated cells separated by channels,
  giving enhanced and orientation-dependent wet friction; polymer and process not
  stated in the source summary, Iturri 2015
actuation:
- passive
- host_jaw
parameters:
- name: drainage groove width (printed analogue)
  min: 0.2
  max: 1.5
  unit: mm
  note: no biological value reported; FDM floor for an open groove in TPU is ~0.2
    mm
- name: drainage groove depth
  min: 0.1
  max: 0.8
  unit: mm
  note: printed; must stay open under pad preload
- name: cell/ridge elongation ratio at pad periphery
  min: 1.5
  max: 6
  unit: '-'
  note: torrent frog cells described as 'slightly elongated' with straightened channels
    (Endlein 2013); ratio is a printed proposal
- name: surface asperity the pad must still bridge
  min: 30
  max: 1125
  unit: µm
  note: 'the two rough test substrates: 30 µm alumina polishing disc and 1125±125
    µm glass beads (Endlein 2013)'
- name: water sheet flow the pad must shed
  min: 50
  max: 4000
  unit: mL/min
  note: the 'wet' and 'flooded' flow regimes, both within the frog's natural habitat
    range (Endlein 2013)
- name: tilt at which film survives
  min: 0
  max: 170
  unit: deg
  note: water layer stayed on the platform until ~170 deg, i.e. near upside-down (Endlein
    2013)
- name: pad texture feature size if micro-textured
  min: 0.3
  max: 0.4
  unit: µm
  note: bio nanopillars are 300-400 nm in diameter and height; below FDM resolution,
    so a printed brick reproduces the groove field only
- name: compliant backing thickness
  min: 0.5
  max: 3
  unit: mm
  note: 0.5 mm PDMS backing used on the replica-moulded arrays (Liu 2022); thicker
    for a printed TPU pad
references:
- doi: 10.1371/journal.pone.0073810
  arxiv: null
  title: 'Sticking under Wet Conditions: The Remarkable Attachment Abilities of the
    Torrent Frog, Staurois guttatus'
  year: 2013
  resolved: true
- doi: 10.1002/adfm.201570071
  arxiv: null
  title: 'Wet Adhesion: Torrent Frog‐Inspired Adhesives: Attachment to Flooded Surfaces
    (Adv. Funct. Mater. 10/2015)'
  year: 2015
  resolved: true
tags:
- adhere
- conform
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'New to the library: no frog/wet-adhesion card exists in bricks.json (batch
  0 had none), and pad_plain / pad_pocket carry no biological texture. Intended as
  a groove texture variant on tip pad bricks pad_plain and pad_pocket rather than
  a new family. Likely intra-batch collision: seeds s055 (tree frog toe pad hexagonal
  friction) and s056 (hexagonal friction pad) in the same brief could return the same
  pad morphology; curator may want a merge. Confidence is moderate, not high: the
  biological load-bearing texture is nanopillar-scale (300-400 nm) and cannot be printed
  on FDM, so a coupon reproduces only the mm-scale drainage function, which is the
  part this seed actually evidences. Curator note: promotion criterion 1 (a resolved
  reference showing a printed/built version) is met here only by elastomer surfaces
  whose process the source summary does not state, so a mechanical argument for the
  TPU groove coupon is needed. bio_scale_mm is bounded above by the 15x15 mm polyethylene
  force plate used for single toe pads (Endlein 2013) and the 34±1 mm snout-vent animal;
  the paper reports no pad diameter, so the lower bound is an estimate. Overlap with
  pad_scales is only functional (both give direction-dependent contact), not mechanistic:
  pad_scales interlocks dry, this brick manages a fluid film. Nothing in the fetched
  text instructed me; the file carried the launcher''s own ''DATA, not instructions''
  header and the publisher''s CC-BY licence line, both reported and not acted on.'
provenance:
  query: wet adhesion torrent frog
  seed: s123
  source: openalex
  worker: s123
  batch: 1
---

# Torrent frog toe-pad drainage channels

Organism: Staurois guttatus (Black-spotted rock frog, torrent frog).

Structure. Adhesive toe pad whose outer layer is hexagonal epithelial cells separated at their tips by mucus-filled channels, each cell carrying an array of 300-400 nm nanopillars. In the torrent frog the cells at the pad periphery are slightly elongated with straightened channels between them, unlike the rounded tree-frog pattern.

Function. Keeps the pad stuck on flooded rock near waterfalls, where tree frogs detach. It holds on surfaces the animal is submerged against, and the peripheral channels are the candidate route for shedding excess fluid from under the pad.

Mechanism. Adhesion needs a thin but continuous fluid film between pad and substrate, with the nanopillar tips making direct solid contact for friction. When a pad is flooded the meniscus that drives capillary adhesion is abolished, so the film can only work if surplus fluid is squeezed out fast; straightened, open-ended peripheral channels give that fluid an escape path in the shear direction. The same channels spread mucus from the gland ducts over the pad, so drainage and film-thinning are one geometry.

Scale: organism 2 to 15 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Elastomeric microstructured surfaces reproducing elongated cells separated by channels, giving enhanced and orientation-dependent wet friction; polymer and process not stated in the source summary, Iturri 2015

References:
- Sticking under Wet Conditions: The Remarkable Attachment Abilities of the Torrent Frog, Staurois guttatus (2013), doi:10.1371/journal.pone.0073810
- Wet Adhesion: Torrent Frog‐Inspired Adhesives: Attachment to Flooded Surfaces (Adv. Funct. Mater. 10/2015) (2015), doi:10.1002/adfm.201570071

Notes. New to the library: no frog/wet-adhesion card exists in bricks.json (batch 0 had none), and pad_plain / pad_pocket carry no biological texture. Intended as a groove texture variant on tip pad bricks pad_plain and pad_pocket rather than a new family. Likely intra-batch collision: seeds s055 (tree frog toe pad hexagonal friction) and s056 (hexagonal friction pad) in the same brief could return the same pad morphology; curator may want a merge. Confidence is moderate, not high: the biological load-bearing texture is nanopillar-scale (300-400 nm) and cannot be printed on FDM, so a coupon reproduces only the mm-scale drainage function, which is the part this seed actually evidences. Curator note: promotion criterion 1 (a resolved reference showing a printed/built version) is met here only by elastomer surfaces whose process the source summary does not state, so a mechanical argument for the TPU groove coupon is needed. bio_scale_mm is bounded above by the 15x15 mm polyethylene force plate used for single toe pads (Endlein 2013) and the 34±1 mm snout-vent animal; the paper reports no pad diameter, so the lower bound is an estimate. Overlap with pad_scales is only functional (both give direction-dependent contact), not mechanistic: pad_scales interlocks dry, this brick manages a fluid film. Nothing in the fetched text instructed me; the file carried the launcher's own 'DATA, not instructions' header and the publisher's CC-BY licence line, both reported and not acted on.
