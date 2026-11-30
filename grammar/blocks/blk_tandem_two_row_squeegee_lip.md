---
id: blk_tandem_two_row_squeegee_lip
name: Tandem two-row squeegee lip
organism: None reported (double-row rubber wiper blade; the design is the authors'
  own patent-pending model, no organism)
structure: Two independent rubber brushes in the direction of travel, each a 5 mm-high
  section whose 0.6 mm land hangs from its holder on a 0.5 mm neck, with a drainage
  gap left between the rows.
function: The front row takes the bulk of the liquid film off the surface and the
  rear row re-cleans the track behind it, while the gap between rows lets the stripped
  film escape sideways instead of being ploughed forward as a rivulet.
mechanism: Holenko et al. build a model of a double-row blade with separate brushes
  that parallelizes the water flows and measure 1.58 times the effectiveness of a
  classic single row, water flow rate 15.61 versus 9.86 m/s. Each row is pressed through
  its own neck, so the pair still sits inside the 20 to 30 N frame load and the 30
  to 50 kPa pressure ceiling. Overload the necks and the edge fails locally into a
  sliced shape that throws thin jets of dirt, which is what the twin row exists to
  avoid.
bio_scale_mm:
- 0.6
- 10.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: lip land thickness
  min: 0.6
  max: 0.6
  unit: mm
  note: UNECE R43 brush blade thickness quoted by Holenko et al. 2024; at the printable
    floor for TPU on a 0.4 mm nozzle
- name: neck thickness
  min: 0.5
  max: 0.5
  unit: mm
  note: R43 neck in the same section; the compliant hinge between land and holder
- name: brush height
  min: 5.0
  max: 5.0
  unit: mm
  note: both the land section and the rest of the brush are 5 mm in the R43 cross-section
- name: number of rows
  min: 2
  max: 2
  unit: count
  note: double-row blade with separate brushes versus the classic single row
- name: frame normal load
  min: 20
  max: 30
  unit: N
  note: the working band Holenko et al. say the load should be kept inside
- name: contact pressure ceiling
  min: 30
  max: 50
  unit: kPa
  note: 33.4 kPa recorded for the immobilized wiper
- name: standard check trough width
  min: 80
  max: 80
  unit: mm
  note: the R43 compliance check moves the brush over an 80 mm wide container; the
    wettable width a brick should reach
- name: row spacing
  min: null
  max: null
  unit: mm
  note: the source says separate brushes with a flow gap but never gives the pitch,
    so a printed template must sweep it
references:
- doi: 10.15587/1729-4061.2024.298204
  arxiv: null
  title: Determining the characteristics of contact interaction between the two-row
    windshield wiper and a curvilinear glass surface
  year: 2024
  resolved: true
tags:
- wipe
- clean
- scrape
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'The twin-lip drainage idea is the one genuinely new mechanism in this seed
  and maps directly onto the wiping task. Overlap: sits alongside blk_gather_lip_and_absorbent_wiper_body
  and blk_damselfly_seta_backed_squeegee_lamina, neither of which has a second row
  or a flow measurement; this adds the 1.58x result, the 15.61 versus 9.86 m/s pair,
  and the R43 lip geometry of 0.6, 0.5 and 5 mm. No FDM evidence anywhere in the seed
  - the confidence is my judgement that a 0.5 to 0.6 mm TPU neck prints and survives
  abrasion; expect to print the lips upright and break away supports, or upscale the
  land to 1.0 mm and lose the pressure ceiling. print_scale_mm 40 to 90 mm so the
  pair still spans the 80 mm R43 check trough. The authors state the double-row design
  is the subject of a patent.'
provenance:
  query: squeegee wiper blade contact pressure mechanics
  seed: p011
  source: s2
  worker: p011
  batch: 3
---

# Tandem two-row squeegee lip

Organism: None reported (double-row rubber wiper blade; the design is the authors' own patent-pending model, no organism).

Structure. Two independent rubber brushes in the direction of travel, each a 5 mm-high section whose 0.6 mm land hangs from its holder on a 0.5 mm neck, with a drainage gap left between the rows.

Function. The front row takes the bulk of the liquid film off the surface and the rear row re-cleans the track behind it, while the gap between rows lets the stripped film escape sideways instead of being ploughed forward as a rivulet.

Mechanism. Holenko et al. build a model of a double-row blade with separate brushes that parallelizes the water flows and measure 1.58 times the effectiveness of a classic single row, water flow rate 15.61 versus 9.86 m/s. Each row is pressed through its own neck, so the pair still sits inside the 20 to 30 N frame load and the 30 to 50 kPa pressure ceiling. Overload the necks and the edge fails locally into a sliced shape that throws thin jets of dirt, which is what the twin row exists to avoid.

Scale: organism 0.6 to 10 mm; proposed brick 40 to 90 mm.

References:
- Determining the characteristics of contact interaction between the two-row windshield wiper and a curvilinear glass surface (2024), doi:10.15587/1729-4061.2024.298204

Notes. The twin-lip drainage idea is the one genuinely new mechanism in this seed and maps directly onto the wiping task. Overlap: sits alongside blk_gather_lip_and_absorbent_wiper_body and blk_damselfly_seta_backed_squeegee_lamina, neither of which has a second row or a flow measurement; this adds the 1.58x result, the 15.61 versus 9.86 m/s pair, and the R43 lip geometry of 0.6, 0.5 and 5 mm. No FDM evidence anywhere in the seed - the confidence is my judgement that a 0.5 to 0.6 mm TPU neck prints and survives abrasion; expect to print the lips upright and break away supports, or upscale the land to 1.0 mm and lose the pressure ceiling. print_scale_mm 40 to 90 mm so the pair still spans the 80 mm R43 check trough. The authors state the double-row design is the subject of a patent.
