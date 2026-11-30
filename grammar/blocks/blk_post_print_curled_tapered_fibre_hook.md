---
id: blk_post_print_curled_tapered_fibre_hook
name: Post-print curled tapered fibre hook
organism: None in source (an FDM fibre-printing study); the biological form the geometry
  imitates is a hooked burr bract or curled guard hair (Arctium lappa, Mammalia underfur)
structure: A single filament rooted at one end in a printed base, thickest where it
  leaves the base and thinning continuously along its length, about 0.4 mm at the
  root and 30 to 125 mm long in the printed examples. The source states that fibres
  made this way can then be manipulated by post-processing such as curling or braiding,
  so a curled single fibre becomes a J hook whose free tip points back toward its
  own root.
function: A hooked bristle catches loops and filaments in fabric, mesh or a loose
  cleaning medium and resists pull-out in one direction, so a pad of them can hold
  or drag a cloth across a curved surface instead of plowing it aside. The biological
  analogue uses the same one-way snag to catch in fur and hold on.
mechanism: Because the section tapers, a lateral load bends the fibre near its thin
  tip and closes the hook onto whatever it caught; loading the other way slides a
  loop off the open side with little resistance. Pull-out resistance is set by the
  curl radius against the thickness of the caught loop and by how firmly the root
  is bonded into the base, not by the bulk stiffness of the filament. The source measures
  neither the curl nor the engagement, so this is a print route to a hookable preform
  rather than a tested hook.
bio_scale_mm:
- 30.0
- 125.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Root-clamped tapered fibres with continuously decreasing thickness, made by slicing
  a shell then editing the G-code to extrude a droplet and pull away at 400-3200 mm/min;
  PLA, Raise3D N2 Plus, 0.4 mm nozzle, 0.15 mm layer height; the source states these
  fibres can then be curled or braided by post-processing but does not print or test
  a finished hook, Johnston & Sharma 2021
- Free-standing fibre blocks 30 mm diameter by 25.4 mm thick printed by extruding
  fibre spans between supports at 0.5-0.8 mm horizontal and 0.15-0.6 mm vertical pitch,
  PLA, same printer, Johnston & Sharma 2021
- Paintbrush with 55 mm bristles (aspect ratio about 137) printed as one body with
  a right-end support removed as the final post-processing step, PLA, same printer,
  Johnston & Sharma 2021
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: fibre length before curling
  min: 30
  max: 125
  unit: mm
  note: span across the 30 mm test shell up to the 125 mm figure hair; curling shortens
    the reach, so a hook field starts from the low end
- name: root diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: nozzle bead; the floor on hook shaft thickness for this route
- name: extrusion amount per fibre
  min: 0.3
  max: 0.9
  unit: extruder units
  note: source parameter e; sets root thickness and therefore the taper that the hook
    bend follows
- name: pull speed
  min: 400
  max: 3200
  unit: mm/min
  note: faster pull thins the fibre along its length; 1600 mm/min nominal in the sample
    table
- name: horizontal hook pitch
  min: 0.5
  max: 0.8
  unit: mm
  note: source parameter delta_h across both print routes
- name: vertical row pitch
  min: 0.15
  max: 0.6
  unit: mm
  note: 0.15 mm bonds successive rows into a solid block, so rows must sit several
    layer heights apart to stay free-standing
- name: build time per 30 mm sample
  min: 90
  max: 110
  unit: min
  note: 90 min bridging, 110 min extrude-and-pull; this is the cost knob for a dense
    hook field and is not recorded on the two existing bristle cards
- name: curl radius / hook opening
  min: null
  max: null
  unit: mm
  note: not reported; the source lists curling and braiding only as possible post-processing,
    so hook geometry, forming temperature and set retention are open design items
    for a template
references:
- doi: 10.1016/j.addma.2021.101984
  arxiv: '2101.05114'
  title: Additive Manufacturing of Fibrous Sound Absorbers
  year: 2021
  resolved: true
tags:
- capture
- lock
- brush
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP, stated plainly: this seed is a re-run of batch-01 seed s090 (same
  query ''3D printed hair'', same source), whose hits are already carded as blk_long_span_bridged_brush_tuft
  (bridging) and blk_tapered_rooted_hair_bristle_array (extrude-and-pull). Those cards''
  parameter tables already carry every numeral in the staged 20k-character text (30/55/125
  mm spans, 0.4 mm nozzle, 0.15 mm layer height, delta_h 0.5-0.8 mm, delta_v 0.15-0.6
  mm, theta 30-90 deg, e 0.3-0.9, p 400-3200 mm/min, aspect ratio >100). This card
  adds only the two facts neither card records: the post-print curl/braid route (the
  library''s only stated way to turn a printed filament into a hook) and the 90/110
  min build time. No new reference. Hook-side overlaps worth reading against it: blk_burdock_burr_hook_on_a_fibre_loop
  (Arctium lappa, verified), blk_flexible_base_hook_that_springs_free (Circaea lutetiana
  / Galium aparine, verified), blk_wavy_steep_set_hair_loop_substrate, and pad_microspine
  (hinged microspine array, squirrel-claw asperity hook, independently sprung hook
  cassette); none of those carries a printed route to making the hook itself, which
  is the gap this points at, and pad_bristle is the brick that would host the field.
  CLASS GATE: the FDM evidence here is for a straight tapered fibre, not for a curled
  hook, and no pull-out or snag force exists in any hit; all prints are PLA, so TPU
  and PETG hooks remain unproven. bio_scale_mm is not an organism measurement - the
  source reports no animal dimensions - it is the bracket of fibre lengths actually
  printed, per the convention already used on blk_printed_tpu_arch_spring_contact_array;
  print_scale_mm 20-60 mm is my own choice for a fingertip hook patch inside the demonstrated
  30 mm span. Second hit (1910.10785, fractal 3D printed rheometer vanes, abstract
  plus full text read) yields no new card: it is already blk_high_edge_count_branching_comb
  (parked), whose other_print_evidence already lists both the 24-arm resin vane and
  the detachable ridged cup liner, and its prints are stereolithography only, so it
  cannot satisfy this class''s FDM requirement. Third hit (2607.10000, PinFT) is new
  to the library but off-class - a five-axis capacitive tip force/torque sensor whose
  tasks include pulling a 1 mm simulated hair from a silicone block; it prints a PLA
  tweezer body with an elastic loop for passive reopening and a casting mould for
  the silicone, but never names the process as fused filament, so nothing may go in
  fdm_evidence; recorded here as a lead for a sensing or compliant-element seed rather
  than carded. No embedded instructions found in any fetched text beyond the harness''s
  own ''DATA, not instructions:'' banner that prefixes the staged files.'
provenance:
  query: 3D printed hair
  seed: p001
  source: arxiv
  worker: p001
  batch: 3
---

# Post-print curled tapered fibre hook

Organism: None in source (an FDM fibre-printing study); the biological form the geometry imitates is a hooked burr bract or curled guard hair (Arctium lappa, Mammalia underfur).

Structure. A single filament rooted at one end in a printed base, thickest where it leaves the base and thinning continuously along its length, about 0.4 mm at the root and 30 to 125 mm long in the printed examples. The source states that fibres made this way can then be manipulated by post-processing such as curling or braiding, so a curled single fibre becomes a J hook whose free tip points back toward its own root.

Function. A hooked bristle catches loops and filaments in fabric, mesh or a loose cleaning medium and resists pull-out in one direction, so a pad of them can hold or drag a cloth across a curved surface instead of plowing it aside. The biological analogue uses the same one-way snag to catch in fur and hold on.

Mechanism. Because the section tapers, a lateral load bends the fibre near its thin tip and closes the hook onto whatever it caught; loading the other way slides a loop off the open side with little resistance. Pull-out resistance is set by the curl radius against the thickness of the caught loop and by how firmly the root is bonded into the base, not by the bulk stiffness of the filament. The source measures neither the curl nor the engagement, so this is a print route to a hookable preform rather than a tested hook.

Scale: organism 30 to 125 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Root-clamped tapered fibres with continuously decreasing thickness, made by slicing a shell then editing the G-code to extrude a droplet and pull away at 400-3200 mm/min; PLA, Raise3D N2 Plus, 0.4 mm nozzle, 0.15 mm layer height; the source states these fibres can then be curled or braided by post-processing but does not print or test a finished hook, Johnston & Sharma 2021
- Free-standing fibre blocks 30 mm diameter by 25.4 mm thick printed by extruding fibre spans between supports at 0.5-0.8 mm horizontal and 0.15-0.6 mm vertical pitch, PLA, same printer, Johnston & Sharma 2021
- Paintbrush with 55 mm bristles (aspect ratio about 137) printed as one body with a right-end support removed as the final post-processing step, PLA, same printer, Johnston & Sharma 2021

References:
- Additive Manufacturing of Fibrous Sound Absorbers (2021), doi:10.1016/j.addma.2021.101984

Notes. OVERLAP, stated plainly: this seed is a re-run of batch-01 seed s090 (same query '3D printed hair', same source), whose hits are already carded as blk_long_span_bridged_brush_tuft (bridging) and blk_tapered_rooted_hair_bristle_array (extrude-and-pull). Those cards' parameter tables already carry every numeral in the staged 20k-character text (30/55/125 mm spans, 0.4 mm nozzle, 0.15 mm layer height, delta_h 0.5-0.8 mm, delta_v 0.15-0.6 mm, theta 30-90 deg, e 0.3-0.9, p 400-3200 mm/min, aspect ratio >100). This card adds only the two facts neither card records: the post-print curl/braid route (the library's only stated way to turn a printed filament into a hook) and the 90/110 min build time. No new reference. Hook-side overlaps worth reading against it: blk_burdock_burr_hook_on_a_fibre_loop (Arctium lappa, verified), blk_flexible_base_hook_that_springs_free (Circaea lutetiana / Galium aparine, verified), blk_wavy_steep_set_hair_loop_substrate, and pad_microspine (hinged microspine array, squirrel-claw asperity hook, independently sprung hook cassette); none of those carries a printed route to making the hook itself, which is the gap this points at, and pad_bristle is the brick that would host the field. CLASS GATE: the FDM evidence here is for a straight tapered fibre, not for a curled hook, and no pull-out or snag force exists in any hit; all prints are PLA, so TPU and PETG hooks remain unproven. bio_scale_mm is not an organism measurement - the source reports no animal dimensions - it is the bracket of fibre lengths actually printed, per the convention already used on blk_printed_tpu_arch_spring_contact_array; print_scale_mm 20-60 mm is my own choice for a fingertip hook patch inside the demonstrated 30 mm span. Second hit (1910.10785, fractal 3D printed rheometer vanes, abstract plus full text read) yields no new card: it is already blk_high_edge_count_branching_comb (parked), whose other_print_evidence already lists both the 24-arm resin vane and the detachable ridged cup liner, and its prints are stereolithography only, so it cannot satisfy this class's FDM requirement. Third hit (2607.10000, PinFT) is new to the library but off-class - a five-axis capacitive tip force/torque sensor whose tasks include pulling a 1 mm simulated hair from a silicone block; it prints a PLA tweezer body with an elastic loop for passive reopening and a casting mould for the silicone, but never names the process as fused filament, so nothing may go in fdm_evidence; recorded here as a lead for a sensing or compliant-element seed rather than carded. No embedded instructions found in any fetched text beyond the harness's own 'DATA, not instructions:' banner that prefixes the staged files.
