---
id: blk_doctor_blade_strip_off_edge
name: Doctor blade strip-off edge
organism: none; fixed scraper edge that cleans material off a moving spatula into
  a container
structure: A rigid thin lip held fixed on a palm, wrist or opposing jaw, its edge
  pressed at a shallow clearance angle against the face of a tool drawn past it, with
  compliant backing to absorb curvature mismatch.
function: Recovers powder or paste off a loaded tool and drops it into a container,
  so material transfers instead of being carried away; the doffing half of a scraping
  skill.
mechanism: The passing tool supplies the stroke, so the lip only holds a small normal
  preload and a clearance angle, and bending in the lip absorbs curvature differences
  to keep strip force roughly constant as tool geometry changes. This is the counter-edge
  that runtime geometry queries from tool and container point clouds must parameterise
  rather than hard-coded trajectories.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: lip_thickness
  min: 0.8
  max: 2
  unit: mm
  note: proposed, library tip_nail_scoop edge_mm band
- name: lip_clearance
  min: 0.1
  max: 0.8
  unit: mm
  note: proposed; must be smaller than the residue layer to do anything
- name: lip_rake
  min: -20
  max: 20
  unit: deg
  note: proposed; negative digs in and chatters, positive rides over
- name: band_width
  min: 20
  max: 60
  unit: mm
  note: proposed; full width stays in contact, the line-of-contact abstraction of
    arXiv 2210.03836
- name: backing_deflection_at_preload
  min: 1
  max: 5
  unit: mm
  note: proposed compliance budget absorbing tool curvature
- name: covered_tool_radius
  min: 20
  max: 200
  unit: mm
  note: proposed; the reason to bend the lip rather than match each tool
- name: preload_force
  min: null
  max: null
  unit: N
  note: not reported here; measure the strip force where visible deflection starts
references:
- doi: null
  arxiv: '1803.02743'
  title: Adapting Everyday Manipulation Skills to Varied Scenarios
  year: 2018
  resolved: true
- doi: null
  arxiv: '2210.03836'
  title: Learning the Dynamics of Compliant Tool-Environment Interaction for Visuo-Tactile
    Contact Servoing
  year: 2022
  resolved: true
tags:
- scrape
- clean
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Both references are abstract-only for me and neither reports a dimension or
  force, so all values are proposed and bio_scale_mm 40-90 mm is my estimate of the
  household spatula scale the PR2 examples use. arXiv 1803.02743 evaluates in simulation
  with selected PR2 examples and contributes the runtime functional-part parameterisation,
  not geometry. My reading that this is a fixed counter-edge stripping a passing tool
  interprets the phrase scraping material from a tool into a container; the abstract
  never says which hand holds what, so verify before cutting a mould. Overlap: tip_nail_scoop
  owns the nail-backed wedge lip and its one-way compliant edge; this is its passive
  counterpart, the edge that stays still while the object moves. pad_bristle is the
  wrong donor because a bristle array cannot hold a defined clearance. No FDM evidence
  anywhere in this seed.'
provenance:
  query: robot scraping
  seed: k001
  source: arxiv
  worker: k001
  batch: 4
---

# Doctor blade strip-off edge

Organism: none; fixed scraper edge that cleans material off a moving spatula into a container.

Structure. A rigid thin lip held fixed on a palm, wrist or opposing jaw, its edge pressed at a shallow clearance angle against the face of a tool drawn past it, with compliant backing to absorb curvature mismatch.

Function. Recovers powder or paste off a loaded tool and drops it into a container, so material transfers instead of being carried away; the doffing half of a scraping skill.

Mechanism. The passing tool supplies the stroke, so the lip only holds a small normal preload and a clearance angle, and bending in the lip absorbs curvature differences to keep strip force roughly constant as tool geometry changes. This is the counter-edge that runtime geometry queries from tool and container point clouds must parameterise rather than hard-coded trajectories.

Scale: organism 40 to 90 mm; proposed brick 40 to 90 mm.

References:
- Adapting Everyday Manipulation Skills to Varied Scenarios (2018), arXiv:1803.02743
- Learning the Dynamics of Compliant Tool-Environment Interaction for Visuo-Tactile Contact Servoing (2022), arXiv:2210.03836

Notes. Both references are abstract-only for me and neither reports a dimension or force, so all values are proposed and bio_scale_mm 40-90 mm is my estimate of the household spatula scale the PR2 examples use. arXiv 1803.02743 evaluates in simulation with selected PR2 examples and contributes the runtime functional-part parameterisation, not geometry. My reading that this is a fixed counter-edge stripping a passing tool interprets the phrase scraping material from a tool into a container; the abstract never says which hand holds what, so verify before cutting a mould. Overlap: tip_nail_scoop owns the nail-backed wedge lip and its one-way compliant edge; this is its passive counterpart, the edge that stays still while the object moves. pad_bristle is the wrong donor because a bristle array cannot hold a defined clearance. No FDM evidence anywhere in this seed.
