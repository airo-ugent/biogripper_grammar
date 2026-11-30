---
id: blk_ant_basitarsal_comb_antenna_strigil
name: Ant basitarsal comb antenna strigil
organism: Formica rufa (red wood ant); Sceliphron caementarium (mud dauber) as the
  comparative case
structure: 'The antenna cleaner of Aculeata is a protibial-probasitarsomeral device:
  the foretibia ends in a spur (calcar) and the proximal basitarsus carries a transverse
  comb of stout setae, the two opposed rows leaving a narrow slot across which the
  flagellum is drawn. Which element is the compliant one differs by lineage - the
  basitarsal comb in Formica, the calcar in Sceliphron, both shown by confocal to
  be resilin-enriched.'
function: Grooming pulls the antenna through the slot so dust, pollen and debris are
  stripped off the flagellum before they blanket the olfactory and tactile sensilla.
  It is the ant's dry cleaning tool for its own sensing organ, and the same distal
  leg complex also carries the interlocking claws and arolium used for attachment.
mechanism: Two opposed bristle and spur rows define a gauged aperture slightly smaller
  than the member being cleaned, so the setae bend and press along the cuticle during
  the pull-through stroke. Resilin in the flexing element stores that deflection and
  returns it almost loss-free, which keeps a near-constant normal load as the tapering,
  curved flagellum travels through the slot. Because the setae are inclined, the comb
  is soft going one way and stiff going back, so the wipe strips on the power stroke
  and slides on the return.
bio_scale_mm:
- 0.3
- 1.2
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: slot aperture (gauge)
  min: 1.0
  max: 6.0
  unit: mm
  note: printed version sized to the member it strips; bio aperture is just under
    antennal diameter, so keep the printed slot at about 0.6-0.9x the tool diameter
- name: comb setal pitch
  min: 1.2
  max: 4.0
  unit: mm
  note: FDM floor is far coarser than the insect comb; denser than this the slot jams,
    sparser than this the strip leaves uncleaned ridges
- name: setal diameter
  min: 0.4
  max: 1.6
  unit: mm
  note: bio setae are tens of micrometres and are not printable; use monofilament
    or printed splayed pile at this scale
- name: setal free length
  min: 3.0
  max: 10.0
  unit: mm
  note: sets the compliant stroke depth of the comb
- name: setal rake angle
  min: 20
  max: 60
  unit: deg
  note: from the inclined setal angle in insect combs; gives the one-way wipe/return
    asymmetry
- name: compliant member thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: analogue of the resilin zone; print soft (Shore 95A-70A) there and stiff elsewhere,
    or use graded infill
- name: slot curvature radius along axis
  min: 6.0
  max: 30.0
  unit: mm
  note: arc the slot to follow a curved member, as the comb does on the flagellum
- name: number of comb rows
  min: 1
  max: 3
  unit: count
  note: double rows are common in hymenopteran combs and give a seal behind the wiping
    row
references:
- doi: 10.1002/jmor.21133
  arxiv: null
  title: 'Distal leg structures of the Aculeata (Hymenoptera): A comparative evolutionary
    study of Sceliphron (Sphecidae) and Formica (Formicidae)'
  year: 2020
  resolved: true
- doi: 10.26049/asp77-1-2019-01
  arxiv: null
  title: The mesosomal anatomy of Myrmecia nigrocincta workers and evolutionary transformations
    in Formicidae (Hymenoptera)
  year: 2019
  resolved: true
tags:
- brush
- wipe
- clean
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps the existing pad_bristle template brick (family tip, biology ''insect
  grooming setae and combs'', no sources in bricks.json): this card is the reference
  and parameter anchor it lacks. No source in this seed printed or robotised the device,
  so both evidence lists are empty. bio_scale_mm is inferred from worker body size
  because the paper reports no absolute comb dimensions; only the abstract was available.
  The printed brick reproduces the slot-and-bristle stripping principle, not the sub-millimetre
  setal fineness - fidelity comes from the gauge and the soft comb, so it is best
  used as a wipe-collar for a slender probe or cable rather than as a fine surface
  brush.'
provenance:
  query: ant antenna cleaner strigil
  seed: s082
  source: openalex
  worker: s082
  batch: 1
---

# Ant basitarsal comb antenna strigil

Organism: Formica rufa (red wood ant); Sceliphron caementarium (mud dauber) as the comparative case.

Structure. The antenna cleaner of Aculeata is a protibial-probasitarsomeral device: the foretibia ends in a spur (calcar) and the proximal basitarsus carries a transverse comb of stout setae, the two opposed rows leaving a narrow slot across which the flagellum is drawn. Which element is the compliant one differs by lineage - the basitarsal comb in Formica, the calcar in Sceliphron, both shown by confocal to be resilin-enriched.

Function. Grooming pulls the antenna through the slot so dust, pollen and debris are stripped off the flagellum before they blanket the olfactory and tactile sensilla. It is the ant's dry cleaning tool for its own sensing organ, and the same distal leg complex also carries the interlocking claws and arolium used for attachment.

Mechanism. Two opposed bristle and spur rows define a gauged aperture slightly smaller than the member being cleaned, so the setae bend and press along the cuticle during the pull-through stroke. Resilin in the flexing element stores that deflection and returns it almost loss-free, which keeps a near-constant normal load as the tapering, curved flagellum travels through the slot. Because the setae are inclined, the comb is soft going one way and stiff going back, so the wipe strips on the power stroke and slides on the return.

Scale: organism 0.3 to 1.2 mm; proposed brick 15 to 45 mm.

References:
- Distal leg structures of the Aculeata (Hymenoptera): A comparative evolutionary study of Sceliphron (Sphecidae) and Formica (Formicidae) (2020), doi:10.1002/jmor.21133
- The mesosomal anatomy of Myrmecia nigrocincta workers and evolutionary transformations in Formicidae (Hymenoptera) (2019), doi:10.26049/asp77-1-2019-01

Notes. Overlaps the existing pad_bristle template brick (family tip, biology 'insect grooming setae and combs', no sources in bricks.json): this card is the reference and parameter anchor it lacks. No source in this seed printed or robotised the device, so both evidence lists are empty. bio_scale_mm is inferred from worker body size because the paper reports no absolute comb dimensions; only the abstract was available. The printed brick reproduces the slot-and-bristle stripping principle, not the sub-millimetre setal fineness - fidelity comes from the gauge and the soft comb, so it is best used as a wipe-collar for a slender probe or cable rather than as a fine surface brush.
