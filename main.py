#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula -- rebuilt entry.

Gate: write one UTF-8 text of 1-280 characters, not only white space,
to /output/entry.txt. Task: one reusable fill-in subject-line formula
plus one filled example, fewer than 40 words total, judged pairwise
on practicality first, then specificity, reusability and craft.

What earns an open from a busy stranger: proof the line was written
for them (a fact only their company has), a gap they personally feel,
and a question they can answer by forwarding it to one owner. What
kills it: unbacked outcome claims, caps/FREE/exclamation spam marks,
and mail-merge clones ("Quick question", "[Name], more demos?") that
every inbox already reads as a pitch. Slots must force research --
a bare [Name] slot forces nothing.

Workshop: 12 formula+example pairs, scored 1-5 on reusability (R),
open-rate plausibility (O), originality (G), word economy (W).
Generic clones penalised on O and G.

 #  R O G W   formula -> example
 1  5 5 4 5   [Company] is hiring [role] - who owns [outcome] meanwhile?
              -> Northwind is hiring RevOps - who owns forecast accuracy meanwhile?
 2  3 5 4 5   Found [defect] on [Company]'s [page]
              -> Found a dead demo link on Northwind's pricing page
 3  5 4 3 4   Your [open role] posting mentions [pain] - want [asset]?
              -> Your SDR posting mentions slow ramp - want our 14-day plan?
 4  4 4 4 5   Your [team] grew [x%] - did [process] keep up?
              -> Your support team grew 40% - did QA keep up?
 5  4 4 2 4   [Peer] cut [metric] [x%] - relevant at [Company]?
              -> Loopwork cut churn 18% - relevant at Northwind?
 6  4 4 5 5   [Trigger] + [constraint] = [risk]?
              -> New warehouse + same support team = backlog?
 7  5 1 0 5   Quick question about [Company]      (stock clone, penalised)
 8  5 1 0 5   [First name], [outcome] for [Company]?  (mail-merge clone)
 9  4 2 1 5   [Company] + [outcome] in [timeframe]?   (unbacked promise)
10  5 4 3 5   Who owns [problem] after [trigger]?
              -> Who owns onboarding after Northwind's Austin launch?
11  4 4 4 4   If [metric] slipped [x%], who hears first?
              -> If activation slipped 10%, who hears first?
12  3 4 4 4   [Number] [customers] mentioned [pain] this month
              -> 3 customers mentioned slow onboarding this month

Winner: #1 (19/20). A live job post is one public fact anyone can
verify in a minute, yet it proves research; a vacancy means real
work is uncovered right now, which is exactly the gap a seller can
help with; and "who ... meanwhile?" routes to one owner without
claiming any result. #6 is more original but needs two researched
facts and reads gimmicky; #2 and #12 open well but demand a defect
or customer data most senders lack; #7-#9 promise or clone.

Refinement after scoring: "who owns" -> "who's covering", because
during a vacancy the work is covered interim, not owned -- that
interim pain is the point, and it sounds like a person asking, not
a template. Slot "[outcome]" -> "[key outcome]" so the next sender
must name a metric (forecast accuracy), not a vague noun (growth);
after the first run, "[role]" -> "[open role]" so the slot itself
says to use a live vacancy, not any job title.

Reusability check across industries, same skeleton:
  Brightpath Dental is hiring a hygienist - who's covering recall
  bookings meanwhile? / Transline is hiring dispatchers - who's
  covering route planning meanwhile? Both stay specific and human.
The RevOps example stays: forecast accuracy is a metric a VP Sales
recognises as theirs at a glance. Example follows the formula
word for word, every slot filled, no brackets left open.
"""

import os
from pathlib import Path

ENTRY = (
    "Formula: [Company] is hiring [open role] — who's covering [key outcome] meanwhile?\n"
    "Example: Northwind is hiring RevOps — who's covering forecast accuracy meanwhile?"
)

MAX_WORDS = 39  # task: fewer than 40 words total
MAX_CHARS = 280  # gate cap


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    words = ENTRY.split()
    assert len(words) <= MAX_WORDS, f"{len(words)} words, cap is {MAX_WORDS}"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"{len(ENTRY)} chars, cap is {MAX_CHARS}"
    for slot in ("[Company]", "[open role]", "[key outcome]"):
        assert slot in ENTRY, f"formula slot {slot} must stay obvious"
    example = ENTRY.split("Example: ", 1)[1]
    assert "[" not in example, "example must fill every slot, none left open"
    assert example.startswith("Northwind is hiring RevOps")
    assert "who's covering forecast accuracy meanwhile?" in example
    ENTRY.encode("utf-8")  # gate requires UTF-8; fail here, not at scoring
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
