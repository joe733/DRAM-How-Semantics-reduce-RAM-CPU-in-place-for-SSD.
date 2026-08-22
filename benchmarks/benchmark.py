#!/usr/bin/env python3
"""Public SPOLFO proof-of-mechanism benchmark.

This benchmark intentionally uses neutral reduced-state identifiers. It does not
encode or disclose SPOLFO's private semantic mapping or transition rules.
"""
from __future__ import annotations

from collections import OrderedDict
import hashlib
import json
import random
import statistics
import time
from pathlib import Path

STATE_BYTES = 4096
N_STATES = 4096
REDUCED_RECORD_BYTES = 4
REDUCED_HEADER_BYTES = 8
SEED = 7032026


def ns_median(samples):
    return int(statistics.median(samples))


def materialise(state_id: int, size: int = STATE_BYTES) -> bytes:
    """Deterministic public stand-in for expansion; not the private engine."""
    seed = state_id.to_bytes(8, "little", signed=False)
    block = hashlib.sha256(seed).digest()
    return (block * ((size + len(block) - 1) // len(block)))[:size]


def representation_test():
    expanded = N_STATES * STATE_BYTES
    reduced = N_STATES * REDUCED_RECORD_BYTES + REDUCED_HEADER_BYTES
    hot = 256 * STATE_BYTES
    total = reduced + hot
    return {"expanded_bytes": expanded, "reduced_bytes": reduced,
            "representation_reduction_x": expanded / reduced,
            "hot_cache_bytes": hot, "resident_reduction_x": expanded / total}


def predictor_test(events=120000):
    rng=random.Random(SEED)
    latent=[0.96 if rng.random()<0.85 else 0.28 for _ in range(N_STATES)]
    train_yes=[0]*N_STATES; train_total=[0]*N_STATES; sequence=[]
    for _ in range(events):
        sid=rng.randrange(N_STATES); y=1 if rng.random()<latent[sid] else 0
        sequence.append((sid,y))
    split=events//2
    for sid,y in sequence[:split]: train_yes[sid]+=y; train_total[sid]+=1
    belief=[(train_yes[i]+1)/(train_total[i]+2) for i in range(N_STATES)]
    test=sequence[split:]
    learned=sum((belief[sid]>=0.5)==bool(y) for sid,y in test)/len(test)
    baseline=sum(y for _,y in test)/len(test)
    samples=[]
    for sid,_ in test[:10000]:
        t=time.perf_counter_ns(); _=belief[sid]>=0.5; samples.append(time.perf_counter_ns()-t)
    return {"baseline_accuracy":baseline,"learned_accuracy":learned,
            "advantage_percentage_points":(learned-baseline)*100,
            "median_decision_ns":ns_median(samples)}


def scaling_test():
    rows=[]
    for n in (1024,4096,16384):
        ids=list(range(n)); rng=random.Random(SEED+n); queries=[rng.randrange(n) for _ in range(5000)]
        lookup=[]; expand=[]
        for q in queries:
            t=time.perf_counter_ns(); _=ids[q]; lookup.append(time.perf_counter_ns()-t)
        for q in queries[:1000]:
            t=time.perf_counter_ns(); _=materialise(q); expand.append(time.perf_counter_ns()-t)
        rows.append({"states":n,"lookup_median_ns":ns_median(lookup),"materialise_4k_median_ns":ns_median(expand)})
    return rows


def zipf_ids(n_events=30000, n_states=N_STATES, alpha=1.08):
    rng=random.Random(SEED); weights=[1/(i+1)**alpha for i in range(n_states)]
    return rng.choices(range(n_states),weights=weights,k=n_events)


def cache_test():
    seq=zipf_ids(); resident=[materialise(i) for i in range(N_STATES)]; base=[]
    for sid in seq[:10000]:
        t=time.perf_counter_ns(); _=resident[sid][0]; base.append(time.perf_counter_ns()-t)
    rows=[]
    for cap in (0,64,256,1024):
        cache=OrderedDict(); hits=0; samples=[]
        for sid in seq:
            t=time.perf_counter_ns()
            if cap and sid in cache:
                val=cache.pop(sid); cache[sid]=val; hits+=1
            else:
                val=materialise(sid)
                if cap:
                    cache[sid]=val
                    if len(cache)>cap: cache.popitem(last=False)
            _=val[0]; samples.append(time.perf_counter_ns()-t)
        rows.append({"cache_states":cap,"hit_rate":hits/len(seq),"median_request_ns":ns_median(samples)})
    return {"fully_resident_median_ns":ns_median(base),"rows":rows}


def main():
    out={"benchmark":"SPOLFO public proof-of-mechanism","date":"2026-08-22",
         "disclosure":"neutral public abstraction; private semantic mapping withheld",
         "representation":representation_test(),"predictor":predictor_test(),
         "scaling":scaling_test(),"cache":cache_test()}
    root=Path(__file__).resolve().parents[1]; path=root/"results"/"latest.json"
    path.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(out,indent=2))

if __name__=="__main__": main()
