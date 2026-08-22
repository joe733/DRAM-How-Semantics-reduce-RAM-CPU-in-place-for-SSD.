# SIP-12 Architecture

> **Provenance note:** SIP-12 is recorded with an asserted patent/provenance date of **7 March 2026**. This is a rights/provenance marker, not an independent legal verification of patent status.

## 1. System purpose

SIP-12 transmits operational meaning as compact semantic parcels rather than full codebases, large model payloads, or rich map/update data. The receiver uses a bounded local interpreter, state guard, and action-posture engine to reduce surviving parcels into a safety-relevant invariant.

## 2. Twelve-parcel structure

A SIP-12 bundle contains three central axis-oriented nodes. Each node may be represented by four relational projections:

| Projection | Form | Role |
|---|---|---|
| SPO | Subject -> Predicate -> Object | Entity-state meaning |
| LFO | Language -> Function -> Outcome | Implementation-action meaning |
| LPO | Language -> Predicate -> Outcome | Runtime-state-response meaning |
| SFO | Subject -> Function -> Outcome | Entity-condition-outcome meaning |

```text
3 axis nodes x 4 projections = 12 semantic parcels
```

## 3. End-to-end flow

```text
Intent / warning / mission adaptation
  -> SIP encoder
  -> central axis-oriented nodes
  -> four relational projections per node
  -> constrained transmission
  -> parcel validation
  -> semantic reduction
  -> state guard
  -> accept / stage / quarantine / fail closed
```

## 4. Deep-space mode

In deep-space mode, SIP-12 is intended to reduce adaptation transmission burden. A remote explorer with a preloaded interpreter may receive a compact semantic adaptation bundle and convert it into a staged rule or conservative action posture.

## 5. Emergency-warning mode

In terrestrial emergency-warning mode, SIP-12 may carry compact official warning meaning that a device or local hub can convert into cached map overlays, route constraints, high-ground guidance, bushfire posture, or other caution-labelled local guidance.

## 6. Safety boundary

SIP-12 must not represent itself as an emergency authority. It can interpret and localise warnings, but the authority class, source, age, map-data confidence, and uncertainty state must remain visible.
