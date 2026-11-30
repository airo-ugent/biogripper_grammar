---
id: blk_back_tilted_trailing_carry_of_a_load
name: Back-tilted trailing carry of a load
organism: Atta vollenweideri (grass-cutting ant), with Formica rufa and Messor barbarus
  as the comparative carriers
structure: The mandibles pinch one end of a grass fragment up to six times body length
  and hold it as a single forward grip, while the fragment rises backwards over the
  thorax and gaster on a neck joint that sets its steepness. The pinch is across a
  narrow strip about 2 mm wide on a 2 mm-wide fragment, so the whole lamina cantilevers
  behind the animal.
function: It lets a 5 mg worker transport a 5 mg fragment without toppling, because
  the projection of the combined centre of mass stays inside the polygon of supporting
  legs. If the ant neither tilted the fragment differently nor overlapped its steps
  it would be less stable and more likely to fall.
mechanism: 'Rotating a long load into a steeper trailing cant moves its mass backwards
  toward the hind legs: Moll 2013 measured 38.6 deg for short fragments and 49.0 deg
  for long ones, and found ants with long fragments fall backwards while ants with
  short ones fall forwards or sideways. The available margin is only about 2 mm (mean
  tripod incircle radius 1.97 mm), so millimetres of centre-of-mass shift decide it,
  and stability is bought with gait overlap, clinging hind legs and slower running.
  For a printed media holder this reads as geometry: grip the cloth on one edge close
  to the mount and let the pad trail back at a fixed cant so the wipe stroke pulls
  along the media instead of peeling it out of the grip.'
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 40.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: carry_cant_angle
  min: 38.6
  max: 49.0
  unit: deg
  note: mean fragment angle to the substrate, short (38.6 plus/minus 11.2) vs long
    (49.0 plus/minus 7.3) loads; longer media held steeper. Source also swept 0-90
    deg in simulation.
- name: trailing_media_length
  min: 15.0
  max: 60.0
  unit: mm
  note: tested 15 and 30 mm fragments; field fragments about 5-60 mm, of which 5-35
    mm were carried by 3.5-5.5 mg workers
- name: grip_strip_width
  min: 2.0
  max: 2.0
  unit: mm
  note: the pinch width, held constant across both fragment lengths; the printed grip
    lip should stay a narrow edge, not a broad clamp
- name: media_to_body_mass_ratio
  min: 0.9
  max: 1.4
  unit: '-'
  note: 5.0 mg fragment on ants of 3.5-5.5 mg; the pad and cloth may outweigh the
    finger
- name: static_stability_margin
  min: 0.0
  max: 1.97
  unit: mm
  note: distance from total centre of mass to the edge of the support polygon; stable
    at 0 or more, ceiling set by the mean tripod incircle radius 1.97 plus/minus 0.12
    mm
- name: media_to_body_length_ratio
  min: 2.0
  max: 8.0
  unit: '-'
  note: 15-30 mm load on a 5.0-7.6 mm body (extended gaster), the ratio that forces
    the steep cant
- name: body_com_standoff_from_grip
  min: 2.4
  max: 2.7
  unit: mm
  note: from the source allometry dCoMa = 1.69 * mass^0.28 mm (mass in mg) evaluated
    at 3.5-5.5 mg; tells how far forward the grip sits ahead of the body mass
references:
- doi: 10.1371/journal.pone.0052816
  arxiv: null
  title: 'How Load-Carrying Ants Avoid Falling Over: Mechanical Stability during Foraging
    in Atta vollenweideri Grass-Cutting Ants'
  year: 2013
  resolved: true
- doi: 10.1242/jeb.249350
  arxiv: null
  title: Walking kinematics of ants carrying food in the mandibles versus gaster
  year: 2024
  resolved: true
- doi: 10.1242/jeb.205690
  arxiv: null
  title: 'Walking kinematics in the polymorphic seed harvester ant Messor barbarus:
    influence of body size and load carriage'
  year: 2019
  resolved: true
- doi: 10.1086/316646
  arxiv: null
  title: The Ponerine AntPachycondyla (=Ophthalmopone) berthoudiForel Carries Loads
    Economically
  year: 1999
  resolved: true
tags:
- wipe
- clean
- grasp
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: no library brick covers the pose of a carried medium; nearest are
  ''Corner-steered taxel-array wipe pad'' and ''Sponge tool sheath on tapered probe''
  (both about the holder, not the cant) and ''Human palm shear-sensing wipe pad''.
  bio_scale_mm is the carry assembly, not an organ: 5.0-7.6 mm body length with extended
  gaster and 15-60 mm fragments, both reported in Moll 2013; the paper gives no mandible
  length. print_scale_mm 40-140 mm chosen as the trailing length of a microfibre wipe
  patch clipped by a fingertip block, with the same 2:1 to 8:1 media-to-holder length
  ratio the ant holds. A cant angle of 38-49 deg from the wiping surface is a printable
  draft, no assembly jig needed; adjustable cant would need a neck pivot plus servo
  or tendon, which the source does not build (it measured head tilt passively with
  an 18.04 N/m tungsten beam). Secondary transfer, unverified as a brick: Bouisset
  2024 found mandibular carriage makes Formica rufa posture more erect but jerkier
  (larger vertical centre-of-mass oscillation), and Merienne 2019 found loaded Messor
  barbarus cling with the hind legs because they move too slowly for dynamic stability,
  i.e. a trailing auxiliary contact foot could widen the support polygon of a loaded
  wiping finger; Duncan 1999 gives the carriage economy (laden running 136.1 vs unladen
  165.9 J kg-1 m-1, load carriage about 40 percent of body carriage per unit mass)
  as the reason to carry the media rather than drag it.'
provenance:
  query: ant mandible load carrying
  seed: m019
  source: openalex
  worker: m019
  batch: 3
---

# Back-tilted trailing carry of a load

Organism: Atta vollenweideri (grass-cutting ant), with Formica rufa and Messor barbarus as the comparative carriers.

Structure. The mandibles pinch one end of a grass fragment up to six times body length and hold it as a single forward grip, while the fragment rises backwards over the thorax and gaster on a neck joint that sets its steepness. The pinch is across a narrow strip about 2 mm wide on a 2 mm-wide fragment, so the whole lamina cantilevers behind the animal.

Function. It lets a 5 mg worker transport a 5 mg fragment without toppling, because the projection of the combined centre of mass stays inside the polygon of supporting legs. If the ant neither tilted the fragment differently nor overlapped its steps it would be less stable and more likely to fall.

Mechanism. Rotating a long load into a steeper trailing cant moves its mass backwards toward the hind legs: Moll 2013 measured 38.6 deg for short fragments and 49.0 deg for long ones, and found ants with long fragments fall backwards while ants with short ones fall forwards or sideways. The available margin is only about 2 mm (mean tripod incircle radius 1.97 mm), so millimetres of centre-of-mass shift decide it, and stability is bought with gait overlap, clinging hind legs and slower running. For a printed media holder this reads as geometry: grip the cloth on one edge close to the mount and let the pad trail back at a fixed cant so the wipe stroke pulls along the media instead of peeling it out of the grip.

Scale: organism 5 to 60 mm; proposed brick 40 to 140 mm.

References:
- How Load-Carrying Ants Avoid Falling Over: Mechanical Stability during Foraging in Atta vollenweideri Grass-Cutting Ants (2013), doi:10.1371/journal.pone.0052816
- Walking kinematics of ants carrying food in the mandibles versus gaster (2024), doi:10.1242/jeb.249350
- Walking kinematics in the polymorphic seed harvester ant Messor barbarus: influence of body size and load carriage (2019), doi:10.1242/jeb.205690
- The Ponerine AntPachycondyla (=Ophthalmopone) berthoudiForel Carries Loads Economically (1999), doi:10.1086/316646

Notes. Overlap: no library brick covers the pose of a carried medium; nearest are 'Corner-steered taxel-array wipe pad' and 'Sponge tool sheath on tapered probe' (both about the holder, not the cant) and 'Human palm shear-sensing wipe pad'. bio_scale_mm is the carry assembly, not an organ: 5.0-7.6 mm body length with extended gaster and 15-60 mm fragments, both reported in Moll 2013; the paper gives no mandible length. print_scale_mm 40-140 mm chosen as the trailing length of a microfibre wipe patch clipped by a fingertip block, with the same 2:1 to 8:1 media-to-holder length ratio the ant holds. A cant angle of 38-49 deg from the wiping surface is a printable draft, no assembly jig needed; adjustable cant would need a neck pivot plus servo or tendon, which the source does not build (it measured head tilt passively with an 18.04 N/m tungsten beam). Secondary transfer, unverified as a brick: Bouisset 2024 found mandibular carriage makes Formica rufa posture more erect but jerkier (larger vertical centre-of-mass oscillation), and Merienne 2019 found loaded Messor barbarus cling with the hind legs because they move too slowly for dynamic stability, i.e. a trailing auxiliary contact foot could widen the support polygon of a loaded wiping finger; Duncan 1999 gives the carriage economy (laden running 136.1 vs unladen 165.9 J kg-1 m-1, load carriage about 40 percent of body carriage per unit mass) as the reason to carry the media rather than drag it.
