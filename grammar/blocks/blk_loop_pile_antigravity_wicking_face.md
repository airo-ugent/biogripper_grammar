---
id: blk_loop_pile_antigravity_wicking_face
name: Loop-pile antigravity wicking face
organism: none (loop-face hook-and-loop textile module carrying a fluid-transport
  and mounting layer)
structure: A dense field of crimped loop yarns, the loop half of a hook-and-loop fastener,
  surface-engineered so liquid moves through it directionally, backed by a patterned
  adhesive film on the loop face and coupled to a rigid sensing board; the hook half
  is what sticks the whole module to any textile, anywhere.
function: It pulls liquid off a surface against gravity and feeds it to a fixed functional
  zone while staying detachable and re-placeable on different textiles; for a cleaning
  gripper the same pile is both the reservoir that holds cleaning fluid near the contact
  zone and the counter-face that printed hooks grip.
mechanism: Capillary pressure in the tortuous sub-millimetre channels between loop
  filaments draws liquid along the pile and, because the yarn surface is patterned,
  biases the flow in one direction against gravity; the open pile simultaneously stores
  the liquid and presents thousands of loop targets so a hook face can be loaded in
  shear over the whole patch. Detachable mounting comes from hook engagement plus
  the patterned adhesive, which is why the module works on many textile types instead
  of one.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: pile_height_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; the source reports no pile dimensions
- name: printed_interstices_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: 'proposed FDM stand-in for yarn channels: bridged TPU loops or a coarse open
    lattice, one order of magnitude coarser than real pile'
- name: patch_diameter_mm
  min: 25
  max: 45
  unit: mm
  note: proposed fingertip patch
- name: adhesive_coverage_frac
  min: 0.2
  max: 0.6
  unit: '-'
  note: patterned film rather than full coverage, so channels stay open; fraction
    is my proposal
- name: transport_direction
  min: null
  max: null
  unit: null
  note: source claims directional antigravity transport from surface engineering but
    gives no flow rate, angle or distance
references:
- doi: 10.1021/acs.analchem.5c01624
  arxiv: null
  title: A Single Carbon Microyarn-Based Integrated Wearable Textile Sweat Sensor
    Built into a Hook-and-Loop Fastener.
  year: 2025
  resolved: true
tags:
- clean
- wipe
- adhere
- capture
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: pad_core already owns the printed-compliant-body-with-applied-skin
  idea (printed foam-TPU pad with taped friction skin, foamed TPU infill-independent
  friction face, microfoamed FDM lattice pad body); this card adds only the loop pile
  as a fluid-transport plus hook-capture face, so I rate it as a parameter extension
  of pad_core rather than a new tip. No print evidence of any kind, so both evidence
  lists are empty and everything numeric is a proposal (bio_scale_mm 10-40 mm is the
  size of such a textile module patch as implied by a wrist-worn sensor, my estimate;
  the abstract gives no dimensions). The honest reason confidence is 0.35: FDM at
  0.4 mm beads cannot build yarn-scale capillaries, so a printed lattice will not
  wick like terry or microfibre; the practical brick is a printed hook-and-hold scaffold
  with a glued-on microfibre or terry sleeve, which is why the tags stop short of
  claim-grade ''adhere''. Also note the source is a sweat-analysis wearable, so its
  fluid load is microlitres per hour, not a cleaning-media dose.'
provenance:
  query: 3D printed hook and loop fastener
  seed: h003
  source: s2
  worker: h003
  batch: 4
---

# Loop-pile antigravity wicking face

Organism: none (loop-face hook-and-loop textile module carrying a fluid-transport and mounting layer).

Structure. A dense field of crimped loop yarns, the loop half of a hook-and-loop fastener, surface-engineered so liquid moves through it directionally, backed by a patterned adhesive film on the loop face and coupled to a rigid sensing board; the hook half is what sticks the whole module to any textile, anywhere.

Function. It pulls liquid off a surface against gravity and feeds it to a fixed functional zone while staying detachable and re-placeable on different textiles; for a cleaning gripper the same pile is both the reservoir that holds cleaning fluid near the contact zone and the counter-face that printed hooks grip.

Mechanism. Capillary pressure in the tortuous sub-millimetre channels between loop filaments draws liquid along the pile and, because the yarn surface is patterned, biases the flow in one direction against gravity; the open pile simultaneously stores the liquid and presents thousands of loop targets so a hook face can be loaded in shear over the whole patch. Detachable mounting comes from hook engagement plus the patterned adhesive, which is why the module works on many textile types instead of one.

Scale: organism 10 to 40 mm; proposed brick 25 to 45 mm.

References:
- A Single Carbon Microyarn-Based Integrated Wearable Textile Sweat Sensor Built into a Hook-and-Loop Fastener. (2025), doi:10.1021/acs.analchem.5c01624

Notes. Overlap: pad_core already owns the printed-compliant-body-with-applied-skin idea (printed foam-TPU pad with taped friction skin, foamed TPU infill-independent friction face, microfoamed FDM lattice pad body); this card adds only the loop pile as a fluid-transport plus hook-capture face, so I rate it as a parameter extension of pad_core rather than a new tip. No print evidence of any kind, so both evidence lists are empty and everything numeric is a proposal (bio_scale_mm 10-40 mm is the size of such a textile module patch as implied by a wrist-worn sensor, my estimate; the abstract gives no dimensions). The honest reason confidence is 0.35: FDM at 0.4 mm beads cannot build yarn-scale capillaries, so a printed lattice will not wick like terry or microfibre; the practical brick is a printed hook-and-hold scaffold with a glued-on microfibre or terry sleeve, which is why the tags stop short of claim-grade 'adhere'. Also note the source is a sweat-analysis wearable, so its fluid load is microlitres per hour, not a cleaning-media dose.
