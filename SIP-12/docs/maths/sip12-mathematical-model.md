# SIP-12 Mathematical Model

## 1. Notation

| Symbol | Meaning |
|---|---|
| `M` | Intended operational meaning |
| `N_j` | Central axis-oriented node `j` |
| `P_{j,k}` | Projection `k` of node `j` |
| `R` | Semantic reduction function |
| `I` | Recovered invariant |
| `q` | Independent parcel damage probability |
| `s` | Parcel survival probability, `s = 1 - q` |
| `n` | Number of parcels, `n = 12` |

## 2. Projection model

```text
M -> {N1, N2, N3}
N_j -> {SPO_j, LFO_j, LPO_j, SFO_j}
```

Each coherent projection should reduce to a bounded invariant:

```text
R(P_{j,k}) -> I_j
```

## 3. Any-parcel invariant recovery

If one coherent parcel can recover a bounded safety invariant:

```text
P_any(q) = 1 - q^12
```

This is the optimistic model and should apply only to low-risk or protective posture recovery.

## 4. One-survivor-per-triple posture recovery

If each of the three axis nodes must contribute at least one surviving projection:

```text
P_group(q) = (1 - q^4)^3
```

This is stricter and better represents full action posture recovery.

## 5. At-least-k parcel confidence recovery

```text
P_>=k(q) = sum from i=k to 12 of C(12,i)(1-q)^i q^(12-i)
```

This supports confidence gating. Firmware staging may require stronger support than temporary protective posture.

## 6. Transmission time

For payload size `B` bytes and link rate `r` bits per second:

```text
T(B,r) = 8B / r
```

Reduction factor against conventional payload size `C`:

```text
F(C,B_sip) = C / B_sip
```

## 7. Timing targets

| Context | Link assumption | Payload assumption | Time |
|---|---:|---:|---:|
| Deep-space constrained uplink | 1 kbps | 5 KB | 40 s |
| Deep-space constrained uplink | 1 kbps | 7.5 KB | 60 s |
| Terrestrial emergency link | 100 kbps | 12.5 KB | 1 s |
| Terrestrial emergency link | 100 kbps | 25 KB | 2 s |

## 8. Example at q = 0.75

```text
P_any = 1 - 0.75^12 ~= 96.8%
P_group = (1 - 0.75^4)^3 ~= 32.0%
P_>=3 ~= 60.9%
```

Interpretation: if one survivor can recover a bounded safety invariant, recovery remains high even under severe parcel damage. Full three-part posture recovery is stricter and should be supported with retransmission, caching, multi-channel relay, or extra parcels.
