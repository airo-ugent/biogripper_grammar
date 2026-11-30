---
id: blk_keyhole_limpet_hooked_tooth_broom
name: Keyhole limpet hooked tooth broom
organism: Megathura crenulata (giant keyhole limpet)
structure: 'A rhipidoglossan radula: a broad fan of numerous fine marginal teeth arranged
  around a single pair of large hook-shaped major lateral teeth, with two pairs of
  minor lateral teeth and one big central tooth at the middle.'
function: Works as a rake or broom rather than a grinder, brushing loose marine debris
  and food particles off the surface and sweeping the collected material inward toward
  the mouth.
mechanism: The dense marginal fan combs the surface while the two stiffer hooked laterals
  catch, peel and drag the heavier load; wear on the major laterals grows toward the
  front of the band, showing they carry the scraping force. Curved tines mean material
  is moved only on the pull stroke, so a return stroke lifts the load clear instead
  of spilling it back.
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: marginal_tooth_rows
  min: 6
  max: 30
  unit: rows
  note: source says 'numerous marginal teeth' without a count (Ukmar 2015)
- name: major_lateral_hooks
  min: 2
  max: 2
  unit: teeth
  note: one pair (Ukmar 2015)
- name: minor_lateral_pairs
  min: 2
  max: 2
  unit: pairs
  note: two pairs (Ukmar 2015)
- name: tine_height_mm
  min: 5
  max: 18
  unit: mm
  note: proposed for a printed broom head
- name: tine_spacing_mm
  min: 1.5
  max: 6
  unit: mm
  note: proposed; sets the smallest debris size the comb can catch
- name: hook_tip_radius_mm
  min: 0.8
  max: 4
  unit: mm
  note: proposed; tighter hooks hold, looser hooks release
- name: hook_included_angle_deg
  min: 30
  max: 90
  unit: deg
  note: proposed from the hook-like lateral tooth form (Ukmar 2015)
- name: central_tooth_width_pct
  min: 8
  max: 20
  unit: '% of band width'
  note: the large central tooth scaled as a share of band width; proposed
references:
- doi: 10.1016/j.jsb.2015.09.021
  arxiv: null
  title: 'The giant keyhole limpet radular teeth: A naturally-grown harvest machine'
  year: 2015
  resolved: true
- doi: 10.3389/fmars.2022.1038644
  arxiv: null
  title: A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization
    of limpet teeth
  year: 2022
  resolved: true
tags:
- brush
- capture
- clean
- scrape
- wipe
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: direct sibling of pad_bristle (insect grooming setae and combs),
  but adds the asymmetric fan layout (fine marginal teeth plus two load-bearing hooked
  laterals) and the rule that tine spacing, not bristle count, sets the captured debris
  size. Overlaps the rasp-band card in function; kept separate because the biology
  is a broom that moves loose material rather than a grinder that shears attached
  material. No printed evidence in any source. Bio scale again taken from the 2-5
  mm protruded radula length in the CtCBP-1 full text; Ukmar gives no mm figures.'
provenance:
  query: limpet radula teeth feeding
  seed: s068
  source: openalex
  worker: s068
  batch: 1
---

# Keyhole limpet hooked tooth broom

Organism: Megathura crenulata (giant keyhole limpet).

Structure. A rhipidoglossan radula: a broad fan of numerous fine marginal teeth arranged around a single pair of large hook-shaped major lateral teeth, with two pairs of minor lateral teeth and one big central tooth at the middle.

Function. Works as a rake or broom rather than a grinder, brushing loose marine debris and food particles off the surface and sweeping the collected material inward toward the mouth.

Mechanism. The dense marginal fan combs the surface while the two stiffer hooked laterals catch, peel and drag the heavier load; wear on the major laterals grows toward the front of the band, showing they carry the scraping force. Curved tines mean material is moved only on the pull stroke, so a return stroke lifts the load clear instead of spilling it back.

Scale: organism 2 to 5 mm; proposed brick 30 to 70 mm.

References:
- The giant keyhole limpet radular teeth: A naturally-grown harvest machine (2015), doi:10.1016/j.jsb.2015.09.021
- A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization of limpet teeth (2022), doi:10.3389/fmars.2022.1038644

Notes. Overlap: direct sibling of pad_bristle (insect grooming setae and combs), but adds the asymmetric fan layout (fine marginal teeth plus two load-bearing hooked laterals) and the rule that tine spacing, not bristle count, sets the captured debris size. Overlaps the rasp-band card in function; kept separate because the biology is a broom that moves loose material rather than a grinder that shears attached material. No printed evidence in any source. Bio scale again taken from the 2-5 mm protruded radula length in the CtCBP-1 full text; Ukmar gives no mm figures.
