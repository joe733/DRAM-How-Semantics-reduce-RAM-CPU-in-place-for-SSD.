# DRM — Dynamic Runtime Materialisation

## Public formalisation

**Dynamic Runtime Materialisation (DRM)** is the SPOLFO runtime layer that turns
a selected reduced semantic identity into the transient material state required
by the current execution path.

DRM is **not DRAM**. DRAM is a physical volatile-memory technology. DRM is a
runtime architecture concept.

## Layer model

Let:

- `C` denote the bounded CPU-side PF hedge;
- `H` denote the immediate hot state served from RAM;
- `D` denote the DRM materialisation operation;
- `S` denote the persistent reduced state space;
- `x` denote one selected reduced identity;
- `M(x)` denote the material form required for present execution.

The public execution shape is:

```text
S(x) -> C(x) -> D(x) -> H(M(x))
```

Only the selected state is required to cross the materialisation boundary.
Non-selected possible states remain represented in reduced form.

## Materialisation invariant

For a possible-state set `X`, conventional full residency can be thought of as:

```text
resident = { M(x) for every x in X }
```

DRM instead targets:

```text
resident(t) = { M(x) for x in active(t) }
```

where `active(t)` is the much smaller set required at time `t`.

The architectural opportunity exists when:

```text
size(active(t)) << size(X)
```

and when the cost of selecting and materialising the needed state remains low
enough that reduced residency outweighs the materialisation overhead.

## CPU role

The CPU does not need to predict an arbitrary full future state in the public
model. It evaluates a **bounded PF hedge** associated with the selected reduced
identity and current context.

The private meaning and expansion of PF are withheld.

The public decision can be represented abstractly as:

```text
C(x, context) -> {A, B}
```

where one posture leaves the state reduced and the other opens the DRM path.

## RAM role

RAM serves the immediate, already-materialised response. DRM does not abolish
RAM in the public proposition. Instead it attempts to bound how much material
state must remain resident simultaneously.

This produces the public split:

```text
RAM = what must be immediately available
DRM = what becomes material now
SSD = what can remain reduced until selected
```

## PF domino propagation

SPOLFO permits chained known relations. Publicly, the chain is expressed only as:

```text
PF-1 -> PF-2 -> PF-3 -> ... -> required result
```

A resolved relation can establish a downstream relation without requiring the
runtime to rediscover the entire chain from first principles. The private
semantics of each link are not disclosed.

The engineering hypothesis is that this can reduce repeated discovery work when
relation chains are already known and stable.

## Capacity interpretation

DRM does not increase the physical speed of NAND. Its capacity proposition is
different: a large persistent medium can preserve a large **possible-state
space**, while RAM holds only the comparatively small material working set.

The effective logical possibility space can therefore be much larger than active
RAM, provided materialisation cost, locality, and correctness remain acceptable.

## Public evidence so far

The packaged 22 August 2026 software run recorded:

- 16 MiB fully expanded baseline;
- 16,392 B reduced representation;
- 1,023.5× representation reduction;
- 15.75× lower persistent + 1 MiB hot-state footprint;
- 92.17% state-specific learned accuracy versus 85.62% global baseline;
- +6.55 percentage-point learned advantage;
- 51–53 ns median reduced-state lookup from 1,024 through 16,384 states;
- 82.97% hot-cache hit rate with 1,024 cached states;
- 211 ns median request for that cache configuration;
- 59 ns fully resident comparison.

These are environment-dependent Python measurements of a public stand-in model.
They do not establish raw storage latency or production hardware performance.

## Falsifiable systems hypotheses

A lower-level DRM implementation should be considered promising only if it can
show, on real hardware, that:

1. resident material state remains materially below the full possible-state set;
2. materialisation latency stays bounded under realistic program behavior;
3. the common path is served from hot state often enough to offset cold-path cost;
4. PF decision overhead remains small relative to the state it selects;
5. state correctness is deterministic and recoverable;
6. storage traffic, energy, and write amplification do not erase the residency gain;
7. concurrency and failure recovery preserve the same semantics.

## Disclosure boundary

This public formalisation intentionally omits the private SPOLFO expansion, PF
expansion, private semantic ontology, enabling transition rules, compiler mapping,
and storage representation required to reproduce the private engine.
