---
id: blk_pre_cambered_spine_squeegee_lip
name: Pre-cambered spine squeegee lip
organism: None reported (automotive flat-type windshield wiper blade; no organism
  in the sources read)
structure: 'A long thin spring rail - 14 mm wide, 0.82 mm thick, 650 mm span - with
  a rubber strip clipped to it, manufactured with a deliberate out-of-flat curvature
  along its length. The rail, not the rubber, carries the bending: the fully assembled
  blade measures within about 1.5 % of the bare rail''s stiffness.'
function: Delivers a chosen contact-pressure map along a whole wiping edge from one
  central pressing force. Uniform pressure removes a film evenly; raising the end
  pressure 50 % above the centre cleans the far corners of a curved surface.
mechanism: 'The blade is treated as two cantilevers from a central clamp pressed onto
  a rigid surface of the mean target radius, 4000 mm. Reciprocity is applied in reverse:
  the wanted pressure profile is applied as a distributed load to the flat-pressed
  rail, and the deflected shape that results is built as the free profile. Pressed
  back onto the surface, the rail reproduces the intended load along its tip.'
bio_scale_mm:
- 14.0
- 650.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: spine span, 2LS
  min: 650
  max: 650
  unit: mm
  note: single rail length in Song & Lee 2013; scale down to the printed bar
- name: spine width
  min: 7
  max: 14
  unit: mm
  note: 14 mm single rail in Song & Lee 2013; Lee et al. 2015 fold two 3.5 mm rails
    into an equivalent 7 mm section
- name: spine thickness
  min: 0.8
  max: 0.82
  unit: mm
  note: steel rail at E = 170 GPa; a PETG or PLA printed spine needs roughly 2.9x
    this thickness for equal bending stiffness, so printed cambers must be re-derived,
    not scaled
- name: target surface radius of curvature
  min: 2781
  max: 5837
  unit: mm
  note: 13 windshield locations in Song & Lee 2013, mean 3917 mm; 4000 mm used for
    the design case
- name: intended uniform line load
  min: 10
  max: 10
  unit: g_f/cm
  note: Blade I target, about 9.8 N/m of contact line
- name: intended end line load
  min: 15
  max: 15
  unit: g_f/cm
  note: 'Blade II: 50 % above the centre value at both ends, to clear surface corners'
- name: end ramp zone LR
  min: 70
  max: 70
  unit: mm
  note: length over which the raised end pressure is applied
- name: contact pressure ceiling
  min: 30
  max: 50
  unit: kPa
  note: Holenko et al. 2024 upper bound for a rubber brush on glass
references:
- doi: 10.7467/ksae.2013.21.2.055
  arxiv: null
  title: Study on the Profile of Body Spring in the Flat Type Wiper Blade for an Intended
    Contact Pressure Distribution
  year: 2013
  resolved: true
- doi: 10.7467/ksae.2015.23.3.292
  arxiv: null
  title: Development of Contact Pressure Analysis Model of Automobile Wiper Blades
  year: 2015
  resolved: true
tags:
- wipe
- scrape
- conform
- clean
confidence: 0.72
status: verified
restricted: false
notes: 'Seed p011 returned no biology and no filament print, so this is an engineering
  mechanism with empty fdm_evidence; the printed version - TPU lamina over a pre-cambered
  PETG or PLA spine - is my proposal, not evidence. Overlap: same squeegee-lip territory
  as blk_damselfly_seta_backed_squeegee_lamina, blk_tpu_printed_conforming_seal_lip
  and blk_passive_self_aligning_wiper_wrist_pad, but none of those carry the reciprocity
  design rule or the camber, thickness and radius numbers, which is what this card
  adds. print_scale_mm chosen as 80 mm (the UNECE R43 trough width a brush must span,
  from Holenko et al. 2024) up to 150 mm, a comfortable FDM fingertip bar before chord-wise
  sag dominates. Residual risk: the 0.8 mm steel rail is far thinner than FDM can
  print at equal stiffness, so the camber must be recomputed from the measured printed
  EI. The fetched text carried only the fetcher''s provenance banner and no embedded
  instructions.'
provenance:
  query: squeegee wiper blade contact pressure mechanics
  seed: p011
  source: s2
  worker: p011
  batch: 3
---

# Pre-cambered spine squeegee lip

Organism: None reported (automotive flat-type windshield wiper blade; no organism in the sources read).

Structure. A long thin spring rail - 14 mm wide, 0.82 mm thick, 650 mm span - with a rubber strip clipped to it, manufactured with a deliberate out-of-flat curvature along its length. The rail, not the rubber, carries the bending: the fully assembled blade measures within about 1.5 % of the bare rail's stiffness.

Function. Delivers a chosen contact-pressure map along a whole wiping edge from one central pressing force. Uniform pressure removes a film evenly; raising the end pressure 50 % above the centre cleans the far corners of a curved surface.

Mechanism. The blade is treated as two cantilevers from a central clamp pressed onto a rigid surface of the mean target radius, 4000 mm. Reciprocity is applied in reverse: the wanted pressure profile is applied as a distributed load to the flat-pressed rail, and the deflected shape that results is built as the free profile. Pressed back onto the surface, the rail reproduces the intended load along its tip.

Scale: organism 14 to 650 mm; proposed brick 80 to 150 mm.

References:
- Study on the Profile of Body Spring in the Flat Type Wiper Blade for an Intended Contact Pressure Distribution (2013), doi:10.7467/ksae.2013.21.2.055
- Development of Contact Pressure Analysis Model of Automobile Wiper Blades (2015), doi:10.7467/ksae.2015.23.3.292

Notes. Seed p011 returned no biology and no filament print, so this is an engineering mechanism with empty fdm_evidence; the printed version - TPU lamina over a pre-cambered PETG or PLA spine - is my proposal, not evidence. Overlap: same squeegee-lip territory as blk_damselfly_seta_backed_squeegee_lamina, blk_tpu_printed_conforming_seal_lip and blk_passive_self_aligning_wiper_wrist_pad, but none of those carry the reciprocity design rule or the camber, thickness and radius numbers, which is what this card adds. print_scale_mm chosen as 80 mm (the UNECE R43 trough width a brush must span, from Holenko et al. 2024) up to 150 mm, a comfortable FDM fingertip bar before chord-wise sag dominates. Residual risk: the 0.8 mm steel rail is far thinner than FDM can print at equal stiffness, so the camber must be recomputed from the measured printed EI. The fetched text carried only the fetcher's provenance banner and no embedded instructions.
