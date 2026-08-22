# Evaluation Plan

## Research questions

1. Can a receiver recover a bounded safety invariant from one or more surviving SIP-12 parcels?
2. How does recovery probability vary with independent parcel damage probability?
3. What is the false-acceptance rate under damaged or falsified parcels?
4. How much transmission-time reduction is achieved compared with conventional code/model payloads?
5. How should decision thresholds change for protective versus irreversible actions?

## Metrics

- correct invariant recovery rate;
- false acceptance rate;
- quarantine rate;
- fail-closed rate;
- minimum parcels required for action posture;
- payload bytes transmitted;
- transmission time at target link rates;
- reduction factor against conventional payloads.

## Initial experiments

1. Encode engine-overheat response as three axis nodes.
2. Generate twelve relational projections.
3. Randomly damage parcels at q = 0.25, 0.50, 0.75, 0.90.
4. Attempt invariant recovery from surviving projections.
5. Compare optimistic any-survivor recovery with stricter one-per-triple recovery.
6. Record action decision: accept, stage, quarantine, fail closed.

## Evidence boundary

The included maths and simulators are model outputs, not field measurements. They are intended to support research planning and falsifiable validation.
