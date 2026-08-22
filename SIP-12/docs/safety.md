# Safety Boundary

SIP-12 is a research architecture, not a certified flight system or official emergency-warning product.

## Core rules

1. **Fail closed for high-risk ambiguity.**
2. **Never infer irreversible actions from weak evidence.**
3. **Preserve source authority and confidence.**
4. **Quarantine conflict rather than forcing certainty.**
5. **Stage firmware or policy changes before durable application.**
6. **Prefer protective actions under uncertainty only when the action is genuinely fail-safe.**

## Emergency-warning boundary

The device may generate local guidance only as interpretation of an official or trusted alert. It must not invent hazard authority. It must label:

- alert source;
- alert age;
- map data age;
- route confidence;
- local cache confidence;
- action posture;
- uncertainty state.

## Deep-space boundary

A remote spacecraft or explorer should use SIP-12 for bounded action posture, staged rules, and conservative safety recovery. It should not directly rewrite critical firmware from a single weak parcel.
