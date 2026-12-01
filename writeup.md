# Advent of Code 2026 — Day 1: "Dusty Shed" — Write-up

| Field | Value |
|---|---|
| Event | Advent of Code 2026 |
| Platform | adventofcode.com |
| Challenge | Day 1 — Dusty Shed (Parts 1 and 2) |
| Category | Programming / data analysis |
| Points | 2 stars (one per part) |
| Status | Solved — both answers accepted by the platform |
| Date | 2026-12-01 |

Author: Emir Bakhtbek — [GitHub](https://github.com/emixor) · [LinkedIn](https://www.linkedin.com/in/emixor) · [HackerOne](https://hackerone.com/emixor)

## Summary

Day 1 asks for two frequency statistics over a personal list of container IDs: multiply the three IDs that appear most often (Part 1), then multiply the three IDs that appear least often (Part 2). I ranked the 1,963 IDs by occurrence count, checked that no frequency tie sat on either selection boundary, and submitted both products. The platform accepted `147517440` for Part 1 and `333520242` for Part 2 on the first attempt each.

## The task

The Day 1 story sends you into a shed with a Christmas train and a long list of container ID numbers — my personal input, one integer per line. Part 1: the IDs of the "gizmos, contraptions, and apparatuses" are the three most common IDs in the list; the answer is their product. Part 2: the "thingamabobs, thingamajigs, and screws" are the three least common IDs; the answer is again their product.

The puzzle statement includes a worked example list where the three most common IDs are 76, 57, and 43 (product `186276`) and the three least common are 45, 78, and 55 (product `193050`). I used that example as a test vector for my solver before touching the real input.

## Getting the input

Advent of Code serves each account a different input, so the first step was an authenticated fetch of my own data. I pulled the puzzle page and the input endpoint with `curl`, sending my session cookie from a protected local store (never hardcoded in the script or committed anywhere):

```bash
# Session value kept in $AOC_SESSION, loaded from a 0600-permission env file.
curl -sS \
  -H "Cookie: session=${AOC_SESSION}" \
  "https://adventofcode.com/2026/day/1/input" -o input.txt
```

That returned 1,963 lines (7,852 bytes) of integers. I recorded the SHA-256 of the file so the evidence in this repository is tied to one specific input, but I did not republish the input itself — Advent of Code asks participants not to post their puzzle inputs publicly, and anyone with an account can fetch their own in one request. The hash is in [`evidence/input-hash.txt`](evidence/input-hash.txt).

First look at the data:

```text
$ wc -l input.txt
1963 input.txt
$ head -3 input.txt
956
970
204
```

One integer per line, no headers, no blanks. Nothing exotic.

## Ranking by frequency

Both parts reduce to the same operation: count occurrences of each ID, order the IDs by count, take three from one end, multiply. I used `collections.Counter` for the counting and an explicit sort with a deterministic key:

```python
counts = Counter(ids)
by_most  = sorted(counts, key=lambda cid: (-counts[cid], cid))
by_least = sorted(counts, key=lambda cid: (counts[cid], cid))
part1 = by_most[0]  * by_most[1]  * by_most[2]
part2 = by_least[0] * by_least[1] * by_least[2]
```

The ID in the sort key is just a tie-breaker so the output is stable across runs. The full solver is [`solution/solve.py`](solution/solve.py) (Python 3.8+, standard library only). It runs against any input file and has a `--selftest` mode that checks itself on the example list from the puzzle statement:

```text
$ python3 solution/solve.py --selftest
selftest OK: part 1 = 186276, part 2 = 193050
```

Both values match the puzzle's worked example, so the ranking logic was right before I ran it on real data.

## Ties at the boundary

One detail needed care before submitting. "The three most common IDs" is only well-defined if no frequency tie straddles the boundary between the third and fourth ID (and likewise between the third-least and fourth-least common for Part 2). If two IDs share the frequency at that cut, the puzzle answer would be ambiguous. So I printed the frequency distribution around both boundaries:

```text
most frequent:  336 (7x), 560 (6x), 784 (6x), 105 (5x), 111 (5x)
least frequent: 638 (1x), 643 (1x), 813 (2x), 102 (3x), 103 (3x)
```

For Part 1, the selected IDs have counts 7, 6, 6, and the next tier drops to 5 — the tie between 560 and 784 sits *inside* the selection, not on its edge, so the top three are unambiguous. For Part 2, the counts are 1, 1, 2, and the next tier jumps to 3 — again a clean boundary. My input had no ambiguity in either part, which the solver also checks automatically and warns about if it ever encounters an input where that is not true.

There are 500 unique IDs across the 1,963 entries, so the average ID appears about four times; the extremes I cared about (7× at the top, 1× at the bottom) stand well clear of that average.

## Submitting

With both candidates derived, I submitted them through the official answer form — a `POST` to `https://adventofcode.com/2026/day/1/answer` with the part level, the answer, and the CSRF token embedded in the page, authenticated by the same session cookie. One candidate at a time, Part 1 before Part 2, since the second part only unlocks after the first is accepted. Neither submission needed a second attempt.

After Part 2 was accepted, the puzzle page displayed both of my answers back to me along with the confirmation line:

> Both parts of this puzzle are complete! They provide two gold stars.

## Verification

Three independent checks tie the result together:

1. **Platform acceptance** — the Day 1 page now shows `Your puzzle answer was 147517440` (Part 1) and `Your puzzle answer was 333520242` (Part 2), plus the completion banner. Captured in [`evidence/03-platform-accepted.png`](evidence/03-platform-accepted.png); the page header with my account and the 2-star count is in [`evidence/01-challenge-context.png`](evidence/01-challenge-context.png).
2. **Re-derivation** — running the solver again from the stored input reproduces both answers exactly (transcript in [`evidence/solve-output.txt`](evidence/solve-output.txt)):
   ```text
   $ python3 solution/solve.py input.txt
   IDs: 1963 total, 500 unique
   most frequent:  336 (7x), 560 (6x), 784 (6x), 105 (5x), 111 (5x)
   least frequent: 638 (1x), 643 (1x), 813 (2x), 102 (3x), 103 (3x)
   Part 1: 147517440
   Part 2: 333520242
   ```
3. **Self-test** — the same code path, run on the puzzle's public example, produces the example's stated products (186276 / 193050).

The 2026 calendar view also marks Day 1 with two stars.

## Reproducing this solve

```bash
# 1. Fetch your own input (requires your AoC session cookie).
curl -sS -H "Cookie: session=<YOUR_SESSION_COOKIE>" \
  "https://adventofcode.com/2026/day/1/input" -o input.txt

# 2. Check the solver against the puzzle's worked example.
python3 solution/solve.py --selftest

# 3. Run it on your input.
python3 solution/solve.py input.txt
```

Your input differs from mine, so expect different IDs and a different product — the method, not the values, is what transfers.

## What I took away

- **Check tie-breaks before trusting a "top-N" answer.** "The three most common" is only well-defined when the frequency boundary is clean. Printing the distribution around each selection boundary cost one line of code and made the submission safe to make on the first attempt.
- **Self-test against the worked example first.** The puzzle statement hands you a test vector for free; validating the solver on it before running real data separates "my logic is wrong" from "my input is different".
- **Hash the artifacts you depend on.** Recording the input's SHA-256 lets this write-up reference a specific dataset without republishing it.

## References

- [Advent of Code 2026, Day 1](https://adventofcode.com/2026/day/1) — puzzle statement and worked example (the quoted values 186276 / 193050 come from it).
- Python `collections.Counter` documentation — the counting primitive used by `solution/solve.py`.
- Puzzle input and accepted-answer confirmations fetched from my own authenticated account on 2026-12-01.
