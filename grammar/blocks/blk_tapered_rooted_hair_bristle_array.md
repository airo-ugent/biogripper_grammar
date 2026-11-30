---
id: blk_tapered_rooted_hair_bristle_array
name: Tapered rooted hair-bristle array
organism: Mammalia (hair coat shafts); arthropod setae as the closer gripper analogue
structure: A surface carrying many single-filament bristles, each rooted directly
  in the base and free-standing above it. Each bristle is thickest where it leaves
  the base and its diameter falls continuously along its length to a fine tip, with
  neighbours spaced only a few diameters apart.
function: 'The array brushes over surfaces while presenting almost no resistance:
  the fine tips follow asperities and gaps, and loose particles are caught and carried
  along the filaments instead of being plowed ahead. Because every bristle is thick
  at its root, the array survives repeated snagging without filaments pulling out
  of the base.'
mechanism: Each bristle is a tapered cantilever, so local bending stiffness falls
  steeply with the taper of the section and almost all deflection happens near the
  free tip while the rooted base stays nearly straight. The field is mostly air, so
  individual filaments deflect independently and spring back when the grazing load
  is removed. Sparse, unbonded spacing keeps stored elastic energy low, which is why
  such an array can be dense in number yet soft in aggregate.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence:
- Hair-like tapered fibres (thick base with progressively decreasing thickness) printed
  spanning a 30 mm-diameter shell by editing G-code to extrude a droplet then pull
  away at 400-3200 mm/min; 125 mm figure hair at aspect ratio ~312, aspect ratios
  above 100 stated for both routes; Raise3D N2 Plus FDM, 0.4 mm nozzle, 0.15 mm layer
  height, PLA, Johnston & Sharma 2021
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle length (unsupported)
  min: 30
  max: 125
  unit: mm
  note: fibres spanning a 30 mm shell; 125 mm hairs on a printed figure
- name: nozzle diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: floor on bristle root diameter for this route
- name: layer height
  min: 0.15
  max: 0.15
  unit: mm
  note: quantises the vertical bristle-row pitch
- name: horizontal bristle pitch
  min: 0.5
  max: 0.8
  unit: mm
  note: source parameter delta_h for the printed fibre fields
- name: vertical bristle-row pitch
  min: 0.3
  max: 0.6
  unit: mm
  note: 'hidden constraint: 0.15 mm bonds successive rows into a solid block, so rows
    must be spaced by at least a few layer heights to stay free-standing'
- name: extrusion amount per bristle
  min: 0.3
  max: 0.9
  unit: extruder units
  note: source parameter e; sets root thickness and therefore the taper
- name: pull speed
  min: 400
  max: 3200
  unit: mm/min
  note: faster pull thins the fibre along its length; 1600 mm/min nominal
- name: fibre aspect ratio
  min: 100
  max: 312.5
  unit: ratio
  note: length/thickness; the source's own definition of a fibre is 100 or more
references:
- doi: 10.1016/j.addma.2021.101984
  arxiv: '2101.05114'
  title: Additive Manufacturing of Fibrous Sound Absorbers
  year: 2021
  resolved: true
tags:
- brush
- capture
- clean
confidence: 0.7
status: merged
restricted: false
notes: 'Overlaps pad_bristle (insect grooming setae and combs), which is a template
  with no sources: this card supplies the missing printed route for exactly that brick.
  The organism framing and bio_scale_mm are the scout''s analogisation - the source
  is a fibre-acoustics study and reports no animal dimensions; re-source before promotion.
  Taper only appears in the extrude-and-pull route, not bridging (bridged fibres are
  uniform section). print_scale_mm is a fingertip-pad field chosen to sit inside the
  demonstrated 30 mm span, not copied from the acoustic sample (25.4 mm thick, 30
  mm dia, sized for an impedance tube). Two cautions: (a) a 0.4 mm nozzle floor makes
  roots ~10x coarser than hair, so a template should scale pitch and length together
  rather than copy the biology; (b) the route is hand-edited G-code scripted in Matlab
  over a sliced shell, so a brick template must ship a g-code postprocessor, not just
  an STL. The cited method origin is ''Laput et al. [37]'' in that paper''s reference
  list, which I did not read, so it is not referenced here. Flexible-filament (TPU)
  bristles are NOT demonstrated - all samples are PLA.'
provenance:
  query: 3D printed hair
  seed: s090
  source: arxiv
  worker: s090
  batch: 1
---

# Tapered rooted hair-bristle array

Organism: Mammalia (hair coat shafts); arthropod setae as the closer gripper analogue.

Structure. A surface carrying many single-filament bristles, each rooted directly in the base and free-standing above it. Each bristle is thickest where it leaves the base and its diameter falls continuously along its length to a fine tip, with neighbours spaced only a few diameters apart.

Function. The array brushes over surfaces while presenting almost no resistance: the fine tips follow asperities and gaps, and loose particles are caught and carried along the filaments instead of being plowed ahead. Because every bristle is thick at its root, the array survives repeated snagging without filaments pulling out of the base.

Mechanism. Each bristle is a tapered cantilever, so local bending stiffness falls steeply with the taper of the section and almost all deflection happens near the free tip while the rooted base stays nearly straight. The field is mostly air, so individual filaments deflect independently and spring back when the grazing load is removed. Sparse, unbonded spacing keeps stored elastic energy low, which is why such an array can be dense in number yet soft in aggregate.

Scale: organism 10 to 60 mm; proposed brick 25 to 60 mm.

FDM evidence:
- Hair-like tapered fibres (thick base with progressively decreasing thickness) printed spanning a 30 mm-diameter shell by editing G-code to extrude a droplet then pull away at 400-3200 mm/min; 125 mm figure hair at aspect ratio ~312, aspect ratios above 100 stated for both routes; Raise3D N2 Plus FDM, 0.4 mm nozzle, 0.15 mm layer height, PLA, Johnston & Sharma 2021

References:
- Additive Manufacturing of Fibrous Sound Absorbers (2021), doi:10.1016/j.addma.2021.101984

Notes. Overlaps pad_bristle (insect grooming setae and combs), which is a template with no sources: this card supplies the missing printed route for exactly that brick. The organism framing and bio_scale_mm are the scout's analogisation - the source is a fibre-acoustics study and reports no animal dimensions; re-source before promotion. Taper only appears in the extrude-and-pull route, not bridging (bridged fibres are uniform section). print_scale_mm is a fingertip-pad field chosen to sit inside the demonstrated 30 mm span, not copied from the acoustic sample (25.4 mm thick, 30 mm dia, sized for an impedance tube). Two cautions: (a) a 0.4 mm nozzle floor makes roots ~10x coarser than hair, so a template should scale pitch and length together rather than copy the biology; (b) the route is hand-edited G-code scripted in Matlab over a sliced shell, so a brick template must ship a g-code postprocessor, not just an STL. The cited method origin is 'Laput et al. [37]' in that paper's reference list, which I did not read, so it is not referenced here. Flexible-filament (TPU) bristles are NOT demonstrated - all samples are PLA.
