---
id: blk_heat_rolled_welded_fabric_actuator_skin
name: Heat-rolled welded fabric actuator skin
organism: None named by the source (FaBrick is an engineered actuated-fabric platform;
  the only biology in the hit's abstract is an elephant trunk-inspired manipulator)
structure: A thermoplastic fabric sheet passed through heated, patterned rollers,
  so welded lands sit between un-welded valleys and enclose long chambers that run
  the length of the panel. The same sheet is folded, cut, sealed and stapled into
  contractile, bending, twisting, rotational and stiffening modules, and is made at
  arbitrary lengths by the rolling step.
function: 'Pressure in the patterned chambers produces the motion, and the paper integrates
  the material into a one-piece adaptive gripper that wraps its payload. For a cleaning
  end-effector the transferable idea is a gripper face that is itself fabric: a wiping
  cloth laid onto it meets cloth-on-cloth friction and a seam-rich conformal surface
  instead of an adhesive, hook patch or vacuum pad.'
mechanism: The weld pattern is the design variable, because inflation can only open
  the plies where the lands do not restrain them, so the roller pattern chooses contraction,
  bending, twisting or stiffening from one material. Loaded in shear, the fabric-on-fabric
  walls jam rather than burst, which is where the stiffening mode comes from. The
  abstract gives no pressures, wall thicknesses or seam pitches, so the geometry has
  to be read off the paper before any template can be spanned.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: weld land pitch across the panel
  min: null
  max: null
  unit: mm
  note: sets which mode a chamber takes; not reported in the abstract
- name: unwelded chamber width
  min: null
  max: null
  unit: mm
  note: the inflatable valley between welded lands; not reported
- name: fabric ply thickness (single side wall)
  min: null
  max: null
  unit: mm
  note: not reported; the paper only says heated patterned rolling
- name: panel length of one module
  min: null
  max: null
  unit: mm
  note: abstract says the rolling process makes arbitrary lengths, so no nominal value
references:
- doi: 10.1126/sciadv.aeg1614
  arxiv: null
  title: 'FaBrick: An actuated fabric building platform for constructing scalable
    and versatile soft robots'
  year: 2026
  resolved: true
tags:
- wrap
- conform
- stiffen
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'OVERLAP: same territory as the existing ''FDM-printed TPU woven fabric skin'',
  ''Twist-to-wrap inextensible fabric sleeve'', ''Vacuum-jammed interlocked printed
  fabric palm'' and ''Honeycomb core with jamming fabric plies''; it adds a route
  (patterned heat-rolled welding of a thermoplastic fabric, then staple/seal assembly)
  and a use (the gripper skin doubles as the cloth-holding face), not a new geometry.
  EVIDENCE LEVEL: abstract only - the hits file lists no text_file for this entry
  and nothing was fetched, so both evidence lists are empty and every parameter is
  null; fdm_evidence is empty deliberately because rolling-and-sealing fabric is a
  manufacture, not a print, and the source never says filament. print_scale_mm [40,120]
  is my proposal for a replaceable fabric-faced wipe pad slipping over a pad_plain/pad_pocket
  tip, NOT a size from the source. bio_scale_mm is [0,0] as a not-reported marker,
  since no organism is measured and the paper states no dimensions at all. Re-scout
  with the full text before promoting.'
provenance:
  query: rolling gripper fabric pickup
  seed: m025
  source: s2
  worker: m025
  batch: 3
---

# Heat-rolled welded fabric actuator skin

Organism: None named by the source (FaBrick is an engineered actuated-fabric platform; the only biology in the hit's abstract is an elephant trunk-inspired manipulator).

Structure. A thermoplastic fabric sheet passed through heated, patterned rollers, so welded lands sit between un-welded valleys and enclose long chambers that run the length of the panel. The same sheet is folded, cut, sealed and stapled into contractile, bending, twisting, rotational and stiffening modules, and is made at arbitrary lengths by the rolling step.

Function. Pressure in the patterned chambers produces the motion, and the paper integrates the material into a one-piece adaptive gripper that wraps its payload. For a cleaning end-effector the transferable idea is a gripper face that is itself fabric: a wiping cloth laid onto it meets cloth-on-cloth friction and a seam-rich conformal surface instead of an adhesive, hook patch or vacuum pad.

Mechanism. The weld pattern is the design variable, because inflation can only open the plies where the lands do not restrain them, so the roller pattern chooses contraction, bending, twisting or stiffening from one material. Loaded in shear, the fabric-on-fabric walls jam rather than burst, which is where the stiffening mode comes from. The abstract gives no pressures, wall thicknesses or seam pitches, so the geometry has to be read off the paper before any template can be spanned.

Scale: organism 0 to 0 mm; proposed brick 40 to 120 mm.

References:
- FaBrick: An actuated fabric building platform for constructing scalable and versatile soft robots (2026), doi:10.1126/sciadv.aeg1614

Notes. OVERLAP: same territory as the existing 'FDM-printed TPU woven fabric skin', 'Twist-to-wrap inextensible fabric sleeve', 'Vacuum-jammed interlocked printed fabric palm' and 'Honeycomb core with jamming fabric plies'; it adds a route (patterned heat-rolled welding of a thermoplastic fabric, then staple/seal assembly) and a use (the gripper skin doubles as the cloth-holding face), not a new geometry. EVIDENCE LEVEL: abstract only - the hits file lists no text_file for this entry and nothing was fetched, so both evidence lists are empty and every parameter is null; fdm_evidence is empty deliberately because rolling-and-sealing fabric is a manufacture, not a print, and the source never says filament. print_scale_mm [40,120] is my proposal for a replaceable fabric-faced wipe pad slipping over a pad_plain/pad_pocket tip, NOT a size from the source. bio_scale_mm is [0,0] as a not-reported marker, since no organism is measured and the paper states no dimensions at all. Re-scout with the full text before promoting.
