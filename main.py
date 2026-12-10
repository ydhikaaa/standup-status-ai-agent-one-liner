"""Standup Status: one AI agent status line, shipped/doing/blocked.

The line packs the three standup beats into 157 characters: a shipped
metric (p95 latency and a green test count), work in progress that only
an agent does (merging subagents who summarized the summarizer), and a
blocker with the punchline last (an expired approval card).
"""

import os

LINE = (
    "Shipped: p95 1.8s→240ms, 214 tests green. "
    "Doing: merging 6 subagents summarizing me summarizing them. "
    "Blocked: approval expired—humans, my slowest tool call."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    for beat in ("Shipped:", "Doing:", "Blocked:"):
        assert beat in LINE, beat
    # Specific agent metrics/logs, no hashtags, punchline closes the line.
    for token in ("p95", "240ms", "214 tests", "6 subagents"):
        assert token in LINE, token
    assert "#" not in LINE
    assert LINE.endswith("my slowest tool call.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
