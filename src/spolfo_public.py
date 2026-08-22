#!/usr/bin/env python3
"""SPOLFO public binary surface.

This module intentionally exposes only neutral state posture and public DRM
terminology. Private semantic mappings, transition rules, and compiler machinery
are withheld.
"""
from dataclasses import dataclass
from typing import Tuple

State = Tuple[int, int, int]
STATE_A: State = (1, 1, 1)
STATE_B: State = (0, 0, 0)

@dataclass(frozen=True)
class ReducedState:
    state_id: int
    posture: State

    def bits(self) -> str:
        return ":".join(str(bit) for bit in self.posture)


def drm_boundary(state: ReducedState, open_path: bool) -> str:
    """Public interface shape only; no private materialisation logic."""
    return "materialise" if open_path else "remain-reduced"


def main() -> None:
    for item in (ReducedState(0, STATE_A), ReducedState(1, STATE_B)):
        print(f"state={item.state_id} posture={item.bits()}")
    print("DRM=Dynamic Runtime Materialisation")
    print("PF=bounded hedge label (private expansion withheld)")

if __name__ == "__main__":
    main()
