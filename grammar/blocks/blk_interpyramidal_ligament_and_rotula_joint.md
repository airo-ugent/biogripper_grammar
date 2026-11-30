---
id: blk_interpyramidal_ligament_and_rotula_joint
name: Interpyramidal ligament and rotula joint
organism: Echinoidea (sea urchin and sand dollar lantern)
structure: 'The joint between two neighbouring demi-pyramids: a rotula ossicle seated
  between them and tied by the interpyramidal ligament, with further ligaments and
  small muscles at the tooth and at the five apophyses where the lantern hangs in
  the test. Ligament, not muscle, forms the bulk of the connection between ossicles.'
function: It couples the five sectors into one apparatus that can be stroked by muscles
  and still sit back at rest with no muscular effort. The grooved apophyses locate
  the lantern and let it piston and tilt inside the test while it works.
mechanism: Each sector is pulled out by protractor muscle and returned by retractor
  muscle acting against a viscoelastic collagenous ligament, so the elastic element
  stores and gives back the stroke. The apophyseal grooves turn that pull into a guided
  slide rather than a free hinge, and the drive is rhythmic (isolated protractor cells
  fire spontaneous currents at 25-30 Hz, a cellular rhythm rather than a measured
  stroke rate). Printed as a repeating segment with a moulded-in TPU ligament band
  and two grooved slideways.
bio_scale_mm:
- 1.0
- 4.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: segment pitch
  min: 15
  max: 40
  unit: mm
  note: print as a repeating joint; the neighbouring biological tooth is 0.97-3.98
    mm (Kim 2026)
- name: ligament band thickness
  min: 1.5
  max: 6
  unit: mm
  note: design value for the ligament analogue; ossicles are tied by collagenous ligaments
    without a reported thickness (Kim 2026)
- name: flexure hinge width
  min: 1.5
  max: 6
  unit: mm
  note: design value; lets one template span soft return to near-rigid
- name: return deflection
  min: 5
  max: 25
  unit: deg
  note: design value standing in for the retractor/ligament return of the protracted
    lantern (Deneka 2025)
- name: rotula spacer diameter
  min: 8
  max: 25
  unit: mm
  note: spacer ossicle between demi-pyramids; scaled with the lantern cone card, no
    biological value in the excerpt
- name: tendon channels per sector
  min: 2
  max: 2
  unit: channels
  note: 'antagonistic protractor/retractor pair (Kim 2026, Deneka 2025): one pulls
    out, one returns'
- name: ligament pore major axis
  min: null
  max: null
  unit: mm
  note: Kim 2026 measured pore major axes on demi-pyramid, epiphysis and rotula surfaces;
    the values fall outside the 20,000-character excerpt
- name: apophyseal groove depth
  min: null
  max: null
  unit: mm
  note: five apophyses carry supporting grooves that locate the lantern (Kim 2026);
    no dimension reported
references:
- doi: 10.3390/ani16172733
  arxiv: null
  title: 'Micromorphology of the Aristotle’s Lantern in the Sand Dollar, Scaphechinus
    mirabilis (Echinoidea: Echinolampadacea): Insights from Scanning Electron Microscopy
    and Three-Dimensional X-Ray Microscopy'
  year: 2026
  resolved: true
- doi: 10.1086/734629
  arxiv: null
  title: Spontaneous Electrical Activity of Sea Urchin Lantern Protractor Muscle.
  year: 2025
  resolved: true
tags:
- conform
- scrape
confidence: 0.68
status: verified
restricted: false
notes: 'Offered as the missing source evidence for the registry gaps return_strip
  (extensor ligaments) and flexure (compliant hinge), both listed in brief-01 as having
  no source card; the lantern ligament is a body-embedded elastic antagonist, which
  is exactly return_strip''s role. Not a duplicate of blk_brittle_star_lock or jamming_string:
  no catch-connective-tissue or stiffening claim is made here, because none of these
  sources supports it (that is seeds s017/s018), so stiffen and lock are deliberately
  absent from tags. bio_scale_mm [1,4] is an order-of-magnitude inference from neighbouring
  ossicles (tooth 0.97-3.98 mm) since the rotula and epiphysis measurements sit past
  the excerpt cut; that is why confidence is 0.68 rather than higher.'
provenance:
  query: sea urchin Aristotle's lantern grasping
  seed: s070
  source: s2
  worker: s070
  batch: 1
---

# Interpyramidal ligament and rotula joint

Organism: Echinoidea (sea urchin and sand dollar lantern).

Structure. The joint between two neighbouring demi-pyramids: a rotula ossicle seated between them and tied by the interpyramidal ligament, with further ligaments and small muscles at the tooth and at the five apophyses where the lantern hangs in the test. Ligament, not muscle, forms the bulk of the connection between ossicles.

Function. It couples the five sectors into one apparatus that can be stroked by muscles and still sit back at rest with no muscular effort. The grooved apophyses locate the lantern and let it piston and tilt inside the test while it works.

Mechanism. Each sector is pulled out by protractor muscle and returned by retractor muscle acting against a viscoelastic collagenous ligament, so the elastic element stores and gives back the stroke. The apophyseal grooves turn that pull into a guided slide rather than a free hinge, and the drive is rhythmic (isolated protractor cells fire spontaneous currents at 25-30 Hz, a cellular rhythm rather than a measured stroke rate). Printed as a repeating segment with a moulded-in TPU ligament band and two grooved slideways.

Scale: organism 1 to 4 mm; proposed brick 15 to 45 mm.

References:
- Micromorphology of the Aristotle’s Lantern in the Sand Dollar, Scaphechinus mirabilis (Echinoidea: Echinolampadacea): Insights from Scanning Electron Microscopy and Three-Dimensional X-Ray Microscopy (2026), doi:10.3390/ani16172733
- Spontaneous Electrical Activity of Sea Urchin Lantern Protractor Muscle. (2025), doi:10.1086/734629

Notes. Offered as the missing source evidence for the registry gaps return_strip (extensor ligaments) and flexure (compliant hinge), both listed in brief-01 as having no source card; the lantern ligament is a body-embedded elastic antagonist, which is exactly return_strip's role. Not a duplicate of blk_brittle_star_lock or jamming_string: no catch-connective-tissue or stiffening claim is made here, because none of these sources supports it (that is seeds s017/s018), so stiffen and lock are deliberately absent from tags. bio_scale_mm [1,4] is an order-of-magnitude inference from neighbouring ossicles (tooth 0.97-3.98 mm) since the rotula and epiphysis measurements sit past the excerpt cut; that is why confidence is 0.68 rather than higher.
