---
id: blk_weak_stem_mount_on_strong_hook
name: Weak-stem mount on strong hook
organism: Arctium minus (lesser burdock) fruit head and its supporting stem
structure: A fruit head of about 100 hooked bracts seated in a basal cup around the
  ovary and carried on a stem that is turgid and leafy early in the season and brown,
  dry and shrunken later, while the bract hooks themselves stay hard and intact.
function: 'One plant needs two opposite things from the same organ: the immature fruit
  must be defended on the living stem while the seeds develop, and the ripe fruit
  must leave at the lightest touch. The force needed to pull the fruit from the stem
  is at its highest when green and falls far below the fracture force of the hooks
  once the plant dries.'
mechanism: 'It is a two-interface design with deliberately unequal strengths: a strong
  cellulose-composite hook and a weak, desiccating mount, so any service load is answered
  by the mount giving way and the load never reaches the hook''s fracture stress.
  The hook therefore keeps its full geometry and grip in transit instead of chipping,
  and transfer to a passing host happens at the lowest force the system permits, at
  the cost of a single-use attachment. Read as a brick rule: carry a hook pad on a
  compliant or calibrated neck that yields below the force that would break the hooks,
  so an aggressive hook-faced fingertip grabs hard yet sheds a snagged cloth, a fouled
  pad or an overload at a known pull force rather than destroying itself.'
bio_scale_mm:
- 14.0
- 26.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
- pneumatic
parameters:
- name: fruit head diameter
  min: 14
  max: 26
  unit: mm
  note: diameters of the fruit specimens tested (Saunders Table 1)
- name: hooks per mount
  min: 100
  max: 100
  unit: count
  note: about 100 hooked bracts per fruit, so the mount carries the array load
- name: single-hook fracture force
  min: 0.00095
  max: 0.00127
  unit: N
  note: per-hook separation/fracture loads; the ceiling the mount must stay below
- name: mount detachment force
  min: null
  max: null
  unit: null
  note: 'reported only qualitatively: highest while the fruit is green, far below
    hook fracture once brown and dry'
- name: printed release-neck diameter
  min: 0.6
  max: 2.0
  unit: mm
  note: my proposal for the calibrated yield neck between hook pad and fingertip body;
    no source value
- name: printed pad release force
  min: 5
  max: 40
  unit: N
  note: my proposal for a whole fingertip patch so it does not release under its own
    wiping load; not a source figure
- name: hook count on printed pad
  min: 100
  max: 1500
  unit: count
  note: scaled from the natural array plus the 100-150 N per-finger wiping normal
    load used elsewhere in this batch, with ~1 mN per natural hook
references:
- doi: 10.1186/s40638-015-0028-5
  arxiv: null
  title: A biomimetic study of natural attachment mechanisms - Arctium minus part
    1
  year: 2015
  resolved: true
- doi: 10.1098/rsif.2012.0913
  arxiv: null
  title: Mechanics of plant fruit hooks
  year: 2013
  resolved: true
- doi: 10.1098/rsif.2018.0206
  arxiv: null
  title: Design principles of hair-like structures as biological machines
  year: 2018
  resolved: true
tags:
- capture
- lock
- adhere
- clean
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Distinct mechanism from the two hook cards even though the organism repeats
  blk_burdock_burr_hooked_bract_array: here the brick is the MOUNT, not the hook geometry,
  and the transferable rule is an intentional strength split so the sacrificial joint
  is away from the working surface. That makes it a candidate keeper for consumable
  cleaning-media carriers (a hook pad that drops a fouled microfiber sleeve at a set
  pull force) and it pairs with blk_host_jaw and pad tips rather than overlapping
  them; the closest existing neighbours are blk_burdock_burr_hook_array (hook geometry,
  no mount) and blk_elytral_setae_spring_latch. The force-asymmetry claim is Saunders''
  observation of the plant life cycle, quoted from the full text, not a measurement,
  so the numbers attached to it are the per-hook fracture loads only; Chen 2013 and
  Seale 2018 are cited from abstracts as the elastic-beam and array-geometry support
  for designing the two strength levels. No printed replica in any source, so both
  evidence lists are empty. The 100-150 N per-finger wiping figure in the third parameter
  is from the batch brief, not from these papers, and is marked as such.'
provenance:
  query: burr hook attachment animal fur dispersal mechanics
  seed: o003
  source: openalex
  worker: o003
  batch: 2
---

# Weak-stem mount on strong hook

Organism: Arctium minus (lesser burdock) fruit head and its supporting stem.

Structure. A fruit head of about 100 hooked bracts seated in a basal cup around the ovary and carried on a stem that is turgid and leafy early in the season and brown, dry and shrunken later, while the bract hooks themselves stay hard and intact.

Function. One plant needs two opposite things from the same organ: the immature fruit must be defended on the living stem while the seeds develop, and the ripe fruit must leave at the lightest touch. The force needed to pull the fruit from the stem is at its highest when green and falls far below the fracture force of the hooks once the plant dries.

Mechanism. It is a two-interface design with deliberately unequal strengths: a strong cellulose-composite hook and a weak, desiccating mount, so any service load is answered by the mount giving way and the load never reaches the hook's fracture stress. The hook therefore keeps its full geometry and grip in transit instead of chipping, and transfer to a passing host happens at the lowest force the system permits, at the cost of a single-use attachment. Read as a brick rule: carry a hook pad on a compliant or calibrated neck that yields below the force that would break the hooks, so an aggressive hook-faced fingertip grabs hard yet sheds a snagged cloth, a fouled pad or an overload at a known pull force rather than destroying itself.

Scale: organism 14 to 26 mm; proposed brick 40 to 70 mm.

References:
- A biomimetic study of natural attachment mechanisms - Arctium minus part 1 (2015), doi:10.1186/s40638-015-0028-5
- Mechanics of plant fruit hooks (2013), doi:10.1098/rsif.2012.0913
- Design principles of hair-like structures as biological machines (2018), doi:10.1098/rsif.2018.0206

Notes. Distinct mechanism from the two hook cards even though the organism repeats blk_burdock_burr_hooked_bract_array: here the brick is the MOUNT, not the hook geometry, and the transferable rule is an intentional strength split so the sacrificial joint is away from the working surface. That makes it a candidate keeper for consumable cleaning-media carriers (a hook pad that drops a fouled microfiber sleeve at a set pull force) and it pairs with blk_host_jaw and pad tips rather than overlapping them; the closest existing neighbours are blk_burdock_burr_hook_array (hook geometry, no mount) and blk_elytral_setae_spring_latch. The force-asymmetry claim is Saunders' observation of the plant life cycle, quoted from the full text, not a measurement, so the numbers attached to it are the per-hook fracture loads only; Chen 2013 and Seale 2018 are cited from abstracts as the elastic-beam and array-geometry support for designing the two strength levels. No printed replica in any source, so both evidence lists are empty. The 100-150 N per-finger wiping figure in the third parameter is from the batch brief, not from these papers, and is marked as such.
