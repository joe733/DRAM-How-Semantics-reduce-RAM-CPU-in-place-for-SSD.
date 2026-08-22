#!/usr/bin/env python3
"""Minimal SIP-12 recovery simulator.

Research scaffold only. Demonstrates how semantically reduced payloads based on
central axis-oriented nodes might recover an invariant from surviving relational
projections after parcel corruption.
"""
from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "engine_overheat.bundle.json"


def flatten_parcels(bundle: Dict[str, Any]) -> List[Tuple[str, Dict[str, Any]]]:
    parcels = []
    for node in bundle.get("axis_nodes", []):
        invariant = node["invariant"]
        for projection in node.get("projections", []):
            parcels.append((invariant, projection))
    return parcels


def corrupt_parcels(parcels: List[Tuple[str, Dict[str, Any]]], damage_rate: float) -> List[Tuple[str, Dict[str, Any]]]:
    surviving = []
    for invariant, projection in parcels:
        if random.random() >= damage_rate:
            surviving.append((invariant, projection))
    return surviving


def recover_invariants(surviving: List[Tuple[str, Dict[str, Any]]]) -> Dict[str, int]:
    recovered: Dict[str, int] = {}
    for invariant, projection in surviving:
        if projection.get("confidence", 0.0) >= 0.80:
            recovered[invariant] = recovered.get(invariant, 0) + 1
    return recovered


def decide(recovered: Dict[str, int]) -> str:
    if not recovered:
        return "FAIL_CLOSED: no coherent invariant recovered"
    if "OVERHEAT_REQUIRES_MOTOR_LOW_OR_COOLING_POSTURE" in recovered:
        return "APPLY_PROTECTIVE_POSTURE: motor low / cooling posture"
    if "ENGINE_OVERHEAT_IS_CRITICAL" in recovered:
        return "TEMPORARY_SAFE_POSTURE: thermal risk recognised"
    return "STAGE_AND_MONITOR: partial invariant recovered"


def run_trial(damage_rate: float) -> Dict[str, Any]:
    bundle = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    parcels = flatten_parcels(bundle)
    surviving = corrupt_parcels(parcels, damage_rate)
    recovered = recover_invariants(surviving)
    return {
        "total_parcels": len(parcels),
        "surviving_parcels": len(surviving),
        "damage_rate": damage_rate,
        "recovered_invariants": recovered,
        "decision": decide(recovered),
    }


def main() -> None:
    random.seed(12)
    for damage_rate in (0.25, 0.50, 0.75, 0.85):
        result = run_trial(damage_rate)
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
