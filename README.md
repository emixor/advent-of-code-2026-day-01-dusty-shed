# Advent of Code 2026 — Day 1: "Dusty Shed" (Programming)

My solve of Day 1 of [Advent of Code 2026](https://adventofcode.com/2026), completed on 2026-12-01 with both stars accepted by the platform on the first attempt each.

**Author:** Emir Bakhtbek
**GitHub:** Emir Bakhtbek ([@emixor](https://github.com/emixor))
**LinkedIn:** Emir Bakhtbek ([@emixor](https://www.linkedin.com/in/emixor))
**HackerOne:** Emir Bakhtbek ([@emixor](https://hackerone.com/emixor))

## Executive summary

Day 1 is a frequency-analysis puzzle over a personal list of 1,963 container IDs. Part 1 asks for the product of the three most common IDs; Part 2 asks for the product of the three least common. I counted occurrences with `collections.Counter`, validated that no frequency tie sat on either selection boundary, and submitted both products through the official answer form. Answers `147517440` (Part 1) and `333520242` (Part 2) were both accepted first-try; the puzzle page confirms "Both parts of this puzzle are complete! They provide two gold stars."

The full technical record — input handling, tie-break analysis, submission, and verification — is in [writeup.md](writeup.md).

## Challenge information

| Field | Value |
|---|---|
| Event | Advent of Code 2026 |
| Platform | adventofcode.com |
| Challenge | Day 1 — "Dusty Shed" |
| Category | Programming / data analysis |
| Difficulty | Entry-level (Day 1) |
| Objective | Part 1: product of the 3 most frequent IDs; Part 2: product of the 3 least frequent IDs |
| Input | 1,963 integers, 500 unique (personal input, sha256 `d8cd7216…6550690`) |
| Environment | Linux, Python 3.12, curl |
| Outcome | 2/2 stars — both answers platform-accepted |

## Solution chain

```text
Authenticated input fetch (session cookie, protected store)
  → parse 1,963 integer IDs
  → frequency ranking (Counter + deterministic sort)
  → boundary check (no frequency tie at either 3-item cut)
  → derive products for both parts
  → official submission (one candidate at a time, Part 1 then Part 2)
  → platform acceptance + independent re-derivation
```

## Answers

Both values were accepted by the platform on 2026-12-01 and re-derived from the stored input afterwards.

| Part | Question | Answer | Evidence |
|---|---|---|---|
| 1 | Product of the three most common IDs (336 × 560 × 784) | **147517440** | [solver output](evidence/solve-output.txt) · [platform confirmation](evidence/03-platform-accepted.png) |
| 2 | Product of the three least common IDs (638 × 643 × 813) | **333520242** | [solver output](evidence/solve-output.txt) · [platform confirmation](evidence/03-platform-accepted.png) |

## Skills demonstrated

- Frequency analysis over a personal dataset
- Python scripting (`collections.Counter`, deterministic tie-break sorting)
- Edge-case analysis (tie-breaks at top-N selection boundaries)
- Artifact integrity (input hashing) and reproducible solver design (built-in self-test)
- Evidence-driven documentation of a full solve-verify chain

## Repository layout

```text
├── README.md            # this file
├── writeup.md           # full technical write-up
├── solution/
│   └── solve.py         # solver (stdlib only; --selftest mode included)
└── evidence/
    ├── 01-challenge-context.png   # Day 1 page header: account + 2 stars
    ├── 03-platform-accepted.png   # accepted answers + completion banner
    ├── solve-output.txt           # solver run on my input (command transcript)
    └── input-hash.txt             # SHA-256 of my (unpublished) input
```

My personal puzzle input is intentionally not included — Advent of Code asks participants not to republish inputs, and anyone with an account can fetch their own. Its hash is recorded so the evidence files are tied to one specific dataset.

## Reproducing

```bash
# Fetch your own input (requires your AoC session cookie)
curl -sS -H "Cookie: session=<YOUR_SESSION_COOKIE>" \
  "https://adventofcode.com/2026/day/1/input" -o input.txt

# Validate the solver against the puzzle's worked example
python3 solution/solve.py --selftest
# selftest OK: part 1 = 186276, part 2 = 193050

# Run it on your input
python3 solution/solve.py input.txt
```

Requires Python 3.8+ and nothing beyond the standard library. Your input differs from mine, so your answers will differ — the method is what transfers.

## License

Released under the MIT License — see [LICENSE](LICENSE).
