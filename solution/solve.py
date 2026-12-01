#!/usr/bin/env python3
"""Advent of Code 2026 - Day 1: Dusty Shed.

Part 1: multiply together the three IDs that appear most often.
Part 2: multiply together the three IDs that appear least often.

Usage:
    python3 solve.py <input-file>     # solve a personal puzzle input
    python3 solve.py --selftest       # verify against the puzzle's example list

Input format: one integer container ID per line.

Requires Python 3.8+ (standard library only).

Tie handling: ranking uses (frequency, ID) as the sort key. For inputs where
several IDs share the frequency exactly at the 3rd/498th selection boundary,
the puzzle answer would be ambiguous; this solver resolves such ties by ID
value and prints a warning so the assumption is visible. For the 2026 Day 1
input I ran this against, both selection boundaries were unambiguous (see
writeup.md, "Ties at the boundary").
"""
from __future__ import annotations

import sys
from collections import Counter

# Example list from the Day 1 puzzle statement (public, not personal input).
EXAMPLE_IDS = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78,
               43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
EXAMPLE_PART1 = 186276   # 76 * 57 * 43
EXAMPLE_PART2 = 193050   # 45 * 78 * 55


def load_ids(path: str) -> list[int]:
    """Parse a puzzle input file into a list of integer container IDs."""
    with open(path, encoding="utf-8") as fh:
        ids = [int(line) for line in fh if line.strip()]
    if not ids:
        raise SystemExit(f"error: no IDs parsed from {path}")
    return ids


def rank_ids(ids: list[int]) -> tuple[list[int], list[int], list[int]]:
    """Return (most_common_first, least_common_first, counts) over unique IDs.

    Both rankings sort by frequency with the ID as a deterministic
    tie-breaker, so repeated runs on the same input give the same answer.
    """
    counts = Counter(ids)
    by_most = sorted(counts, key=lambda cid: (-counts[cid], cid))
    by_least = sorted(counts, key=lambda cid: (counts[cid], cid))
    return by_most, by_least, counts


def check_boundary(ids_sorted: list[int], counts: dict[int, int],
                   label: str) -> None:
    """Warn when the 3-item selection boundary cuts through a frequency tie."""
    if len(ids_sorted) < 4:
        return
    inside, outside = ids_sorted[2], ids_sorted[3]
    if counts[inside] == counts[outside]:
        print(f"warning: {label}: frequency tie at the selection boundary "
              f"(IDs {inside} and {outside} both appear {counts[inside]}x); "
              "result depends on the ID tie-breaker")


def solve(ids: list[int]) -> tuple[int, int]:
    """Return (part1_answer, part2_answer) for a list of container IDs."""
    by_most, by_least, _ = rank_ids(ids)
    top3 = by_most[:3]
    bottom3 = by_least[:3]
    return top3[0] * top3[1] * top3[2], bottom3[0] * bottom3[1] * bottom3[2]


def run_selftest() -> None:
    part1, part2 = solve(EXAMPLE_IDS)
    assert part1 == EXAMPLE_PART1, f"selftest part 1: got {part1}"
    assert part2 == EXAMPLE_PART2, f"selftest part 2: got {part2}"
    print(f"selftest OK: part 1 = {part1}, part 2 = {part2}")


def main() -> None:
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest":
        run_selftest()
        return
    if len(sys.argv) != 2:
        raise SystemExit(f"usage: {sys.argv[0]} <input-file> | --selftest")

    ids = load_ids(sys.argv[1])
    by_most, by_least, counts = rank_ids(ids)

    print(f"IDs: {len(ids)} total, {len(counts)} unique")
    print("most frequent:  " +
          ", ".join(f"{c} ({counts[c]}x)" for c in by_most[:5]))
    print("least frequent: " +
          ", ".join(f"{c} ({counts[c]}x)" for c in by_least[:5]))

    check_boundary(by_most, counts, "part 1")
    check_boundary(by_least, counts, "part 2")

    part1, part2 = solve(ids)
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
