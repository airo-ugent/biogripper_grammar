---
id: blk_radial_expansion_burrow_anchor_2
name: Radial-expansion burrow anchor
organism: Lumbricus terrestris (common earthworm)
structure: A pressurised fluid cavity wrapped by a tensioned muscular body wall, so
  a segment made shorter and fatter by circular muscle bears directly on the burrow
  wall over a band a few segments long. The wall is nearly constant volume and its
  fibres are laid in crossed helices, which is what converts muscle shortening into
  outward bearing.
function: It supplies both the heavy push that cracks and widens soil crevices and
  the light steady load that anchors the animal while another part of the body works.
  Measured absolute pushes run from about 0.05 N in a hatchling to 0.9 N in an adult,
  which for the hatchling is five hundred times its own body weight.
mechanism: 'Because the cavity is essentially incompressible, shortening along the
  axis must appear as an increase in diameter, and the resulting normal force compacts
  or fractures the surrounding medium. Peak radial expansion force scales as 0.32·mb^0.43
  N and axial elongation as 0.26·mb^0.47 N (mb in grams), while the ordinary anchoring
  force inside an existing burrow is 0.04·mb^0.45 N: enlarging takes almost eight
  times what holding takes, so a gripping brick needs far more force to open a passage
  than to stay put. Longer and thinner body proportions give a mature worm about 117%
  more mechanical advantage in radial expansion than a juvenile at the same mass (Kurth
  & Kier 2014), i.e. slenderness buys expansion force, and a printed anchor should
  keep the bulged zone short and its wall thick rather than long and thin.'
bio_scale_mm:
- 4.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- TPU bellows body with reconfigurable fins that self-lock against corrugated pipe
  ridges, printing process unstated, Luedtke 2025
- pneumatically expanded segmental body with 3D-printed casing carrying protruding
  setae, process unstated, Ge 2019
actuation:
- tendon
- host_jaw
- passive
parameters:
- name: peak radial force (bio)
  min: 0.05
  max: 0.9
  unit: N
  note: 0.32·mb^0.43 N over mb 0.012-8.9 g (Quillin 2000)
- name: holding radial force (bio)
  min: 0.01
  max: 0.11
  unit: N
  note: 0.04·mb^0.45 N; roughly eight times below peak, so holding a pad against a
    surface is cheap and opening a passage is not
- name: petal count
  min: 3
  max: 6
  unit: count
  note: 'proposed for a slit sleeve: odd counts keep opposite pairs from fouling each
    other'
- name: taper half-angle
  min: 5
  max: 15
  unit: deg
  note: proposed; below the TPU-on-PETG friction angle the plug self-locks and the
    tendon can be released
- name: radial travel
  min: 1
  max: 6
  unit: mm
  note: proposed, to bridge tolerance between a printed pad and a bore
- name: sleeve wall thickness
  min: 1.5
  max: 4
  unit: mm
  note: proposed; the wall carries the bending that the worm carries with pressure
- name: target bore
  min: 20
  max: 45
  unit: mm
  note: proposed to match the pipe and concave-bowl targets while the brick stays
    inside a 150 mm print
- name: force scaling exponent
  min: 0.43
  max: 0.47
  unit: dimensionless (force vs mass)
  note: 'measured by Quillin 2000, well below the 2/3 of geometric similarity: useful
    for sizing one brick for a range of loads'
references:
- doi: 10.1242/jeb.203.18.2757
  arxiv: null
  title: Ontogenetic Scaling of Burrowing Forces in the Earthworm Lumbricus Terrestris
  year: 2000
  resolved: true
- doi: 10.1242/jeb.098137
  arxiv: null
  title: Scaling of the hydrostatic skeleton in the earthworm Lumbricus terrestris
  year: 2014
  resolved: true
- doi: 10.1242/jeb.056549
  arxiv: null
  title: The diversity of hydrostatic skeletons
  year: 2012
  resolved: true
- doi: 10.1109/tmech.2025.3569475
  arxiv: null
  title: A 3D-Printed Worm-Like Robot for Corrugated Pipes Using Anisotropic Fins
  year: 2025
  resolved: true
- doi: 10.1088/1748-3190/aae7bb
  arxiv: null
  title: An earthworm-inspired friction-controlled soft robot capable of bidirectional
    locomotion
  year: 2019
  resolved: true
- doi: 10.1242/jeb.167759
  arxiv: null
  title: Kinematics of burrowing by peristalsis in granular sands
  year: 2018
  resolved: true
tags:
- reach
- lock
- conform
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Distinct from every promoted brick: blk_beaded_string and jamming_string stiffen
  the whole chain, whereas this is a switched local normal force, and it is the brick
  that keeps a wiping pad flush on the inside of a pipe or a concave bowl (targets
  S3 and S2) with the anchor holding the load instead of the tendon. It overlaps the
  stiffness-switching class cards on fibre and layer jamming in that both hold a pose
  by a normal force; the difference is that jamming needs a confined media column
  while this needs only a self-locking taper. No printed version of an expanding anchor
  appeared in what I read, so fdm_evidence is empty and criterion 1 rests on a mechanical
  argument: a 2-3 mm TPU 95A petal sleeve over a 10 deg tapered plug needs well under
  2 N of tendon pull to bear a few newtons on a bore wall, and the FDM flexure and
  tendon papers in this batch measured 15.5 N and 19.47 N working tendon loads (Kulasekera
  2025, Yang 2026), so the force budget is not the risk, the print orientation of
  the slit hinges is. Luedtke 2025 characterised the stress-strain of its printed
  TPU and used it to size bellows and fin stiffness by FEA, which is the route to
  copy here. The host_jaw entry is my proposal: the gripper''s own closing stroke
  can drive the plug. bio_scale_mm from the 4-8 mm body diameter implied by Quillin''s
  8.9 g adult; the bulged band spans a few segments.'
provenance:
  query: earthworm burrowing peristalsis
  seed: s137
  source: crossref
  worker: s137
  batch: 1
---

# Radial-expansion burrow anchor

Organism: Lumbricus terrestris (common earthworm).

Structure. A pressurised fluid cavity wrapped by a tensioned muscular body wall, so a segment made shorter and fatter by circular muscle bears directly on the burrow wall over a band a few segments long. The wall is nearly constant volume and its fibres are laid in crossed helices, which is what converts muscle shortening into outward bearing.

Function. It supplies both the heavy push that cracks and widens soil crevices and the light steady load that anchors the animal while another part of the body works. Measured absolute pushes run from about 0.05 N in a hatchling to 0.9 N in an adult, which for the hatchling is five hundred times its own body weight.

Mechanism. Because the cavity is essentially incompressible, shortening along the axis must appear as an increase in diameter, and the resulting normal force compacts or fractures the surrounding medium. Peak radial expansion force scales as 0.32·mb^0.43 N and axial elongation as 0.26·mb^0.47 N (mb in grams), while the ordinary anchoring force inside an existing burrow is 0.04·mb^0.45 N: enlarging takes almost eight times what holding takes, so a gripping brick needs far more force to open a passage than to stay put. Longer and thinner body proportions give a mature worm about 117% more mechanical advantage in radial expansion than a juvenile at the same mass (Kurth & Kier 2014), i.e. slenderness buys expansion force, and a printed anchor should keep the bulged zone short and its wall thick rather than long and thin.

Scale: organism 4 to 20 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- TPU bellows body with reconfigurable fins that self-lock against corrugated pipe ridges, printing process unstated, Luedtke 2025
- pneumatically expanded segmental body with 3D-printed casing carrying protruding setae, process unstated, Ge 2019

References:
- Ontogenetic Scaling of Burrowing Forces in the Earthworm Lumbricus Terrestris (2000), doi:10.1242/jeb.203.18.2757
- Scaling of the hydrostatic skeleton in the earthworm Lumbricus terrestris (2014), doi:10.1242/jeb.098137
- The diversity of hydrostatic skeletons (2012), doi:10.1242/jeb.056549
- A 3D-Printed Worm-Like Robot for Corrugated Pipes Using Anisotropic Fins (2025), doi:10.1109/tmech.2025.3569475
- An earthworm-inspired friction-controlled soft robot capable of bidirectional locomotion (2019), doi:10.1088/1748-3190/aae7bb
- Kinematics of burrowing by peristalsis in granular sands (2018), doi:10.1242/jeb.167759

Notes. Distinct from every promoted brick: blk_beaded_string and jamming_string stiffen the whole chain, whereas this is a switched local normal force, and it is the brick that keeps a wiping pad flush on the inside of a pipe or a concave bowl (targets S3 and S2) with the anchor holding the load instead of the tendon. It overlaps the stiffness-switching class cards on fibre and layer jamming in that both hold a pose by a normal force; the difference is that jamming needs a confined media column while this needs only a self-locking taper. No printed version of an expanding anchor appeared in what I read, so fdm_evidence is empty and criterion 1 rests on a mechanical argument: a 2-3 mm TPU 95A petal sleeve over a 10 deg tapered plug needs well under 2 N of tendon pull to bear a few newtons on a bore wall, and the FDM flexure and tendon papers in this batch measured 15.5 N and 19.47 N working tendon loads (Kulasekera 2025, Yang 2026), so the force budget is not the risk, the print orientation of the slit hinges is. Luedtke 2025 characterised the stress-strain of its printed TPU and used it to size bellows and fin stiffness by FEA, which is the route to copy here. The host_jaw entry is my proposal: the gripper's own closing stroke can drive the plug. bio_scale_mm from the 4-8 mm body diameter implied by Quillin's 8.9 g adult; the bulged band spans a few segments.
