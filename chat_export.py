"""Summarize a small, branching synthetic conversation."""

import json
from collections.abc import Iterable
from dataclasses import dataclass
from typing import TypedDict


@dataclass(frozen=True)
class Turn:
    key: str
    previous: str | None
    speaker: str
    text: str | None


class Summary(TypedDict):
    active_branch: list[dict[str, str]]
    history: list[dict[str, str]]
    skipped: list[str]


def export_summary(turns: Iterable[Turn], active_tip: str) -> Summary:
    """Report readable turns in the active branch and in the full history."""
    by_key: dict[str, Turn] = {}
    for turn in turns:
        if turn.key in by_key:
            raise ValueError(f"Duplicate turn key: {turn.key}")
        by_key[turn.key] = turn

    branch_keys: list[str] = []
    visited: set[str] = set()
    key: str | None = active_tip
    while key is not None:
        if key in visited:
            raise ValueError(f"Active branch revisits turn: {key}")
        if key not in by_key:
            raise ValueError(f"Active branch refers to an unknown turn: {key}")
        visited.add(key)
        branch_keys.append(key)
        key = by_key[key].previous

    readable = {
        turn.key: {"key": turn.key, "speaker": turn.speaker, "text": turn.text}
        for turn in by_key.values()
        if turn.text is not None
    }
    return {
        "active_branch": [readable[key] for key in reversed(branch_keys) if key in readable],
        "history": list(readable.values()),
        "skipped": [key for key in by_key if key not in readable],
    }


def garden_demo() -> Summary:
    turns = (
        Turn("request", None, "organizer", "Can we start a seed swap on Saturday?"),
        Turn("outdoors", "request", "volunteer", "Set a table by the garden gate."),
        Turn("indoors", "request", "volunteer", "Use the library if it rains."),
        Turn("blank-record", "outdoors", "organizer", None),
        Turn("sign", "blank-record", "volunteer", "I'll bring a sign and spare envelopes."),
    )
    return export_summary(turns, active_tip="sign")


if __name__ == "__main__":
    print(json.dumps(garden_demo(), indent=2))
