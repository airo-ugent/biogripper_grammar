---
id: blk_sub_millimetre_printed_flexure_hinge
name: Sub-millimetre printed flexure hinge
organism: None - engineered hinge; the source frames it as muscle-inspired, citing
  human skeletal-muscle contraction and distributed finger actuation, and names no
  other taxon
structure: A 0.5 mm-thick flexural web joining rigid end plates in a zig-zag column
  27.5 mm tall with a fold angle of 113 degrees, printed from a powder of thermoplastic
  polyurethane blended with 50 wt percent (about 12.7 vol percent) spherical Nd2Fe14B
  microparticles.
function: No organism is studied; in the actuator the hinge is the only compliance,
  so it lets one printed body shorten axially in a magnetic field, push or pull loads,
  and lift 50 g - between about 23 and 32 times its own 1.57 g mass - for at least
  50 cycles without damage.
mechanism: 'Magnetic torque acts on the whole magnetised body but strain concentrates
  in the thin webs while the thicker plates stay rigid, so the hinge folds and unfolds
  reversibly at fields of 300 to 500 mT. Stiffness is programmed during printing rather
  than by assembly: raising the laser-energy scale from 1.0 to 3.0 densifies the layers
  and cuts porosity, taking tensile strength from 0.28 to 0.99 MPa while elongation
  at break stays at 30 to 45 percent, so one powder bed yields a locally soft and
  locally stiff part. Distributed compliance along a chain of such webs is what gives
  the axial contraction that discrete rigid joints cannot.'
bio_scale_mm:
- 0.5
- 27.5
print_scale_mm:
- 10.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Zig-zag flexure-hinge actuators with 0.5 mm hinges, TPU + 50 wt percent Nd2Fe14B
  powder composite (Sinterit Flexa Grey), laser powder bed fusion on a Sinterit Lisa
  Pro, Khan et al. 2026
- Actuator test holder and non-magnetic anisotropic-friction feet, hard-tough black
  resin eSun H200, Prusa SL1s resin printer, Khan et al. 2026
- Tube used for the internal anchoring test, UV resin print, Khan et al. 2026
actuation:
- other
- passive
parameters:
- name: hinge_thickness
  min: 0.5
  max: 1.2
  unit: mm
  note: 0.5 mm printed in powder bed; on an FDM machine I would treat 0.8-1.2 mm (two
    to three perimeters of a 0.4 mm nozzle) as the reachable floor
- name: hinge_fold_angle
  min: 90
  max: 113
  unit: degrees
  note: beta = 113 degrees in the as-designed zig-zag column
- name: column_height
  min: 27.5
  max: 27.5
  unit: mm
  note: elongated actuator total height between the two end plates
- name: print_energy_scale
  min: 1.0
  max: 3.0
  unit: dimensionless (vendor setting)
  note: the design variable that grades stiffness; no joule or watt mapping is given
- name: tensile_strength
  min: 0.28
  max: 0.99
  unit: MPa
  note: spans the energy range; a 3.5x stiffness window from print settings alone
- name: elongation_at_break
  min: 30
  max: 45
  unit: percent
  note: elasticity is preserved while stiffness is raised, which is the unusual part
- name: drive_field
  min: 300
  max: 500
  unit: mT
  note: source drive level; not reproducible in a passive or servo brick
- name: payload
  min: 20
  max: 50
  unit: g
  note: suspended loads lifted by the 1.57 g actuator
references:
- doi: 10.1088/1361-665x/ae8cc7
  arxiv: '2604.18090'
  title: Muscle-inspired magnetic actuators that push, pull, crawl, and grasp
  year: 2026
  resolved: true
tags:
- stiffen
- conform
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'Deliberately carded with an empty fdm_evidence list: the process is laser
  powder bed fusion of a TPU/magnet powder (Sinterit Lisa Pro) and the drive is a
  magnetic field, so neither meets the FDM-and-servo/passive rules; only the geometry,
  the sub-millimetre wall scale, and the idea of grading a compliant hinge''s stiffness
  through print parameters transfer (infill, wall count, and orientation on an FDM
  machine). Overlaps the same flexure cluster as my first card and blk_graded_density_printed_joint_carrier
  (stiffness grading inside one printed carrier, which is the transferable concept
  here). bio_scale_mm carries the as-printed 0.5 mm web to the 27.5 mm column because
  no organism is measured; print_scale_mm is my proposal for an FDM TPU version of
  the same hinge chain at finger-segment scale. Doubt: the paper cites supplementary
  figures and tables for hinge lengths, spacing and diameters that are not in the
  extract, so most of the geometry I did use came from the main text; ''laser-energy
  scale'' is vendor-specific.'
provenance:
  query: TPU flexure
  seed: t002
  source: arxiv
  worker: t002
  batch: 2
---

# Sub-millimetre printed flexure hinge

Organism: None - engineered hinge; the source frames it as muscle-inspired, citing human skeletal-muscle contraction and distributed finger actuation, and names no other taxon.

Structure. A 0.5 mm-thick flexural web joining rigid end plates in a zig-zag column 27.5 mm tall with a fold angle of 113 degrees, printed from a powder of thermoplastic polyurethane blended with 50 wt percent (about 12.7 vol percent) spherical Nd2Fe14B microparticles.

Function. No organism is studied; in the actuator the hinge is the only compliance, so it lets one printed body shorten axially in a magnetic field, push or pull loads, and lift 50 g - between about 23 and 32 times its own 1.57 g mass - for at least 50 cycles without damage.

Mechanism. Magnetic torque acts on the whole magnetised body but strain concentrates in the thin webs while the thicker plates stay rigid, so the hinge folds and unfolds reversibly at fields of 300 to 500 mT. Stiffness is programmed during printing rather than by assembly: raising the laser-energy scale from 1.0 to 3.0 densifies the layers and cuts porosity, taking tensile strength from 0.28 to 0.99 MPa while elongation at break stays at 30 to 45 percent, so one powder bed yields a locally soft and locally stiff part. Distributed compliance along a chain of such webs is what gives the axial contraction that discrete rigid joints cannot.

Scale: organism 0.5 to 27.5 mm; proposed brick 10 to 60 mm.

Other print evidence (not FDM):
- Zig-zag flexure-hinge actuators with 0.5 mm hinges, TPU + 50 wt percent Nd2Fe14B powder composite (Sinterit Flexa Grey), laser powder bed fusion on a Sinterit Lisa Pro, Khan et al. 2026
- Actuator test holder and non-magnetic anisotropic-friction feet, hard-tough black resin eSun H200, Prusa SL1s resin printer, Khan et al. 2026
- Tube used for the internal anchoring test, UV resin print, Khan et al. 2026

References:
- Muscle-inspired magnetic actuators that push, pull, crawl, and grasp (2026), doi:10.1088/1361-665x/ae8cc7

Notes. Deliberately carded with an empty fdm_evidence list: the process is laser powder bed fusion of a TPU/magnet powder (Sinterit Lisa Pro) and the drive is a magnetic field, so neither meets the FDM-and-servo/passive rules; only the geometry, the sub-millimetre wall scale, and the idea of grading a compliant hinge's stiffness through print parameters transfer (infill, wall count, and orientation on an FDM machine). Overlaps the same flexure cluster as my first card and blk_graded_density_printed_joint_carrier (stiffness grading inside one printed carrier, which is the transferable concept here). bio_scale_mm carries the as-printed 0.5 mm web to the 27.5 mm column because no organism is measured; print_scale_mm is my proposal for an FDM TPU version of the same hinge chain at finger-segment scale. Doubt: the paper cites supplementary figures and tables for hinge lengths, spacing and diameters that are not in the extract, so most of the geometry I did use came from the main text; 'laser-energy scale' is vendor-specific.
