# SPOLFO

**Reduced state. Semantic existence. Dynamic Runtime Materialisation.**

SPOLFO explores a different route to memory efficiency: rather than trying to
make persistent storage physically behave like DRAM, reduce how much expanded
state needs to exist at once, keep the immediate response hot, and materialise
additional state only when the runtime determines it is required.

> **RAM stores what is needed now. SPOLFO preserves what can exist next. DRM materialises it when required.**

Conceptual design began in **February 2026**. The project records **7 March 2026**
as its initial invention / patent milestone. This repository does not independently
establish filing particulars, priority, validity, scope, or grant status.

## Public architecture

The public model has four layers:

```text
CPU  -> hedges PF
RAM  -> immediate / hot response
DRM  -> Dynamic Runtime Materialisation
SSD  -> large reduced semantic possibility space
```

**DRM means Dynamic Runtime Materialisation. DRM is not DRAM.** Conventional
DRAM is a physical memory technology. DRM is the name used here for the runtime
layer that turns a selected reduced state into the material state needed for the
current execution path.

![SPOLFO DRM stack](docs/diagrams/drm-stack.svg)

The public binary surface remains intentionally neutral:

```text
STATE A = 1:1:1
STATE B = 0:0:0

A <-> B
PF = bounded hedge label
```

The hidden expansion behind SPOLFO, the expansion of PF, private transition
semantics, storage layout, and enabling compiler mapping are **not published**.

## Why DRM exists

A conventional hierarchy often treats state as something that should already be
expanded and nearby. SPOLFO tests the opposite assumption: most possible state
need not exist in expanded form at the same time.

DRM is the boundary that turns possibility into present material state:

```text
reduced identity
      |
      v
CPU hedge over PF
      |
      +------ no current materialisation ------> remain reduced
      |
      v
DRM selects the required material form
      |
      v
RAM / hot state serves the immediate response
```

The public claim is not that NAND becomes physically as fast as DRAM. The claim
being investigated is that **far fewer accesses may need to pay storage and
materialisation cost at all** when the active material state is much smaller than
the possible state space.

![DRM decision path](docs/diagrams/compiler-path.svg)

## PF domino propagation

SPOLFO also models chained known relations. Once a selected relation resolves,
its consequence can establish the next known relation, which can establish the
next, without requiring the runtime to rediscover the entire chain from scratch.

```text
PF-1 -> PF-2 -> PF-3 -> PF-4 -> required result
```

This repository calls that **PF domino propagation**. The diagram is deliberately
public-safe: it shows the systems idea while withholding the private semantics
that determine what each link means.

![PF domino propagation](docs/diagrams/pf-domino.svg)

## Reproducibility run — 22 August 2026

The packaged Python harness tests representation reduction, state-local lookup,
a bounded learned decision surface, and locality. Timings are environment-dependent
software measurements. They are not raw NAND-versus-DRAM measurements.

| Test | Result |
|---|---:|
| Fully expanded baseline | 16 MiB |
| Reduced persistent representation | 16,392 B |
| Representation reduction | **1,023.5×** |
| Persistent + 1 MiB hot-state reduction | **15.75×** |
| Global binary baseline accuracy | 85.62% |
| State-specific learned accuracy | **92.17%** |
| Learned advantage | **+6.55 percentage points** |
| Median public decision step | 59 ns |
| Lookup median, 1,024 states | 51 ns |
| Lookup median, 4,096 states | 52 ns |
| Lookup median, 16,384 states | 53 ns |
| 4 KiB public stand-in expansion median | 679–691 ns |
| Fully resident touch median | 59 ns |
| 256-state cache hit rate | 67.06% |
| 256-state median request | 220 ns |
| 1,024-state cache hit rate | **82.97%** |
| 1,024-state median request | **211 ns** |

![Benchmark summary](docs/diagrams/benchmark-summary.svg)

### What these measurements mean

**Representation:** the synthetic possible-state space was represented at roughly
one-thousandth of its fully expanded size.

**Decision:** a state-specific learned hedge beat an already-strong global binary
baseline in the packaged workload.

**Scaling:** lookup remained approximately flat while possible-state count rose
from 1,024 to 16,384 states.

**Locality:** a bounded hot set served most requests in the locality workload,
meaning the common path did not require the whole possible-state space to remain
materialised.

**DRM implication:** if these relationships survive native-code and hardware
validation, the runtime can focus on *which state must become material now* rather
than retaining every possible material state continuously.

## Earlier exploratory measurements

For provenance, the development session also recorded:

- ~1,023× representation reduction;
- ~15.75× resident-state reduction with a 1 MiB hot set;
- 88.1% learned binary accuracy with a 142 ns recorded decision;
- a later 91.7% versus 84.5% comparison (+7.2 percentage points) with a 103 ns decision;
- 126 ns lookup medians across 1,024, 4,096 and 16,384 states;
- roughly 36 µs median 4 KiB materialisation in an earlier implementation;
- locality results of 44.3%, 62.1%, and 79.1% hit rates for 64-, 256-, and 1,024-state caches respectively;
- 308 ns median request at the 256-state cache, 271 ns at the 1,024-state cache, and 116 ns for the fully resident comparison.

These values are retained as **exploratory session provenance**, not universal
performance constants. `results/latest.json` is the current reproducibility run.

## Capability boundary

### Demonstrated in the public software model

- compact representation of the synthetic possible-state space;
- approximately state-local lookup behavior across a 16× corpus increase;
- state-specific learned advantage over a global binary guess;
- bounded hot-state locality;
- on-demand public stand-in materialisation;
- separation between persistent reduced identity and transient material state.

### Suggested by the architecture

If the same shape survives lower-level implementation, SPOLFO + DRM may support:

- lower resident-memory pressure;
- selective rather than bulk state movement;
- material state that exists only when needed;
- small learned decision surfaces;
- effective logical state spaces much larger than the active RAM footprint;
- compiler/runtime systems centred on **what must exist now**;
- chained PF propagation in which established relations reduce repeated discovery work.

### Not established yet

- raw flash latency equivalent to physical DRAM;
- universal benefit across arbitrary programs;
- an energy advantage per useful operation;
- controller and firmware behavior under real NVMe/NAND;
- write-endurance or write-amplification benefits;
- complete elimination of DRAM;
- a production compiler capable of decomposing arbitrary programs into the private SPOLFO form.

![Evidence boundary](docs/diagrams/evidence-boundary.svg)

## Formal DRM definition

The public formalisation is in [DRM.md](DRM.md). In short:

> **Dynamic Runtime Materialisation (DRM)** is the SPOLFO runtime layer that
> converts a selected reduced semantic identity into the transient material
> state required by the current execution path, while leaving non-required
> possible states unmaterialised.

## Run it

Requires Python 3.10+ and only the standard library.

```bash
python3 src/spolfo_public.py
python3 benchmarks/benchmark.py
python3 tests/test_public_surface.py
```

The benchmark writes the latest machine-readable result to `results/latest.json`.
The public concept page is available at [`docs/index.html`](docs/index.html).

## Repository map

```text
SPOLFO-public/
├── README.md
├── DRM.md
├── NOTICE.md
├── LICENSE
├── src/
│   └── spolfo_public.py
├── benchmarks/
│   └── benchmark.py
├── results/
│   ├── latest.json
│   └── run.txt
├── tests/
│   └── test_public_surface.py
└── docs/
    ├── index.html
    └── diagrams/
        ├── drm-stack.svg
        ├── pf-domino.svg
        ├── state-reduction.svg
        ├── compiler-path.svg
        ├── benchmark-summary.svg
        └── evidence-boundary.svg
```

## Disclosure boundary

This is deliberately a **public, non-enabling reference surface**. It describes
the architecture, DRM layer, neutral binary posture, PF hedge label, falsifiable
public tests, and measurements. It does not publish the private semantic ontology,
PF expansion, or enabling machinery intended to reproduce the private engine.

See [NOTICE.md](NOTICE.md) before redistributing or building on the material.
