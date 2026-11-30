---
id: blk_dorsal_setulae_antimatting_spacers
name: Dorsal setulae antimatting spacers
organism: Coleoptera (longhorn beetle Monochamus alternatus; leaf beetle Chrysolina
  polita and seven other species)
structure: 'On the dorsal, non-adhesive face of each spatulate tarsal terminal sit
  5-10 short setulae roughly 1.2 um long and 0.3 um thick, while the ventral face
  of the same terminal is the smooth spindle-shaped adhesive area surrounded by a
  ridge. Sectioned tarsi of Chrysolina polita and SEM of eight species show the same
  pattern: small projections restricted to the dry, non-contact side of the setal
  tip.'
function: 'They act as antimatting or spacing devices, keeping adjacent ultrathin
  compliant terminals from sticking to one another and coagulating into a useless
  clump, and they keep grit off the working face: contaminating particles were found
  lodged between setal shafts but not on the adhesive terminals.'
mechanism: Because the projections stand on the non-adhesive side, tip-to-tip contact
  happens only dry-side to dry-side at the spacer height, so a matted pair never forms
  a competing adhesive joint and the array peels open as one clean front. Confining
  contact to the small raised terminal face also concentrates wear and shedding at
  that face and leaves the grooved shaft region as the trap for debris, which is how
  the pad stays functional on dirty bark.
bio_scale_mm:
- 0.42
- 1.26
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: setulae_per_terminal
  min: 5
  max: 10
  unit: count
  note: dorsal spacers on one spatulate terminal
- name: setula_length_um
  min: 1.2
  max: 1.2
  unit: um
  note: spacer stand-off height in the beetle
- name: setula_thickness_um
  min: 0.3
  max: 0.3
  unit: um
  note: spacer cross-section
- name: terminal_thickness_um
  min: 0.3
  max: 0.3
  unit: um
  note: 'the spaced element: a 0.3 um membrane that would otherwise mat'
- name: printed_spacer_height_mm
  min: 0.3
  max: 1.2
  unit: mm
  note: my scaling; must exceed the soft contact lobe's own bulge so lobes never weld
    together
- name: printed_spacer_pitch_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: my scaling, one spacer per printed contact lobe
- name: printed_contact_lobe_width_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: coarse analogue of the 5 um terminal, sized to a TPU bridging span
- name: debris_trapping_groove_width_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: my scaling of the striae and grooved shaft region that collects particles
    away from contact faces
references:
- doi: 10.1080/00222938300770481
  arxiv: null
  title: The adherence of beetle tarsal setae to glass
  year: 1983
  resolved: true
- doi: 10.1186/s40851-017-0076-5
  arxiv: null
  title: 'Strongest grip on the rod: tarsal morphology and attachment of Japanese
    pine sawyer beetles'
  year: 2017
  resolved: true
tags:
- adhere
- clean
- capture
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'Different mechanism from the other cards: this one protects a compliant or
  adhesive contact from self-matting and from fouling, which matters directly for
  a gripper that also sweeps debris. Overlaps pad_bristle in geometry (a bristled
  tip) and touches the debris capture class, but its contribution is the spacer-on-the-back-of-the-contact
  idea plus the observation that particles end up between shafts, never on the terminals.
  Doubt: Stork 1983 supports the antimatting role by structure and observation across
  species, not by force measurement, and Voigt 2017 only infers it from the coagulation-avoidance
  of the 0.3 um terminals; no source quantified how much adhesion the spacers save.
  bio_scale_mm is the tarsomere that carries the spaced array (423-1264 um, Voigt
  2017); print_scale_mm is a fingertip pad segment since no printed version exists
  in these texts.'
provenance:
  query: beetle tarsal setae attachment
  seed: s115
  source: openalex
  worker: s115
  batch: 1
---

# Dorsal setulae antimatting spacers

Organism: Coleoptera (longhorn beetle Monochamus alternatus; leaf beetle Chrysolina polita and seven other species).

Structure. On the dorsal, non-adhesive face of each spatulate tarsal terminal sit 5-10 short setulae roughly 1.2 um long and 0.3 um thick, while the ventral face of the same terminal is the smooth spindle-shaped adhesive area surrounded by a ridge. Sectioned tarsi of Chrysolina polita and SEM of eight species show the same pattern: small projections restricted to the dry, non-contact side of the setal tip.

Function. They act as antimatting or spacing devices, keeping adjacent ultrathin compliant terminals from sticking to one another and coagulating into a useless clump, and they keep grit off the working face: contaminating particles were found lodged between setal shafts but not on the adhesive terminals.

Mechanism. Because the projections stand on the non-adhesive side, tip-to-tip contact happens only dry-side to dry-side at the spacer height, so a matted pair never forms a competing adhesive joint and the array peels open as one clean front. Confining contact to the small raised terminal face also concentrates wear and shedding at that face and leaves the grooved shaft region as the trap for debris, which is how the pad stays functional on dirty bark.

Scale: organism 0.42 to 1.26 mm; proposed brick 25 to 45 mm.

References:
- The adherence of beetle tarsal setae to glass (1983), doi:10.1080/00222938300770481
- Strongest grip on the rod: tarsal morphology and attachment of Japanese pine sawyer beetles (2017), doi:10.1186/s40851-017-0076-5

Notes. Different mechanism from the other cards: this one protects a compliant or adhesive contact from self-matting and from fouling, which matters directly for a gripper that also sweeps debris. Overlaps pad_bristle in geometry (a bristled tip) and touches the debris capture class, but its contribution is the spacer-on-the-back-of-the-contact idea plus the observation that particles end up between shafts, never on the terminals. Doubt: Stork 1983 supports the antimatting role by structure and observation across species, not by force measurement, and Voigt 2017 only infers it from the coagulation-avoidance of the 0.3 um terminals; no source quantified how much adhesion the spacers save. bio_scale_mm is the tarsomere that carries the spaced array (423-1264 um, Voigt 2017); print_scale_mm is a fingertip pad segment since no printed version exists in these texts.
