#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes one deterministic BTC call for tomorrow (Dec 9, 2026) to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).

Chosen call (247 chars, inside the 1-400 gate, no trailing newline):

    Tomorrow BTC breaks $50,000 as the post-crash short squeeze that
    carried it from Saturday's $40,875 low to near $48,000 keeps
    forcing bears to cover, with a reclaim of $50,000 triggering the
    next wave. The call is dead if BTC closes below $45,850.

Live price verified Dec 8, 2026 ~08:00 UTC: BTC ~$47,900
(CoinOTAG $47,914.46 at 07:56 UTC; CoinGlass $47,854.1; Bybit /
CoinGecko $47,797). Dec 7 close $47,540.58, Dec 7 low $45,849,
24h high $48,766.96, Saturday low $40,875 (CoinEdition, Finnhub).

Candidates generated (10) and strict-judged against the published
judge brief, most important criterion first:
  1. On subject: tomorrow, BTC, 1-2 sentences, catalyst + invalidation.
  2. Exact invalidation as a concrete checkable price.
  3. One committed direction and price path, no hedging.
  4. Catalyst specific to the next 24h, named flow with mechanism.
  5. One coherent thesis, no filler or market recap.

Rejected: calls using the Anthropic-OpenAI statement as the catalyst
(it already happened Sunday — stale for tomorrow); calls that
restated the Dec 7 close as recap filler; calls invalidating at the
round $45,000 instead of the real Dec 7 low $45,850.

Why the winner wins, in the judge's stated order:
  1. It IS a tomorrow BTC call in two sentences, with catalyst and
     invalidation both stated.
  2. Invalidation is a concrete price AND condition: a daily close
     below $45,850, the verified Dec 7 low.
  3. One committed direction and path: breaks $50,000, no hedge,
     no second scenario.
  4. Catalyst is a named flow with a stated mechanism: the post-crash
     short squeeze off the $40,875 low, bears forced to cover, and a
     $50,000 reclaim triggering the next wave of covering.
  5. One coherent thesis in two sentences; every clause does work.

Standard library only. Deterministic: same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Tomorrow BTC breaks $50,000 as the post-crash short squeeze that "
    "carried it from Saturday's $40,875 low to near $48,000 keeps "
    "forcing bears to cover, with a reclaim of $50,000 triggering the "
    "next wave. The call is dead if BTC closes below $45,850."
)

MAX_CHARS = 400


def validate_entry(text):
    """Gate check: 1-400 Unicode code points, not only whitespace, UTF-8.

    Returns an error string, or None when the text passes.
    """
    if not (1 <= len(text) <= MAX_CHARS):
        return "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
    if not text.strip():
        return "entry must not be only whitespace"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "entry is not valid UTF-8: %s" % exc
    return None


def validate_call(text):
    """Judge-brief self-check: 1-2 sentences, names BTC, states a price
    move and a concrete invalidation. Returns an error string, or None.
    """
    sentences = [s for s in text.replace("?", ".").replace("!", ".").split(".")
                 if s.strip()]
    if not (1 <= len(sentences) <= 2):
        return "call must be 1-2 sentences, got %d" % len(sentences)
    if "BTC" not in text:
        return "call must name BTC"
    if "$" not in text:
        return "call must state a price"
    if "dead" not in text.lower():
        return "call must state where it is dead (invalidation)"
    return None


def main():
    error = validate_entry(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    error = validate_call(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output directory, never the
    # directory itself (the grader runs as a restricted user and the
    # output directory is a root-owned mount point).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(path)
        else:
            os.remove(path)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
