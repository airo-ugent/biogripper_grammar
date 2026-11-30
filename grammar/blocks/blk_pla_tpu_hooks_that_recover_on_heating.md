---
id: blk_pla_tpu_hooks_that_recover_on_heating
name: PLA/TPU hooks that recover on heating
organism: No taxon named; burdock-derived hook-and-loop geometry (abstract says only
  bio-inspired hook geometries)
structure: A sandwich laminate - stiff shape-memory PLA skins bonded to a compliant
  TPU core - printed into an array of interlocking hooks, in both single-hook and
  double-hook forms.
function: Provides a reusable mechanical interlock face that can be told to give way
  under load and then restored to its original hook shape with heat, instead of being
  discarded once the hooks have sagged.
mechanism: 'The architecture decouples what the two polymers do: PLA stores and recovers
  the programmed deformation, TPU takes the ductile bending, so recoverability and
  load-bearing can be tuned separately. Activating near the PLA cold-crystallisation
  regime rather than near its glass transition gives uniformly high shape fixity and
  recoverability across all lay-ups. The double-hook shares load between two flanks,
  which suppresses the interfacial delamination that a single-hook column suffers
  and keeps both peak force and dissipated energy stable over cycles with thermal
  recovery.'
bio_scale_mm:
- 6.0
- 15.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- PLA/TPU shape-memory sandwich laminates printed with bio-inspired single and double
  hook geometries; process stated only as multi-material additive manufacturing, no
  FDM/filament wording in what I read; Homssi et al. 2026
actuation:
- other
- passive
- host_jaw
parameters:
- name: material pair
  min: null
  max: null
  unit: null
  note: stiff shape-memory PLA + compliant TPU; monolithic PLA performed worse in
    cyclic interlocking
- name: laminate architecture
  min: null
  max: null
  unit: null
  note: spatially organised sandwich; architecture set how stable recovery was when
    programmed near Tg
- name: activation regime
  min: null
  max: null
  unit: null
  note: 'two temperatures tested: near glass transition (architecture-dependent recovery)
    vs near cold crystallisation (uniformly high fixity and recoverability)'
- name: hook multiplicity
  min: 1
  max: 2
  unit: hooks per element
  note: double hook distributed the load, stopped delamination, held force and dissipated
    energy over cycling
- name: cyclic recoverability
  min: null
  max: null
  unit: null
  note: single hooks fatigued from stress localisation; no numeric count in the abstract
- name: activation temperature
  min: null
  max: null
  unit: degC
  note: not quantified in the abstract I read; the curator needs the paper's DSC numbers
    before templating
references:
- doi: 10.1088/1361-665x/ae65ea
  arxiv: null
  title: Thermally recoverable PLA/TPU hooks for durable 4D-printed mechanical interlocks
  year: 2026
  resolved: true
tags:
- adhere
- lock
- capture
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Closest neighbours are blk_shape_memory_hook_thermal_release (a photocurable
  thiol-acrylate vitrimer, i.e. SLA) and blk_print_speed_programmed_pla_bilayer; neither
  is a PLA/TPU hook laminate, so this is the batch''s only printed-hook interlock
  with a recovery route. Abstract only - no full text was available for this hit -
  so every numeric parameter came back null rather than guessed. Deliberately kept
  out of fdm_evidence: the abstract says 4D-printed and multi-material additive manufacturing
  plus PLA and TPU but never says fused filament or FDM, and the rule forbids inferring
  the process. bio_scale_mm is the burdock-type hook-array scale implied by the geometry
  (burr-level 6-15 mm), not a size this source measured; flag it if the curator wants
  it blank. print_scale_mm 20-60 mm hook patch, matching the dirt-tolerant burdock
  hook card so the two can share a fingertip template; that one supplies the geometry
  and this one the recovery trick, which is what makes a printed hook face survive
  a whole cleaning session.'
provenance:
  query: hook and loop fastener mechanics
  seed: ro007
  source: openalex
  worker: ro007
  batch: 3
---

# PLA/TPU hooks that recover on heating

Organism: No taxon named; burdock-derived hook-and-loop geometry (abstract says only bio-inspired hook geometries).

Structure. A sandwich laminate - stiff shape-memory PLA skins bonded to a compliant TPU core - printed into an array of interlocking hooks, in both single-hook and double-hook forms.

Function. Provides a reusable mechanical interlock face that can be told to give way under load and then restored to its original hook shape with heat, instead of being discarded once the hooks have sagged.

Mechanism. The architecture decouples what the two polymers do: PLA stores and recovers the programmed deformation, TPU takes the ductile bending, so recoverability and load-bearing can be tuned separately. Activating near the PLA cold-crystallisation regime rather than near its glass transition gives uniformly high shape fixity and recoverability across all lay-ups. The double-hook shares load between two flanks, which suppresses the interfacial delamination that a single-hook column suffers and keeps both peak force and dissipated energy stable over cycles with thermal recovery.

Scale: organism 6 to 15 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- PLA/TPU shape-memory sandwich laminates printed with bio-inspired single and double hook geometries; process stated only as multi-material additive manufacturing, no FDM/filament wording in what I read; Homssi et al. 2026

References:
- Thermally recoverable PLA/TPU hooks for durable 4D-printed mechanical interlocks (2026), doi:10.1088/1361-665x/ae65ea

Notes. Closest neighbours are blk_shape_memory_hook_thermal_release (a photocurable thiol-acrylate vitrimer, i.e. SLA) and blk_print_speed_programmed_pla_bilayer; neither is a PLA/TPU hook laminate, so this is the batch's only printed-hook interlock with a recovery route. Abstract only - no full text was available for this hit - so every numeric parameter came back null rather than guessed. Deliberately kept out of fdm_evidence: the abstract says 4D-printed and multi-material additive manufacturing plus PLA and TPU but never says fused filament or FDM, and the rule forbids inferring the process. bio_scale_mm is the burdock-type hook-array scale implied by the geometry (burr-level 6-15 mm), not a size this source measured; flag it if the curator wants it blank. print_scale_mm 20-60 mm hook patch, matching the dirt-tolerant burdock hook card so the two can share a fingertip template; that one supplies the geometry and this one the recovery trick, which is what makes a printed hook face survive a whole cleaning session.
