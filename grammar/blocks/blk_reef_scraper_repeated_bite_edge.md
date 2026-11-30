---
id: blk_reef_scraper_repeated_bite_edge
name: Reef scraper repeated bite edge
organism: Parrotfishes (Scarinae) and surgeonfishes (Acanthuridae) reef scrapers
structure: A hard scraping edge at the front of the mouth, carried on jaws that are
  pushed forward so the edge meets the surface square-on while the swimming body supplies
  the drive.
function: It takes a thin layer of surface material off the substrate in each bite.
  Removal rate is highest on shallow flat habitat and rises both with body size and
  when the fish feeds in a pair rather than alone.
mechanism: The edge is loaded in shear as the bite is walked forward across the surface,
  so material fails at its interface instead of being pulled off by adhesion. Repeating
  a shallow stroke at rate, rather than digging one deep bite, is what makes removal
  scale with size, which is why the brick translation is a short-stroke rake that
  the host jaw advances.
bio_scale_mm:
- 8.0
- 60.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: edge_rake_deg
  min: 15.0
  max: 60.0
  unit: deg
  note: angle of the scraping edge to the surface; proposed, the seen source gives
    no anatomy
- name: bite_stroke_mm
  min: 1.0
  max: 6.0
  unit: mm
  note: surface advance per stroke before the jaw reopens; proposed
- name: bite_rate_hz
  min: 0.5
  max: 3.0
  unit: Hz
  note: strokes per second. The source supports only the DIRECTION of this trend (rate
    rises with body size and in paired feeding), never a value
- name: lip_width_mm
  min: 8.0
  max: 30.0
  unit: mm
  note: engaged edge width, scaled up with gripper size the way the source scales
    it up with body size; values proposed
- name: edge_radius_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: a sharp edge shears a coating while a rounded one polishes; 0.3 mm is roughly
    the printable floor on a 0.4 mm nozzle
- name: tooth_pitch_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: optional scalloping of the edge; proposed. The multidenticulate ridged-tooth
    idea from this seed's title-only hits is NOT verified here
- name: wear_land_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: flat behind the cutting edge that limits how deep one stroke bites; proposed
- name: normal_force_N
  min: 2.0
  max: 20.0
  unit: N
  note: pull-down force of the host jaw on the surface; proposed, needs a coupon test
references:
- doi: 10.21203/rs.3.rs-230129/v1
  arxiv: null
  title: Scraping and grazing herbivorous/detritivorous fish display opposite feeding
    behaviours under different protection regulations
  year: 2021
  resolved: true
- doi: 10.1111/eff.12614
  arxiv: null
  title: Does non-native pumpkinseed Lepomis gibbosus affect endemic algae-scraping
    Capoeta aydinensis in case of introduction to a small stream? An ex situ growth
    experiment
  year: 2021
  resolved: true
tags:
- scrape
- wipe
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'LEAD CARD, THIN EVIDENCE - do not promote without a fetched full text. The
  scraper/grazer preprint abstract supports only that scrapers are mostly parrotfishes
  and surgeonfishes, that they have the highest feeding rates on reef flats, and that
  the rate rises from individual to paired feeding and with body size; it is behavioural
  ecology and carries no anatomy, no dimensions and no printing. The Capoeta reference
  is even weaker and is listed only because its abstract saw the term ''algae-scraping''
  applied to a freshwater cyprinid: that paper is an ex situ growth and competition
  experiment at 15 and 24 C and reports nothing morphological - the worker does not
  claim otherwise. Everything in structure and mechanism and all eight parameter values
  are my proposal. DO NOT promote this over the parrotfish-beak card that seed s071
  (crossref, ''parrotfish beak scraping'') should return; if s071 yields a beak card,
  merge this into it and keep only the bite-rate-versus-body-size trend as a duty-cycle
  note. Overlap with the promoted library: none - pad_scales is anisotropic friction,
  not an edge, and tip_bistable is a snap-through. bio_scale_mm and print_scale_mm
  are both inferred from gripper dimensions, not from sources. Relevant hits this
  seed returned with an EMPTY abstract and no full text, so they could not be cited
  under the reference rule and are listed here for a refetch: 10.1007/s00114-015-1262-y
  (specialized feeding niche in a Late Triassic ray-finned fish: multidenticulate
  teeth and benthic scraping in Hemicalypterus), 10.1016/b978-0-12-374553-8.00216-1
  (Encyclopedia of Fish Physiology, Feeding Mechanics), 10.7717/peerj.12242/fig-3
  (Pycnodontiformes fish teeth, figure record of PeerJ 12242).'
provenance:
  query: fish teeth scraping algae feeding mechanics
  seed: s079
  source: crossref
  worker: s079
  batch: 1
---

# Reef scraper repeated bite edge

Organism: Parrotfishes (Scarinae) and surgeonfishes (Acanthuridae) reef scrapers.

Structure. A hard scraping edge at the front of the mouth, carried on jaws that are pushed forward so the edge meets the surface square-on while the swimming body supplies the drive.

Function. It takes a thin layer of surface material off the substrate in each bite. Removal rate is highest on shallow flat habitat and rises both with body size and when the fish feeds in a pair rather than alone.

Mechanism. The edge is loaded in shear as the bite is walked forward across the surface, so material fails at its interface instead of being pulled off by adhesion. Repeating a shallow stroke at rate, rather than digging one deep bite, is what makes removal scale with size, which is why the brick translation is a short-stroke rake that the host jaw advances.

Scale: organism 8 to 60 mm; proposed brick 15 to 45 mm.

References:
- Scraping and grazing herbivorous/detritivorous fish display opposite feeding behaviours under different protection regulations (2021), doi:10.21203/rs.3.rs-230129/v1
- Does non-native pumpkinseed Lepomis gibbosus affect endemic algae-scraping Capoeta aydinensis in case of introduction to a small stream? An ex situ growth experiment (2021), doi:10.1111/eff.12614

Notes. LEAD CARD, THIN EVIDENCE - do not promote without a fetched full text. The scraper/grazer preprint abstract supports only that scrapers are mostly parrotfishes and surgeonfishes, that they have the highest feeding rates on reef flats, and that the rate rises from individual to paired feeding and with body size; it is behavioural ecology and carries no anatomy, no dimensions and no printing. The Capoeta reference is even weaker and is listed only because its abstract saw the term 'algae-scraping' applied to a freshwater cyprinid: that paper is an ex situ growth and competition experiment at 15 and 24 C and reports nothing morphological - the worker does not claim otherwise. Everything in structure and mechanism and all eight parameter values are my proposal. DO NOT promote this over the parrotfish-beak card that seed s071 (crossref, 'parrotfish beak scraping') should return; if s071 yields a beak card, merge this into it and keep only the bite-rate-versus-body-size trend as a duty-cycle note. Overlap with the promoted library: none - pad_scales is anisotropic friction, not an edge, and tip_bistable is a snap-through. bio_scale_mm and print_scale_mm are both inferred from gripper dimensions, not from sources. Relevant hits this seed returned with an EMPTY abstract and no full text, so they could not be cited under the reference rule and are listed here for a refetch: 10.1007/s00114-015-1262-y (specialized feeding niche in a Late Triassic ray-finned fish: multidenticulate teeth and benthic scraping in Hemicalypterus), 10.1016/b978-0-12-374553-8.00216-1 (Encyclopedia of Fish Physiology, Feeding Mechanics), 10.7717/peerj.12242/fig-3 (Pycnodontiformes fish teeth, figure record of PeerJ 12242).
