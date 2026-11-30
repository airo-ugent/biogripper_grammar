---
id: blk_hexagonal_asperity_wet_grasper_jaw
name: Hexagonal asperity wet grasper jaw
organism: Tree frog toe pad epidermis (polygonal pillar array), transferred to a surgical
  grasper jaw
structure: A jaw face patterned with an array of polygonal micro-pillars - quadrangular,
  triangular, rhomboid and hexagonal variants - replacing the conventional macroscale
  interlocking teeth, with the pad's proximo-distal channel alignment as the model
  for direction-dependent behaviour.
function: Holds wet soft tissue at a lower gripping force, so less crushing damage
  to the tissue; the frog's own pads show friction that depends on sliding direction,
  which the hexagonal layout reproduces.
mechanism: The pillar grid breaks the contact into many small subunits that drain
  liquid out of the interface and let the faces approach close contact, so wet friction
  rises; hexagonal pillars outperformed the conventional macro-tooth pattern, and
  because the load is spread over many small compliant contacts rather than a few
  teeth, tissue deformation fell at the same holding force.
bio_scale_mm:
- 2.5
- 4.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: pillar shape
  min: null
  max: null
  unit: category
  note: quadrangular, triangular, rhomboid and varied hexagonal tested; hexagonal
    best for wet friction (Chen 2015)
- name: cell diameter
  min: 0.008
  max: 0.0148
  unit: mm
  note: 8-14.8 um epidermal cells across species (Langowski 2018); printed asperities
    would be 0.3-1.5 mm, two orders coarser
- name: cell height
  min: 0.0065
  max: 0.01
  unit: mm
  note: 6.5 um (Hyla cinerea) to ~10 um used in the geometric model (Langowski 2018)
- name: apical cell area
  min: 6.3e-05
  max: 0.000172
  unit: mm2
  note: 63-172 um2 (Langowski 2018)
- name: cell elongation along grip axis
  min: 1.0
  max: 1.46
  unit: aspect ratio
  note: 1.46 for Polypedates megacephalus (Chen et al., cited in Langowski 2018);
    elongating the cells makes friction direction-dependent
- name: channel alignment anisotropy
  min: 0.3
  max: 1.0
  unit: fraction of cumulative length vs cross axis
  note: cumulative channel length ~70% lower along the lateral axis than along the
    proximo-distal axis (Langowski 2018) - grooves should run along the wipe direction
- name: cell density
  min: 2450
  max: 15700
  unit: per mm2
  note: range across species (Langowski 2018); at printed 0.3-1.5 mm pitch this becomes
    0.4-11 per mm2
references:
- doi: 10.1021/acsami.5b03039
  arxiv: null
  title: Bioinspired Surface for Surgical Graspers Based on the Strong Wet Friction
    of Tree Frog Toe Pads
  year: 2015
  resolved: true
- doi: 10.1186/s12983-018-0273-x
  arxiv: null
  title: 'Tree frog attachment: mechanisms, challenges, and perspectives'
  year: 2018
  resolved: true
- doi: 10.1098/rsif.2006.0135
  arxiv: null
  title: 'Wet but not slippery: boundary friction in tree frog adhesive toe pads'
  year: 2006
  resolved: true
tags:
- grasp
- adhere
- wipe
- clean
- conform
confidence: 0.5
status: verified
restricted: false
notes: Overlaps with blk_tree_frog_hexagonal_toe_pad_cells, blk_tree_frog_hexagonal_drainage_pad
  and blk_elongated_hexagonal_wet_drainage_pockets; kept as a separate card because
  it is the one source in this seed that put the pattern on a GRIPPER JAW and compared
  it with a real jaw tooth pattern, and because it reports the trade that matters
  for the cleaning gripper - higher wet friction at LOWER clamping force and lower
  tissue deformation. Chen 2015 used at abstract level only (no text_file), so I cannot
  state its pillar dimensions or fabrication route; it is recorded without print evidence
  rather than guessed at. The anisotropy numbers come from Langowski 2018's summary
  of Chen et al.
provenance:
  query: tree frog toe pad friction
  seed: g018
  source: openalex
  worker: g018
  batch: 3
---

# Hexagonal asperity wet grasper jaw

Organism: Tree frog toe pad epidermis (polygonal pillar array), transferred to a surgical grasper jaw.

Structure. A jaw face patterned with an array of polygonal micro-pillars - quadrangular, triangular, rhomboid and hexagonal variants - replacing the conventional macroscale interlocking teeth, with the pad's proximo-distal channel alignment as the model for direction-dependent behaviour.

Function. Holds wet soft tissue at a lower gripping force, so less crushing damage to the tissue; the frog's own pads show friction that depends on sliding direction, which the hexagonal layout reproduces.

Mechanism. The pillar grid breaks the contact into many small subunits that drain liquid out of the interface and let the faces approach close contact, so wet friction rises; hexagonal pillars outperformed the conventional macro-tooth pattern, and because the load is spread over many small compliant contacts rather than a few teeth, tissue deformation fell at the same holding force.

Scale: organism 2.5 to 4 mm; proposed brick 10 to 30 mm.

References:
- Bioinspired Surface for Surgical Graspers Based on the Strong Wet Friction of Tree Frog Toe Pads (2015), doi:10.1021/acsami.5b03039
- Tree frog attachment: mechanisms, challenges, and perspectives (2018), doi:10.1186/s12983-018-0273-x
- Wet but not slippery: boundary friction in tree frog adhesive toe pads (2006), doi:10.1098/rsif.2006.0135

Notes. Overlaps with blk_tree_frog_hexagonal_toe_pad_cells, blk_tree_frog_hexagonal_drainage_pad and blk_elongated_hexagonal_wet_drainage_pockets; kept as a separate card because it is the one source in this seed that put the pattern on a GRIPPER JAW and compared it with a real jaw tooth pattern, and because it reports the trade that matters for the cleaning gripper - higher wet friction at LOWER clamping force and lower tissue deformation. Chen 2015 used at abstract level only (no text_file), so I cannot state its pillar dimensions or fabrication route; it is recorded without print evidence rather than guessed at. The anisotropy numbers come from Langowski 2018's summary of Chen et al.
