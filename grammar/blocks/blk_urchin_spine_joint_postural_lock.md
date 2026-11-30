---
id: blk_urchin_spine_joint_postural_lock
name: Urchin spine joint postural lock
organism: Diadema setosum (long-spined sea urchin)
structure: 'A spine joint carrying two effectors in parallel: intrinsic spine muscles
  that swing the spine, and the catch apparatus, a stiffening collar around the joint
  supplied from a radial nerve.'
function: The muscles spend effort only while moving; the collar then maintains spine
  posture, as in the shadow reaction where a falling shadow waves the spines. It also
  coordinates neighbours, since touching one element makes adjacent spines lean toward
  it.
mechanism: Nerve activity sets the collar's stiffness state while the muscles write
  the angle, so the pose is frozen by a stiffness switch sitting in series with the
  load path rather than by a geometric engagement. Darkening or electrical stimulation
  of the radial nerve softens the collar and releases the spines; a touch applied
  to the collar stiffens it, and a touch at an adjacent spine base softens it, which
  lowers ligament resistance to movement. Dynamic mechanical tests on the joint with
  the muscles severed show the collar's state changing independently of muscle tension.
bio_scale_mm:
- 3.0
- 15.0
print_scale_mm:
- 24.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- servo
- host_jaw
parameters:
- name: collar_wall_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: 'PROPOSED: thickness of the tightening band around the joint; sets the clamp
    normal force available at a given band tension.'
- name: socket_bore_mm
  min: 12.0
  max: 40.0
  unit: mm
  note: 'PROPOSED: the joint the collar wraps, sized so the brick works as a wrist
    or a finger-root joint on an iso50 or rm49 mount.'
- name: free_state_range_deg
  min: 20.0
  max: 60.0
  unit: deg
  note: 'PROPOSED, not from sources: deflection the unlocked collar must allow while
    the actuator positions the pad on a curved or cornered target.'
- name: lock_window_deg
  min: 0.0
  max: 10.0
  unit: deg
  note: 'From Diab and Gilly 1984: the strain a set catch survives, so it bounds how
    much contact deflection the held pose may take before the lock is overloaded.'
- name: stiffness_ratio_x
  min: 8.0
  max: 10.0
  unit: x
  note: Target free-to-locked stiffness ratio, from the order-of-magnitude change
    in urchin spine ligament.
- name: switch_time_s
  min: null
  max: null
  unit: s
  note: NOT REPORTED in this seed's abstracts. The Wilkie and Carnevali 2025 review
    abstract, which I saw in the sibling seed s017 hit list and cite below, puts nervously
    mediated mutable-collagenous-tissue stiffness change at under a second to a few
    minutes; a printed band lock would be faster, but no source here measures the
    print.
- name: actuator_duty_pct
  min: 5.0
  max: 30.0
  unit: '%'
  note: 'PROPOSED: share of a wiping cycle in which the mover must supply force once
    the collar holds - the write-then-hold split that this card is about; no source
    gives a duty figure.'
references:
- doi: 10.1242/jeb.115972
  arxiv: null
  title: Coordination between catch connective tissue and muscles through nerves in
    the spine joint of the sea urchin Diadema setosum
  year: 2015
  resolved: true
- doi: 10.1242/jeb.103.1.1
  arxiv: null
  title: Fine Structure and Mechanical Properties of the Catch Apparatus of the Sea-Urchin
    Spine, A Collagenous Connective Tissue with Muscle-Like Holding Capacity
  year: 1983
  resolved: true
- doi: 10.3390/encyclopedia5040185
  arxiv: null
  title: 'Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms'
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'Highest confidence of the three because the useful part is architecture, not
  chemistry: a low-power mover writes the angle and a passive collar in the load path
  freezes it, which is pure geometry to print (socket, compliant collar, tightening
  band). This maps onto the batch targets directly: a wrist or finger joint positioned
  by a tendon or an integrated Dynamixel servo, then held flush on a concave bowl
  or inside corner under contact disturbance without the actuator carrying the load,
  and released by the host jaw opening. OVERLAP: complements dxl_joint and dxl_wrist
  (both pending_drawing, no source card, listed as registry gaps in the batch brief)
  and flexure and return_strip, which also have no source card - this is the only
  card in the seed that speaks to those gaps, and the curator may prefer to attach
  it to a Dynamixel brick rather than promote it alone. It overlaps ratchet (blk_bird_tendon_lock)
  and intervertebral (blk_brittle_star_lock) in function but not in kind: those engage
  discrete teeth or a boss and recess, whereas this holds by clamping the whole joint
  and so tolerates pose error and does not need alignment. Third reference is from
  the SIBLING SEED: I read the s017 hit list to check overlap and saw that review''s
  abstract in my tool results, so it is cited, but the timescale and the phylum-wide
  context come from it, not from this seed''s hits - the curator may want it moved
  to the s017 cards. The nerve and humoral control itself is not printable and fails
  promotion criterion 2; the tactile stiffening response is reported only as behaviour.
  No print evidence of any kind, and bio_scale_mm is my inference of Diadema spine-joint
  collar size, not a reported dimension.'
provenance:
  query: sea urchin spine catch apparatus
  seed: s018
  source: crossref
  worker: s018
  batch: 1
---

# Urchin spine joint postural lock

Organism: Diadema setosum (long-spined sea urchin).

Structure. A spine joint carrying two effectors in parallel: intrinsic spine muscles that swing the spine, and the catch apparatus, a stiffening collar around the joint supplied from a radial nerve.

Function. The muscles spend effort only while moving; the collar then maintains spine posture, as in the shadow reaction where a falling shadow waves the spines. It also coordinates neighbours, since touching one element makes adjacent spines lean toward it.

Mechanism. Nerve activity sets the collar's stiffness state while the muscles write the angle, so the pose is frozen by a stiffness switch sitting in series with the load path rather than by a geometric engagement. Darkening or electrical stimulation of the radial nerve softens the collar and releases the spines; a touch applied to the collar stiffens it, and a touch at an adjacent spine base softens it, which lowers ligament resistance to movement. Dynamic mechanical tests on the joint with the muscles severed show the collar's state changing independently of muscle tension.

Scale: organism 3 to 15 mm; proposed brick 24 to 60 mm.

References:
- Coordination between catch connective tissue and muscles through nerves in the spine joint of the sea urchin Diadema setosum (2015), doi:10.1242/jeb.115972
- Fine Structure and Mechanical Properties of the Catch Apparatus of the Sea-Urchin Spine, A Collagenous Connective Tissue with Muscle-Like Holding Capacity (1983), doi:10.1242/jeb.103.1.1
- Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms (2025), doi:10.3390/encyclopedia5040185

Notes. Highest confidence of the three because the useful part is architecture, not chemistry: a low-power mover writes the angle and a passive collar in the load path freezes it, which is pure geometry to print (socket, compliant collar, tightening band). This maps onto the batch targets directly: a wrist or finger joint positioned by a tendon or an integrated Dynamixel servo, then held flush on a concave bowl or inside corner under contact disturbance without the actuator carrying the load, and released by the host jaw opening. OVERLAP: complements dxl_joint and dxl_wrist (both pending_drawing, no source card, listed as registry gaps in the batch brief) and flexure and return_strip, which also have no source card - this is the only card in the seed that speaks to those gaps, and the curator may prefer to attach it to a Dynamixel brick rather than promote it alone. It overlaps ratchet (blk_bird_tendon_lock) and intervertebral (blk_brittle_star_lock) in function but not in kind: those engage discrete teeth or a boss and recess, whereas this holds by clamping the whole joint and so tolerates pose error and does not need alignment. Third reference is from the SIBLING SEED: I read the s017 hit list to check overlap and saw that review's abstract in my tool results, so it is cited, but the timescale and the phylum-wide context come from it, not from this seed's hits - the curator may want it moved to the s017 cards. The nerve and humoral control itself is not printable and fails promotion criterion 2; the tactile stiffening response is reported only as behaviour. No print evidence of any kind, and bio_scale_mm is my inference of Diadema spine-joint collar size, not a reported dimension.
