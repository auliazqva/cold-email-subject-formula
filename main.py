#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula.

Gate (fresh kit RULES.txt): main.py writes one UTF-8 text of 1 to 280
characters, not only white space, to /output/entry.txt. The task: one
reusable fill-in subject-line formula plus one filled example, fewer
than 40 words total, judged pairwise on practicality first, then
specificity, reusability and craft. The example must read like
something a busy stranger would actually open.

Workshop -- what gets a cold subject opened: proof it was written for
this recipient (a trigger only they have), a small honest promise,
and a curiosity gap that is real, not clickbait. Spam triggers kill
it: FREE, caps, exclamation marks, guaranteed outcomes, and the
generic "Quick question" frame every inbox already reads as a pitch.
The formula's slots must force research, not just [Name], and the
example must follow the formula word for word.

12 candidates, scored 1-5 on reusability (R), open-rate plausibility
(O), originality (G) and word economy (W):

 #  R O G W  formula -> example
 1  5 4 4 5  [Company]'s [specific leak]? -> Acme's 14-day invoice lag?
 2  5 5 3 4  Saw [trigger] at [Company] - [small fix]? -> Saw 3 SDR roles at Acme - ramp plan?
 3  4 4 3 4  [Peer] cut [metric] [x%] - [Company] next? -> Loopwork cut churn 18% - Acme next?
 4  5 4 4 4  Your [page] mentions [pain] - one idea -> Your pricing page mentions churn - one idea
 5  4 2 1 5  [First name], [metric] at [Company]? -> Maya, reply rate at Acme? (generic clone)
 6  5 4 3 4  Noticed [Company] [change] - worth [outcome]? -> Noticed Acme opened Austin - worth 12 demos?
 7  4 2 2 5  [Company] + [outcome] in [timeframe]? -> Acme + 20 demos in 30 days? (unbacked promise)
 8  5 1 0 5  Quick question about [Company] (stock clone, penalised)
 9  5 5 4 3  Idea for [Company]'s [team] after [trigger] -> Idea for Acme's SDR team after the Austin launch
10  5 4 4 5  [Trigger] at [Company]: [costly problem]? -> New VP Sales at Acme: pipeline gap?
11  3 5 4 4  Made [asset] for [Company]'s [pain] -> Made a churn audit for Acme's onboarding
12  4 3 3 4  [Number] [things] [Company] could fix this week -> 3 leaks Acme could fix this week

Winner: a hybrid of #9 and #2. The trigger proves real research, the
named team makes it land on one person's desk, "idea for" is a small
promise with no claimed outcome, and the question invites without
pressure. #11 is the most openable single line but reads as the
classic made-this-for-you gimmick and demands a real asset per
recipient, so it loses on practicality-as-spam and reusability.
Slot names are descriptive ([specific trigger], [named team]) so the
formula itself forces specificity on whoever fills it next.

Revision after the first run (22 words, 132 chars, gate-clean):
"the Austin launch" could read as a product launch; "the Austin
office launch" makes the trigger unambiguous -- a new territory is
exactly when an SDR team needs pipeline, so the relevance reads at
a glance. One extra word, still far under the 40-word cap.
"""

import os
from pathlib import Path

ENTRY = (
    "Formula: Saw [specific trigger] at [Company]: idea for [named team]?\n"
    "Example: Saw the Austin office launch at Acme: idea for your SDR team?"
)

MAX_WORDS = 39  # task: fewer than 40 words total
MAX_CHARS = 280  # gate cap


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    words = ENTRY.split()
    assert len(words) <= MAX_WORDS, f"{len(words)} words, cap is {MAX_WORDS}"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"{len(ENTRY)} chars, cap is {MAX_CHARS}"
    assert "[specific trigger]" in ENTRY and "[Company]" in ENTRY
    assert "[named team]" in ENTRY, "formula slots must stay obvious"
    example = ENTRY.split("Example: ", 1)[1]
    assert "[" not in example, "example must fill every slot, none left open"
    assert example.startswith("Saw ") and ": idea for " in example
    ENTRY.encode("utf-8")  # gate requires UTF-8; fail here, not at scoring
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
