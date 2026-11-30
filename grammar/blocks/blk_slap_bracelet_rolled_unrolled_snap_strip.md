---
id: blk_slap_bracelet_rolled_unrolled_snap_strip
name: Slap bracelet rolled-unrolled snap strip
organism: none (slap bracelet / steel tape measure, the snap strip itself)
structure: A long, narrow, thin elastic strip whose stress-free shape already carries
  a slight double curvature; it has no hinge, only its own bending and stretching
  stiffness. The theory treats it as infinitely long once the length is about 5-6
  times the width, so end effects are secondary.
function: It rests stably either straight (unrolled) or curled into a loop (rolled),
  and jumps between them on a small tap, releasing the elastic energy that was stored
  while it was held in the metastable shape. As a brick it is a ribbon that springs
  from flat to wrapped around a post, pipe or convex surface and stays wrapped without
  any held actuator force.
mechanism: Bistability comes from the competition between bending energy and the stretching
  energy that a non-zero spontaneous Gaussian curvature forces into the strip. Strips
  with positive spontaneous Gaussian curvature have two stable minima for any set
  of elastic moduli, while strips of spontaneous negative curvature only become bistable
  when spontaneous twist is present and the shear stiffness is low relative to the
  tensile stiffness. Switching is a large-deformation snap-through over an energy
  barrier, so the trigger force is small compared with the force needed to keep the
  strip in the unfavoured state.
bio_scale_mm:
- 80.0
- 200.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: strip length
  min: 40
  max: 150
  unit: mm
  note: brick length; sets stored bending energy and the diameter it can wrap
- name: strip width
  min: 6
  max: 20
  unit: mm
  note: wide favours bistability, narrow favours a single saddle shape (Chen 2012)
- name: strip thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: thin favours bistability (Chen 2012); about 3-8 wall lines in FDM
- name: length to width ratio
  min: 5
  max: 12
  unit: ratio
  note: above about 5-6 the strip is effectively infinite along its length (Giomi
    & Mahadevan 2011)
- name: spontaneous transverse curvature radius
  min: 5
  max: 40
  unit: mm
  note: the rest curvature printed across the width; positive Gaussian curvature makes
    the strip bistable whatever the moduli
- name: snapped curl radius
  min: 15
  max: 80
  unit: mm
  note: the wrapped state; match it to the tube or curved surface the gripper cleans
- name: number of stable states
  min: 2
  max: 3
  unit: count
  note: two normally; tristable when bending rigidity is small (Giomi & Mahadevan
    2011)
- name: infill percentage
  min: 25
  max: 100
  unit: '%'
  note: lower bending rigidity by sparser infill or fewer walls; pushes toward tristability
    and lowers the snap barrier
references:
- doi: 10.1098/rspa.2011.0247
  arxiv: null
  title: Multi-stability of free spontaneously curved anisotropic strips
  year: 2011
  resolved: true
- doi: 10.1103/physrevlett.109.114302
  arxiv: '1206.4739'
  title: Nonlinear Geometric Effects in Mechanical Bistable Morphing Structures
  year: 2012
  resolved: true
tags:
- wrap
- lock
- conform
- grasp
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: nearest library brick is tip_bistable (flytrap snap, incl. ''Prestressed
  ribbon snap-pinch cloth cusp''); this is not a restatement of it - tip_bistable
  snaps a two-lobed shell into a pinch, while this brick''s two states are flat versus
  fully wrapped, driven by the strip''s own spontaneous Gaussian curvature, with no
  lobe and no cavity. Not one of the four snap mechanisms the brief excludes. MEASURED
  VALUES: neither source reports a snap force in N or a snap time in ms; both are
  theory papers and in the extracted full text every equation symbol and figure number
  is stripped, so the bifurcation threshold and the Fig.1 sheet dimensions (width,
  thickness, measured radius of curvature) cannot be quoted - only the qualitative
  rules, which are given in parameters. Chen 2012''s experiments are latex rubber
  sheets bonded to a thicker pressure-sensitive adhesive strip (a misfit-strain laminate),
  not prints, so no print evidence on this card. The only FDM slap-bracelet build
  in the hits is ''Design and 3D printing of reconfigurable structures with pre-determined
  switching sequence'' (Shaikh Mohamed Akbar Mohamed Kaiash, DR-NTU, 2020), which
  says FDM and names TPU as the main material, but it carries no DOI and no arXiv
  id, so the reference schema cannot accept it and it therefore appears here as a
  pointer and not in fdm_evidence. bio_scale_mm [80,200] is the nominal size of a
  commercial slap-bracelet strip, not a source-reported number; the sources are dimensionless.
  print_scale_mm [60,150]: long enough to wrap the curved and concave surfaces this
  gripper cleans, short enough to stay inside one fingertip-to-finger envelope; keep
  3+ wall lines so the ribbon springs rather than yields. My own engineering caution,
  not from the sources: PETG has the best elastic limit of the three filaments for
  a set rest curvature, but creeps under sustained wrap, so the rest curvature is
  best printed in (over-curl the toolpath) rather than set by post-bending.'
provenance:
  query: slap bracelet bistable
  seed: s019
  source: openalex
  worker: s019
  batch: 4
---

# Slap bracelet rolled-unrolled snap strip

Organism: none (slap bracelet / steel tape measure, the snap strip itself).

Structure. A long, narrow, thin elastic strip whose stress-free shape already carries a slight double curvature; it has no hinge, only its own bending and stretching stiffness. The theory treats it as infinitely long once the length is about 5-6 times the width, so end effects are secondary.

Function. It rests stably either straight (unrolled) or curled into a loop (rolled), and jumps between them on a small tap, releasing the elastic energy that was stored while it was held in the metastable shape. As a brick it is a ribbon that springs from flat to wrapped around a post, pipe or convex surface and stays wrapped without any held actuator force.

Mechanism. Bistability comes from the competition between bending energy and the stretching energy that a non-zero spontaneous Gaussian curvature forces into the strip. Strips with positive spontaneous Gaussian curvature have two stable minima for any set of elastic moduli, while strips of spontaneous negative curvature only become bistable when spontaneous twist is present and the shear stiffness is low relative to the tensile stiffness. Switching is a large-deformation snap-through over an energy barrier, so the trigger force is small compared with the force needed to keep the strip in the unfavoured state.

Scale: organism 80 to 200 mm; proposed brick 60 to 150 mm.

References:
- Multi-stability of free spontaneously curved anisotropic strips (2011), doi:10.1098/rspa.2011.0247
- Nonlinear Geometric Effects in Mechanical Bistable Morphing Structures (2012), doi:10.1103/physrevlett.109.114302

Notes. Overlap: nearest library brick is tip_bistable (flytrap snap, incl. 'Prestressed ribbon snap-pinch cloth cusp'); this is not a restatement of it - tip_bistable snaps a two-lobed shell into a pinch, while this brick's two states are flat versus fully wrapped, driven by the strip's own spontaneous Gaussian curvature, with no lobe and no cavity. Not one of the four snap mechanisms the brief excludes. MEASURED VALUES: neither source reports a snap force in N or a snap time in ms; both are theory papers and in the extracted full text every equation symbol and figure number is stripped, so the bifurcation threshold and the Fig.1 sheet dimensions (width, thickness, measured radius of curvature) cannot be quoted - only the qualitative rules, which are given in parameters. Chen 2012's experiments are latex rubber sheets bonded to a thicker pressure-sensitive adhesive strip (a misfit-strain laminate), not prints, so no print evidence on this card. The only FDM slap-bracelet build in the hits is 'Design and 3D printing of reconfigurable structures with pre-determined switching sequence' (Shaikh Mohamed Akbar Mohamed Kaiash, DR-NTU, 2020), which says FDM and names TPU as the main material, but it carries no DOI and no arXiv id, so the reference schema cannot accept it and it therefore appears here as a pointer and not in fdm_evidence. bio_scale_mm [80,200] is the nominal size of a commercial slap-bracelet strip, not a source-reported number; the sources are dimensionless. print_scale_mm [60,150]: long enough to wrap the curved and concave surfaces this gripper cleans, short enough to stay inside one fingertip-to-finger envelope; keep 3+ wall lines so the ribbon springs rather than yields. My own engineering caution, not from the sources: PETG has the best elastic limit of the three filaments for a set rest curvature, but creeps under sustained wrap, so the rest curvature is best printed in (over-curl the toolpath) rather than set by post-bending.
