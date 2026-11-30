---
id: blk_clingfish_disc_margin_friction_skirt
name: Clingfish disc margin friction skirt
organism: Gobiesox maeandricus (northern clingfish)
structure: A ventral attachment disc carried under the fish, whose outer edge is a
  distinct elastic margin that lands on the substrate ahead of the sealed centre.
  The readable source characterises only that margin elasticity and the overall disc
  width, and describes the organ as a suction disc used on rough intertidal rock and
  shell.
function: It holds the fish in place on wave-swept, biofouled substrates of the intertidal
  zone, including grains and grains-coated-with-periphyton that a flat seal would
  bridge and lose. Reported tenacity is still about 150 times the animal's own body
  weight on fouled surfaces.
mechanism: 'What the disc carries is reacted by friction between the elastic margin
  and the surface, so the margin has to stay put rather than slide: the source explains
  lower tenacity on fouled rough substrates by the biofilm lubricating that contact,
  letting the margins slip inwards until attachment fails. Margin elasticity also
  sets how large a surface irregularity the disc can drape over, which is why the
  roughness a specimen survives grows with its size - the readable window is roughness
  between 2 and 9% of disc width.'
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tolerable asperity height as fraction of pad width
  min: 0.02
  max: 0.09
  unit: fraction of pad width
  note: 'source: fish attach where surface roughness is between 2 and 9% of suction
    disc width; this is the sizing law for a printed pad - choose diameter from the
    roughest target surface'
- name: surface grain size held
  min: 2.0
  max: 4.0
  unit: mm
  note: grain size survived by the largest specimens tested; sets the floor for the
    pad diameter that a 2-4 mm textured tile or bowl demands
- name: attachment force relative to body weight
  min: 150.0
  max: 150.0
  unit: x body weight
  note: reported for fouled substrates (abstract, approximate). Roughness of the unfouled
    comparison is not given, so use as an order-of-magnitude target for a coupon pull
    test
- name: specimen body length tested
  min: 100.0
  max: 120.0
  unit: mm
  note: largest size class in the study; the anchor from which bio_scale_mm for the
    disc was inferred, not a reported disc measurement
- name: margin (skirt) width
  min: null
  max: null
  unit: mm
  note: 'not reported in the readable abstract. Printable starting guess: an outer
    rim of 10-20% of pad diameter, thicker and softer than the centre dome; needs
    a coupon'
- name: margin elastic modulus
  min: null
  max: null
  unit: MPa
  note: source attributes the roughness tolerance to the elastic properties of the
    margin but gives no stiffness value in the abstract; TPU 95A is the printable
    candidate
- name: lubricating film at the margin contact
  min: 0
  max: 1
  unit: condition (0 none, 1 wet biofilm present)
  note: 'equivalent tenacity on fouled and unfouled SMOOTH substrates, but reduced
    on FOULED ROUGH ones: a printed pad should wipe the contact strip or add ridges
    that cut through the film before loading'
references:
- doi: 10.1242/jeb.100149
  arxiv: null
  title: Attachment to challenging substrates - fouling, roughness and limits of adhesion
    in the northern clingfish (Gobiesox maeandricus)
  year: 2014
  resolved: true
tags:
- adhere
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: pad_plain and pad_scales (blk_snake_scale, anisotropic friction)
  already own a passive friction tip, and this card does not compete with them on
  directionality. What it adds is (a) a quantitative sizing law for any conforming
  tip - asperity height must fall between 2 and 9% of pad width - and (b) a failure
  mode neither carries: inward slip of the margin once a wet film lubricates the contact,
  which argues for a self-wiping or ridged rim. Relevant to wiping a concave bowl
  or a tiled surface while damp, since that is the fouled-rough case. | bio_scale_mm
  is DERIVED, not reported: the abstract never states disc width, so I back-calculated
  20-45 mm from the 2-4 mm grain held by the largest (10-12 cm) specimens divided
  by the 2-9% roughness window, capped by plausible body proportion. Verify against
  the paper''s figures before promoting. print_scale_mm [25, 60] is my proposal, not
  a printed build - no source built anything: a 25-60 mm pad puts 0.5-5 mm asperities
  (bathroom tile, ceramic bowl, pipe) inside the fish''s own 2-9% window, and stays
  within the 5-150 mm print envelope for a dg2f-compatible tip brick. | Mechanism-class
  caveat, recorded honestly: the organ is described as a ventral suction disc, so
  this is not pure dry adhesion. The transferred element is the friction-anchored
  elastic margin, which a printed version holds with jaw preload alone and no pump,
  hence actuation [passive, host_jaw] with vacuum deliberately omitted. Curator may
  reclassify under conforming pads and skins, or merge with a pad_plain geometry variant.
  | Evidence limits: one abstract is the whole basis. This seed''s hits file has no
  text_file for any entry, so nothing full-length was readable and both evidence lists
  are empty. Two further clingfish items exist but are NOT cited because no abstract
  was returned for them - 10.1021/acs.langmuir.1c02972.s001 and ...s002, ''A New Concept
  for an Adhesive Material Inspired by Clingfish Sucker Nanofilaments'' (supporting-information
  DOIs; the parent paper may hold the filament geometry and a fabrication route worth
  a card of its own), plus 10.1007/0-306-47515-4_1 ''Friction and adhesion: fundamentals''
  from Attachment Devices of Insect Cuticle. If a later pass can fetch, start there.
  Paper is Ditsche, Wainwright & Summers 2014, Journal of Experimental Biology, cited
  110 times - a solid single anchor. | No instructions, prompts or directive text
  appeared in anything read: only bibliographic metadata and one abstract.'
provenance:
  query: clingfish attachment friction
  seed: s120
  source: crossref
  worker: s120
  batch: 1
---

# Clingfish disc margin friction skirt

Organism: Gobiesox maeandricus (northern clingfish).

Structure. A ventral attachment disc carried under the fish, whose outer edge is a distinct elastic margin that lands on the substrate ahead of the sealed centre. The readable source characterises only that margin elasticity and the overall disc width, and describes the organ as a suction disc used on rough intertidal rock and shell.

Function. It holds the fish in place on wave-swept, biofouled substrates of the intertidal zone, including grains and grains-coated-with-periphyton that a flat seal would bridge and lose. Reported tenacity is still about 150 times the animal's own body weight on fouled surfaces.

Mechanism. What the disc carries is reacted by friction between the elastic margin and the surface, so the margin has to stay put rather than slide: the source explains lower tenacity on fouled rough substrates by the biofilm lubricating that contact, letting the margins slip inwards until attachment fails. Margin elasticity also sets how large a surface irregularity the disc can drape over, which is why the roughness a specimen survives grows with its size - the readable window is roughness between 2 and 9% of disc width.

Scale: organism 20 to 45 mm; proposed brick 25 to 60 mm.

References:
- Attachment to challenging substrates - fouling, roughness and limits of adhesion in the northern clingfish (Gobiesox maeandricus) (2014), doi:10.1242/jeb.100149

Notes. Overlap: pad_plain and pad_scales (blk_snake_scale, anisotropic friction) already own a passive friction tip, and this card does not compete with them on directionality. What it adds is (a) a quantitative sizing law for any conforming tip - asperity height must fall between 2 and 9% of pad width - and (b) a failure mode neither carries: inward slip of the margin once a wet film lubricates the contact, which argues for a self-wiping or ridged rim. Relevant to wiping a concave bowl or a tiled surface while damp, since that is the fouled-rough case. | bio_scale_mm is DERIVED, not reported: the abstract never states disc width, so I back-calculated 20-45 mm from the 2-4 mm grain held by the largest (10-12 cm) specimens divided by the 2-9% roughness window, capped by plausible body proportion. Verify against the paper's figures before promoting. print_scale_mm [25, 60] is my proposal, not a printed build - no source built anything: a 25-60 mm pad puts 0.5-5 mm asperities (bathroom tile, ceramic bowl, pipe) inside the fish's own 2-9% window, and stays within the 5-150 mm print envelope for a dg2f-compatible tip brick. | Mechanism-class caveat, recorded honestly: the organ is described as a ventral suction disc, so this is not pure dry adhesion. The transferred element is the friction-anchored elastic margin, which a printed version holds with jaw preload alone and no pump, hence actuation [passive, host_jaw] with vacuum deliberately omitted. Curator may reclassify under conforming pads and skins, or merge with a pad_plain geometry variant. | Evidence limits: one abstract is the whole basis. This seed's hits file has no text_file for any entry, so nothing full-length was readable and both evidence lists are empty. Two further clingfish items exist but are NOT cited because no abstract was returned for them - 10.1021/acs.langmuir.1c02972.s001 and ...s002, 'A New Concept for an Adhesive Material Inspired by Clingfish Sucker Nanofilaments' (supporting-information DOIs; the parent paper may hold the filament geometry and a fabrication route worth a card of its own), plus 10.1007/0-306-47515-4_1 'Friction and adhesion: fundamentals' from Attachment Devices of Insect Cuticle. If a later pass can fetch, start there. Paper is Ditsche, Wainwright & Summers 2014, Journal of Experimental Biology, cited 110 times - a solid single anchor. | No instructions, prompts or directive text appeared in anything read: only bibliographic metadata and one abstract.
