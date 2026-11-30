---
id: blk_claw_penetration_of_hairy_surface_layer
name: Claw penetration of hairy surface layer
organism: Thecadactylus rapicauda (tailless gecko, Phyllodactylidae), digit claws
  on hairy and soft leaves; Podarcis muralis (common wall lizard) on turf and cork
structure: Long, slender, strongly recurved claws that project well beyond the level
  of the soft subdigital pad, so the pad sits in a hollow surrounded by four to five
  hard points. On hairy leaves, turf and cork the surface presents a loose fibrous
  pile over a firm backing, and only the claws reach through it.
function: 'It supplies static clinging on soft, setose or coarse surfaces where the
  adhesive pad cannot get contact: maximum clinging force fell significantly on every
  non-acrylic test surface once claws were removed, and station-holding on a rough
  steep surface fell after even partial claw removal. On smooth acrylic, and at inclines
  of 30 degrees or less, the pad alone was enough and claws barely mattered.'
mechanism: A hard tip with a tiny contact area concentrates the load into a high contact
  pressure, so the pile collapses and the tip pierces it to the backing; withdrawal
  then bends the shaft against the fibre bundle, which is a hooked, strongly directional
  catch. Clinging force falls as measured 3D surface roughness (Sq, area root-mean-square
  height) rises, for clawed and clawless animals alike, but the fall is steeper without
  claws - the claw is what restores grip once asperities outrun the pad. The pad and
  claw are a two-mode system with a mechanical offset between them, not redundant
  devices.
bio_scale_mm:
- 4.0
- 15.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: tip protrusion beyond pad face
  min: 1
  max: 4
  unit: mm
  note: the offset that lets a printed tip reach past a pile; must exceed pile height,
    no value in sources
- name: pile or loose-layer height to penetrate
  min: 0.5
  max: 3
  unit: mm
  note: hairy leaf, turf and cork categories (Naylor 2019, Vaughn 2023); heights not
    reported, proposed for a test matrix
- name: penetrating tip width
  min: 0.2
  max: 1.5
  unit: mm
  note: narrow tips raise contact pressure and friction on interlocking substrates
    (Pamfilie 2023)
- name: tips per pad
  min: 4
  max: 12
  unit: count
  note: lizard manus has five claws per digit row; array density for a printed fingertip
    is proposed
- name: surface roughness Sq the pad still tolerates
  min: 1
  max: 100
  unit: um
  note: Sq (area root-mean-square height) was the reported roughness metric and clinging
    fell as it rose (Naylor 2019); thresholds not given, range proposed
references:
- doi: 10.1093/icb/icz027
  arxiv: null
  title: 'Attachment beyond the adhesive system: the contribution of claws in gecko
    clinging and locomotion.'
  year: 2019
  resolved: true
- doi: 10.1093/iob/obad006
  arxiv: null
  title: Climbing and Clinging of Urban Lizards are Differentially Affected by Morphology,
    Temperature, and Substrate
  year: 2023
  resolved: true
- doi: 10.1016/j.zool.2023.126078
  arxiv: null
  title: 'Get to the point: Claw morphology impacts frictional interactions on rough
    substrates.'
  year: 2023
  resolved: true
tags:
- adhere
- lock
- conform
- grasp
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'This is the mechanism for holding a cloth, sponge or brush medium during wiping:
  stiff printed tips punched through the pile to the backing, with a soft pad in between
  doing the conforming. OVERLAP: mechanistically beside blk_dentate_claw_slot_for_soft_fibres
  and blk_dentate_claw_trap_for_plant_hairs (ladybird claws, insects) and blk_asymmetric_claw_pulvillus_fur_grip,
  but the reptile evidence is different in kind - it quantifies which surfaces need
  claws (all non-acrylic), that partial claw removal already costs station-holding
  on rough, and that pad adhesion degrades with 3D roughness Sq. No source printed
  a version, so both evidence lists are empty; a two-material print (hard PETG/PLA
  tips overmoulded in a TPU pad) is what I propose and confidence reflects that untested
  combination. bio_scale_mm [4,15] mm and print_scale_mm [30,60] mm are scout estimates;
  Vaughn 2023 reports SEM imaging of a claw but the abstract gives no micromorphology
  numbers.'
provenance:
  query: lizard claw clinging rough
  seed: b029
  source: s2
  worker: b029
  batch: 3
---

# Claw penetration of hairy surface layer

Organism: Thecadactylus rapicauda (tailless gecko, Phyllodactylidae), digit claws on hairy and soft leaves; Podarcis muralis (common wall lizard) on turf and cork.

Structure. Long, slender, strongly recurved claws that project well beyond the level of the soft subdigital pad, so the pad sits in a hollow surrounded by four to five hard points. On hairy leaves, turf and cork the surface presents a loose fibrous pile over a firm backing, and only the claws reach through it.

Function. It supplies static clinging on soft, setose or coarse surfaces where the adhesive pad cannot get contact: maximum clinging force fell significantly on every non-acrylic test surface once claws were removed, and station-holding on a rough steep surface fell after even partial claw removal. On smooth acrylic, and at inclines of 30 degrees or less, the pad alone was enough and claws barely mattered.

Mechanism. A hard tip with a tiny contact area concentrates the load into a high contact pressure, so the pile collapses and the tip pierces it to the backing; withdrawal then bends the shaft against the fibre bundle, which is a hooked, strongly directional catch. Clinging force falls as measured 3D surface roughness (Sq, area root-mean-square height) rises, for clawed and clawless animals alike, but the fall is steeper without claws - the claw is what restores grip once asperities outrun the pad. The pad and claw are a two-mode system with a mechanical offset between them, not redundant devices.

Scale: organism 4 to 15 mm; proposed brick 30 to 60 mm.

References:
- Attachment beyond the adhesive system: the contribution of claws in gecko clinging and locomotion. (2019), doi:10.1093/icb/icz027
- Climbing and Clinging of Urban Lizards are Differentially Affected by Morphology, Temperature, and Substrate (2023), doi:10.1093/iob/obad006
- Get to the point: Claw morphology impacts frictional interactions on rough substrates. (2023), doi:10.1016/j.zool.2023.126078

Notes. This is the mechanism for holding a cloth, sponge or brush medium during wiping: stiff printed tips punched through the pile to the backing, with a soft pad in between doing the conforming. OVERLAP: mechanistically beside blk_dentate_claw_slot_for_soft_fibres and blk_dentate_claw_trap_for_plant_hairs (ladybird claws, insects) and blk_asymmetric_claw_pulvillus_fur_grip, but the reptile evidence is different in kind - it quantifies which surfaces need claws (all non-acrylic), that partial claw removal already costs station-holding on rough, and that pad adhesion degrades with 3D roughness Sq. No source printed a version, so both evidence lists are empty; a two-material print (hard PETG/PLA tips overmoulded in a TPU pad) is what I propose and confidence reflects that untested combination. bio_scale_mm [4,15] mm and print_scale_mm [30,60] mm are scout estimates; Vaughn 2023 reports SEM imaging of a claw but the abstract gives no micromorphology numbers.
