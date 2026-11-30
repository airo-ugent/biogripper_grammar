---
id: blk_eagle_ray_hard_plates_on_soft_arch
name: Eagle ray hard plates on soft arch
organism: Myliobatis aquila (common eagle ray, Myliobatidae), the external rows of
  jaw teeth and the internal upper and lower symphyseal tooth plates
structure: 'The species has two separate masticatory sets: fine rows of teeth resting
  on the maxillary and mandibular arches at the mouth rim, and, deeper in the oral
  cavity, a pair of upper and lower symphyseal plates specialised for crushing hard
  prey. Both are built of cartilage that is stiffened by primary mineralisation with
  Ca3(PO4)2 deposited in the organic matrix, without the remodelling seen in bone,
  and the paper attributes the fin-rays'' and mouth parts'' differing stiffness to
  the geometry of aligned tesserae and calcified radial columns.'
function: The dual system is read as allowing ingestion of both harder and softer
  prey (or plant food), or else as a vestigial outer dentition retained behind a working
  internal plate pair. In either reading the animal feeds on the bottom, taking material
  off the substrate and processing it with a crush-grind surface.
mechanism: 'The wear surface is hard and the carriage that holds it is compliant:
  the tooth rows rest on, rather than fuse into, a cartilage arch, so a stiff working
  edge can still ride over an uneven contact. Mineralisation is local and graded,
  columns of calcified cartilage inside a non-calcified cartilage cylinder, the same
  layout the authors show doubling ray count and raising flexibility two-thirds along
  a skate fin ray. The comparison species Raja asterias shows the trade-off directly:
  an unbranched unitary disk at each end of a two-column radial resists bending, while
  splitting of the disks and longitudinal splitting of the cylinder lets the ray twist
  and flex.'
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hard_insert_thickness_mm
  min: 2
  max: 6
  unit: mm
  note: proposed stand-in for the mineralised plate; source gives no plate dimensions
- name: soft_carriage_web_thickness_mm
  min: 1
  max: 4
  unit: mm
  note: proposed thickness of the unmineralised cartilage layer behind the insert
- name: mineralised_volume_fraction
  min: 0.3
  max: 0.7
  unit: '-'
  note: proposed grading between calcified columns and compliant cylinder
- name: tooth_row_pitch_mm
  min: 1
  max: 3
  unit: mm
  note: proposed; source reports rows of teeth but no spacing
- name: row_count
  min: 2
  max: 8
  unit: count
  note: proposed number of parallel working rows across the arch
- name: insert_curvature_radius_mm
  min: 20
  max: 90
  unit: mm
  note: proposed arch curvature the plate set rides on
- name: unit_joint_angle_range_deg
  min: 2
  max: 15
  unit: deg
  note: proposed per-joint play standing in for the amphiarthroses (slightly movable
    joints) between radials
references:
- doi: 10.3390/ani15203034
  arxiv: null
  title: 'Skeletal Adaptations to Locomotion and Feeding in Mediterranean Batoids
    (Raja asterias, Myliobatis aquila) and the Teleost Sparus aurata: A Comparative
    Study'
  year: 2025
  resolved: true
tags:
- scrape
- conform
- stiffen
- grasp
confidence: 0.3
status: parked
restricted: false
notes: 'Read from the truncated full text (text_file 02.txt, first 20,000 characters),
  which stops before the Results on the mouth, so the tooth and plate geometry of
  M. aquila is not in what I read; only its existence, position (external rows on
  the maxillary and mandibular arches, internal symphyseal plates) and mineral chemistry
  (Ca3(PO4)2 in calcified cartilage) are stated. Measured values the source does report:
  seven specimens, total lengths 29, 30, 32, 35, 43, 45 cm and weights 330, 370, 390,
  420, 450, 710, 740 g; 75 pectoral-fin rays in the left fin of M. aquila and 86 in
  Raja asterias; up to 25 radials per ray in M. aquila, increasing from the anterior
  margin to the central axis; a peripheral dorsal-skin strip of about 20 mm left during
  dissection; sections 10 um (paraffin) and 150 um (Technovit 7200, EXAKT); SEM at
  150x and 350x; TGA on about 5 mg samples heated 25-1000 C at 10 C/min; FTIR 32 scans
  over 4000-600 cm-1 at 4 cm-1 resolution; XRD 10-80 degrees with 0.02 degree steps.
  No force, stiffness or tooth-size measurement appears anywhere in the text I read.
  Mechanically the structure does: carry a hard, locally mineralised wear surface
  on a compliant carriage whose bending stiffness is set by how much of the unit is
  mineralised and whether its end disks are united or split; it does not: scrape corners
  in the sense of this batch - the internal plates are crushing (durophagy) devices
  and the outer dentition may be vestigial, so the transfer to a scraping brick is
  a weak analogy and I rate it as such. Overlap: tip_nail_scoop is the nearest existing
  brick (hard backing behind a compliant working tip), then tip_corner_scraper for
  the corner-following edge and pad_miura for tessellated stiff units on a hingeable
  carrier; the tessera/radial-column part of this paper is the constant of class-3
  seeds, deliberately not carded here. bio_scale_mm [30, 80] mm and print_scale_mm
  [40, 70] mm are both estimates sized from the jaw of a 29-45 cm ray and from the
  library wrist/tip scale range; confidence kept low because no quantitative mouth
  geometry was available.'
provenance:
  query: flexible teeth scraping uneven substrate fish
  seed: a03
  source: s2
  worker: a03
  batch: 5
---

# Eagle ray hard plates on soft arch

Organism: Myliobatis aquila (common eagle ray, Myliobatidae), the external rows of jaw teeth and the internal upper and lower symphyseal tooth plates.

Structure. The species has two separate masticatory sets: fine rows of teeth resting on the maxillary and mandibular arches at the mouth rim, and, deeper in the oral cavity, a pair of upper and lower symphyseal plates specialised for crushing hard prey. Both are built of cartilage that is stiffened by primary mineralisation with Ca3(PO4)2 deposited in the organic matrix, without the remodelling seen in bone, and the paper attributes the fin-rays' and mouth parts' differing stiffness to the geometry of aligned tesserae and calcified radial columns.

Function. The dual system is read as allowing ingestion of both harder and softer prey (or plant food), or else as a vestigial outer dentition retained behind a working internal plate pair. In either reading the animal feeds on the bottom, taking material off the substrate and processing it with a crush-grind surface.

Mechanism. The wear surface is hard and the carriage that holds it is compliant: the tooth rows rest on, rather than fuse into, a cartilage arch, so a stiff working edge can still ride over an uneven contact. Mineralisation is local and graded, columns of calcified cartilage inside a non-calcified cartilage cylinder, the same layout the authors show doubling ray count and raising flexibility two-thirds along a skate fin ray. The comparison species Raja asterias shows the trade-off directly: an unbranched unitary disk at each end of a two-column radial resists bending, while splitting of the disks and longitudinal splitting of the cylinder lets the ray twist and flex.

Scale: organism 30 to 80 mm; proposed brick 40 to 70 mm.

References:
- Skeletal Adaptations to Locomotion and Feeding in Mediterranean Batoids (Raja asterias, Myliobatis aquila) and the Teleost Sparus aurata: A Comparative Study (2025), doi:10.3390/ani15203034

Notes. Read from the truncated full text (text_file 02.txt, first 20,000 characters), which stops before the Results on the mouth, so the tooth and plate geometry of M. aquila is not in what I read; only its existence, position (external rows on the maxillary and mandibular arches, internal symphyseal plates) and mineral chemistry (Ca3(PO4)2 in calcified cartilage) are stated. Measured values the source does report: seven specimens, total lengths 29, 30, 32, 35, 43, 45 cm and weights 330, 370, 390, 420, 450, 710, 740 g; 75 pectoral-fin rays in the left fin of M. aquila and 86 in Raja asterias; up to 25 radials per ray in M. aquila, increasing from the anterior margin to the central axis; a peripheral dorsal-skin strip of about 20 mm left during dissection; sections 10 um (paraffin) and 150 um (Technovit 7200, EXAKT); SEM at 150x and 350x; TGA on about 5 mg samples heated 25-1000 C at 10 C/min; FTIR 32 scans over 4000-600 cm-1 at 4 cm-1 resolution; XRD 10-80 degrees with 0.02 degree steps. No force, stiffness or tooth-size measurement appears anywhere in the text I read. Mechanically the structure does: carry a hard, locally mineralised wear surface on a compliant carriage whose bending stiffness is set by how much of the unit is mineralised and whether its end disks are united or split; it does not: scrape corners in the sense of this batch - the internal plates are crushing (durophagy) devices and the outer dentition may be vestigial, so the transfer to a scraping brick is a weak analogy and I rate it as such. Overlap: tip_nail_scoop is the nearest existing brick (hard backing behind a compliant working tip), then tip_corner_scraper for the corner-following edge and pad_miura for tessellated stiff units on a hingeable carrier; the tessera/radial-column part of this paper is the constant of class-3 seeds, deliberately not carded here. bio_scale_mm [30, 80] mm and print_scale_mm [40, 70] mm are both estimates sized from the jaw of a 29-45 cm ray and from the library wrist/tip scale range; confidence kept low because no quantitative mouth geometry was available.
