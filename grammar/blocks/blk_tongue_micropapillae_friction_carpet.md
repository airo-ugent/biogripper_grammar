---
id: blk_tongue_micropapillae_friction_carpet
name: Tongue micropapillae friction carpet
organism: Homo sapiens (human) tongue dorsum, with a biomimetic silicone replica
structure: The dorsum is a soft, wet, deformable mucosa covered by a dense carpet
  of microscopic keratinised protrusions, the non-taste filiform-type micropapillae,
  with taller taste papillae speckled among them. In the biomimetic version a mould
  carrying a Poisson-point-process (random) distribution of these protrusions is printed
  and used to micromould soft silicone surfaces whose wettability is modified.
function: It sets oral friction during food transport, speech and texture sensing,
  so a compliant wet surface still grips and shears predictably against the palate
  and the food bolus; the replica was built to quantify those soft-contact interactions
  artificially.
mechanism: Randomly placed, easily bent protrusions raise the real contact area and
  the collision probability against the counter-surface without forming aligned columns
  that would concentrate load, and the soft backing lets the whole field conform to
  a curved target. A water film tunes interfacial shear, so friction becomes load-
  and speed-dependent instead of simply high. The replica reproduced both the simulated
  papillae collision probability and the tribological behaviour measured on human
  tongue masks, which is what makes the geometry - not the tissue - the load-bearing
  feature worth printing.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Random-cone papillae-field mould 3D printed and used to micromould soft silicone
  test surfaces with modified wettability; printing process/filament not stated in
  the abstract, Andablo-Reyes 2020
actuation:
- passive
- host_jaw
parameters:
- name: protrusion height
  min: 0.8
  max: 4
  unit: mm
  note: printed proposal; the abstract reports no dimension and biological micropapillae
    are sub-millimetre, so this scales them up to FDM resolution
- name: protrusion base diameter
  min: 0.6
  max: 3
  unit: mm
  note: printed proposal; lower bound is roughly one TPU 95A extrusion width
- name: mean nearest-neighbour spacing
  min: 1.5
  max: 6
  unit: mm
  note: printed proposal
- name: spacing disorder (coefficient of variation of nearest-neighbour distance)
  min: 0.2
  max: 1.2
  unit: dimensionless
  note: the paper scatters papillae by a Poisson point process rather than a lattice;
    abstract gives no value, range is a proposed template span
- name: protrusion areal density
  min: 1
  max: 25
  unit: per cm2
  note: printed proposal
- name: backing skin thickness
  min: 1
  max: 6
  unit: mm
  note: printed proposal; the compliant layer that lets the field conform, analogous
    to the mucosa
- name: pad footprint curvature radius
  min: 15
  max: 80
  unit: mm
  note: printed proposal; spans a flat tile, a convex pipe and a concave bowl, the
    S1-S4 targets
references:
- doi: 10.1021/acsami.0c12925
  arxiv: null
  title: 3D Biomimetic Tongue-Emulating Surfaces for Tribological Applications
  year: 2020
  resolved: true
tags:
- wipe
- conform
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Class: scraping and wiping organs (seed s065). Overlaps pad_scales (snake
  ventral scales) as the disordered counterpart: pad_scales gets anisotropic friction
  from aligned overlapping scales, this gets high but near-isotropic wet friction
  from a randomly scattered cone field, so it is a merge candidate for the pad family,
  not a duplicate. Also a texturing variant of pad_plain. fdm_evidence left empty
  deliberately: the abstract says only ''3D-printed'' and ''micromould'', with no
  filament or process named, so per the batch rule the print goes in other_print_evidence.
  print_scale_mm chosen as a single printed fingertip pad segment (20-45 mm) that
  a held microfibre cloth can be pressed through, not a replica of the whole tongue.
  Residual risk: no force, friction-coefficient or papillae dimension is quoted in
  the abstract, so the parameter ranges are proposals, and the paper''s own surface
  is moulded silicone, so a filament print would sit at 10-100x the biological feature
  size. Seed quality: this OpenAlex query returned no cat-tongue paper at all; the
  closest printed papillae evidence in the batch is seed s066 (Semantic Scholar).'
provenance:
  query: cat tongue papillae grooming mechanics
  seed: s065
  source: openalex
  worker: s065
  batch: 1
---

# Tongue micropapillae friction carpet

Organism: Homo sapiens (human) tongue dorsum, with a biomimetic silicone replica.

Structure. The dorsum is a soft, wet, deformable mucosa covered by a dense carpet of microscopic keratinised protrusions, the non-taste filiform-type micropapillae, with taller taste papillae speckled among them. In the biomimetic version a mould carrying a Poisson-point-process (random) distribution of these protrusions is printed and used to micromould soft silicone surfaces whose wettability is modified.

Function. It sets oral friction during food transport, speech and texture sensing, so a compliant wet surface still grips and shears predictably against the palate and the food bolus; the replica was built to quantify those soft-contact interactions artificially.

Mechanism. Randomly placed, easily bent protrusions raise the real contact area and the collision probability against the counter-surface without forming aligned columns that would concentrate load, and the soft backing lets the whole field conform to a curved target. A water film tunes interfacial shear, so friction becomes load- and speed-dependent instead of simply high. The replica reproduced both the simulated papillae collision probability and the tribological behaviour measured on human tongue masks, which is what makes the geometry - not the tissue - the load-bearing feature worth printing.

Scale: organism 40 to 90 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Random-cone papillae-field mould 3D printed and used to micromould soft silicone test surfaces with modified wettability; printing process/filament not stated in the abstract, Andablo-Reyes 2020

References:
- 3D Biomimetic Tongue-Emulating Surfaces for Tribological Applications (2020), doi:10.1021/acsami.0c12925

Notes. Class: scraping and wiping organs (seed s065). Overlaps pad_scales (snake ventral scales) as the disordered counterpart: pad_scales gets anisotropic friction from aligned overlapping scales, this gets high but near-isotropic wet friction from a randomly scattered cone field, so it is a merge candidate for the pad family, not a duplicate. Also a texturing variant of pad_plain. fdm_evidence left empty deliberately: the abstract says only '3D-printed' and 'micromould', with no filament or process named, so per the batch rule the print goes in other_print_evidence. print_scale_mm chosen as a single printed fingertip pad segment (20-45 mm) that a held microfibre cloth can be pressed through, not a replica of the whole tongue. Residual risk: no force, friction-coefficient or papillae dimension is quoted in the abstract, so the parameter ranges are proposals, and the paper's own surface is moulded silicone, so a filament print would sit at 10-100x the biological feature size. Seed quality: this OpenAlex query returned no cat-tongue paper at all; the closest printed papillae evidence in the batch is seed s066 (Semantic Scholar).
