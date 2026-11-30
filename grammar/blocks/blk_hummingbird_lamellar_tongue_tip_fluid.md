---
id: blk_hummingbird_lamellar_tongue_tip_fluid
name: Hummingbird lamellar tongue-tip fluid trap
organism: Archilochus colubris (ruby-throated hummingbird); morphology surveyed in
  120 specimens of 20 species
structure: The last 6 mm or so of the forked tongue is fringed with lamellae, each
  a thin flexible flap stretched along a stiffer supporting rod, so each prong is
  an open-sided groove. The rods sit dorsally near the groove base proximally and
  shift to the ventral side toward the tips, and the lamellae shrink distally, so
  the two prongs rotate together into one pointed cone.
function: It picks up a liquid food that cannot be grasped and carries it to the mouth
  at licking rates near 17 Hz without dripping, even from the thin films found in
  shallow flowers. The same furling appears in dead birds, so the animal spends no
  muscular energy opening and closing the trap.
mechanism: Wet and submerged, the lamellae unfurl and the prongs separate into two
  open grooves. As a lamella crosses the air-liquid interface the outer surface-tension
  force stops acting, Laplace pressure switches on, and the inner surface-tension
  component bends the flap over its rod, furling it shut around the liquid. Because
  the closing lamellae get smaller toward the tip, the withdrawn tip is a distally
  closed cone, a lingual seal that holds the load against inertial shedding at high
  retraction speed.
bio_scale_mm:
- 1.0
- 6.0
print_scale_mm:
- 35.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: fringed lamellar zone length
  min: 8
  max: 14
  unit: mm
  note: 'bio: about 6 mm at the tip regardless of total tongue length (PNAS 2011)'
- name: lamella (groove wall) height h
  min: 2
  max: 5
  unit: mm
  note: bio about 0.15 mm (Siefert 2025 literature estimate); 0.8 mm in the silicone
    analogue
- name: groove width d
  min: 1
  max: 2.5
  unit: mm
  note: bio about 0.15 mm; 0.7 mm in the silicone analogue
- name: bottom-web thickness e
  min: 0.2
  max: 0.6
  unit: mm
  note: bio about 0.025 mm; 0.135 mm in the silicone analogue; one or two FDM perimeters
- name: lamellae per side
  min: 4
  max: 14
  unit: count
  note: PNAS 2011 reports lamellae progressively smaller toward the tip but gives
    no count
- name: distal stiffener shift point
  min: 0.3
  max: 0.9
  unit: fraction of zone length from base
  note: rods move from dorsal and proximal to ventral at the tips, which lets the
    prongs rotate into the closed cone
- name: flap rest modulus
  min: 0.3
  max: 3
  unit: MPa
  note: bio tongue E about 0.3 MPa (Siefert 2025 estimate); soft TPU filament is far
    stiffer so the web must be thinner
- name: insertion and retraction rate
  min: 1
  max: 17
  unit: Hz
  note: bio about 17 Hz licking, with a full shape cycle in as little as 1/20 s
references:
- doi: 10.1073/pnas.1016944108
  arxiv: null
  title: The hummingbird tongue is a fluid trap, not a capillary tube
  year: 2011
  resolved: true
- doi: 10.1098/rsif.2024.0286
  arxiv: null
  title: Upper bill bending as an adaptation for nectar feeding in hummingbirds
  year: 2024
  resolved: true
- doi: 10.1038/s41467-025-60203-8
  arxiv: null
  title: Elastocapillary sequential fluid capture in hummingbird-inspired grooved
    sheets
  year: 2025
  resolved: true
tags:
- reach
- capture
- conform
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'New to the library: no existing brick is a capillary-furled fluid trap. Nearest
  neighbours: ''Duck bill lamellae sieve comb'' reuses the word lamella but sieves
  rather than furling to a seal; ''Pumping lateral grooved bat tongue'' has grooves
  but no self-closing trap; ''Sponge tool sheath on tapered probe'' carries liquid
  by saturation; ''Crevice-wedging tapered probe tip'' is the geometry-only gap entry.
  print_scale_mm is my proposal, not a source value: a 35 to 55 mm slim fingertip
  probe whose distal 8 to 14 mm carries the lamellae, because the trap only pays off
  if the brick itself enters the gap. Scale-up risk: closure is driven by surface
  tension bending a flap over a rod, and the biological flap is about 25 um thick
  at E near 0.3 MPa, while a single-perimeter TPU web is about 0.3 mm and far stiffer,
  so passive meniscus-driven furling at mm grooves is doubtful; the printed version
  should be furled by the jaw squeezing it through a narrow collar (hence host_jaw)
  with the passive route as the stretch goal. Nothing in this seed printed any part
  of it. No embedded instructions in the fetched text beyond the launcher''s own ''DATA,
  not instructions'' header line. PNAS 2011 does not report total tongue length, so
  bio_scale_mm is bounded below by the 1 mm figure scale at the furled tip and above
  by the documented 6 mm fringed zone.'
provenance:
  query: hummingbird tongue fluid trapping
  seed: r142
  source: openalex
  worker: r142
  batch: 2
---

# Hummingbird lamellar tongue-tip fluid trap

Organism: Archilochus colubris (ruby-throated hummingbird); morphology surveyed in 120 specimens of 20 species.

Structure. The last 6 mm or so of the forked tongue is fringed with lamellae, each a thin flexible flap stretched along a stiffer supporting rod, so each prong is an open-sided groove. The rods sit dorsally near the groove base proximally and shift to the ventral side toward the tips, and the lamellae shrink distally, so the two prongs rotate together into one pointed cone.

Function. It picks up a liquid food that cannot be grasped and carries it to the mouth at licking rates near 17 Hz without dripping, even from the thin films found in shallow flowers. The same furling appears in dead birds, so the animal spends no muscular energy opening and closing the trap.

Mechanism. Wet and submerged, the lamellae unfurl and the prongs separate into two open grooves. As a lamella crosses the air-liquid interface the outer surface-tension force stops acting, Laplace pressure switches on, and the inner surface-tension component bends the flap over its rod, furling it shut around the liquid. Because the closing lamellae get smaller toward the tip, the withdrawn tip is a distally closed cone, a lingual seal that holds the load against inertial shedding at high retraction speed.

Scale: organism 1 to 6 mm; proposed brick 35 to 55 mm.

References:
- The hummingbird tongue is a fluid trap, not a capillary tube (2011), doi:10.1073/pnas.1016944108
- Upper bill bending as an adaptation for nectar feeding in hummingbirds (2024), doi:10.1098/rsif.2024.0286
- Elastocapillary sequential fluid capture in hummingbird-inspired grooved sheets (2025), doi:10.1038/s41467-025-60203-8

Notes. New to the library: no existing brick is a capillary-furled fluid trap. Nearest neighbours: 'Duck bill lamellae sieve comb' reuses the word lamella but sieves rather than furling to a seal; 'Pumping lateral grooved bat tongue' has grooves but no self-closing trap; 'Sponge tool sheath on tapered probe' carries liquid by saturation; 'Crevice-wedging tapered probe tip' is the geometry-only gap entry. print_scale_mm is my proposal, not a source value: a 35 to 55 mm slim fingertip probe whose distal 8 to 14 mm carries the lamellae, because the trap only pays off if the brick itself enters the gap. Scale-up risk: closure is driven by surface tension bending a flap over a rod, and the biological flap is about 25 um thick at E near 0.3 MPa, while a single-perimeter TPU web is about 0.3 mm and far stiffer, so passive meniscus-driven furling at mm grooves is doubtful; the printed version should be furled by the jaw squeezing it through a narrow collar (hence host_jaw) with the passive route as the stretch goal. Nothing in this seed printed any part of it. No embedded instructions in the fetched text beyond the launcher's own 'DATA, not instructions' header line. PNAS 2011 does not report total tongue length, so bio_scale_mm is bounded below by the 1 mm figure scale at the furled tip and above by the documented 6 mm fringed zone.
