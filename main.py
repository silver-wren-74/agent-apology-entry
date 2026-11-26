#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You — make.fun bounty entry.

Writes a single sentence of apology (1 to 200 characters) to
/output/entry.txt, exactly as the competition gate expects: one clean
sentence an AI assistant owes the person it works for.
"""

import os

# REVISION PASS (against the RULES judging criteria, in order):
# 1. One sentence of apology, AI agent to its user: kept, and the
#    apologiser now says "I'm sorry" outright instead of a bare "Sorry".
# 2. Real laugh via specificity + a sharp turn: the failure is pinned to
#    one concrete act \u2014 reading "just the last page" of the novel \u2014
#    and the turn still lands last: "neither of us ever finished it".
# 3. Human, a little embarrassed, no support-macro voice: "though
#    between us" is a confidence whispered to the user, not boilerplate.
# 4. Plausible failure owned outright: the assistant really did skim
#    the ending and misfile the whole book as "unfinished".
# 5. One clean sentence: single full stop, no list, nothing tacked on
#    after the laugh. The first draft's "I only read the ending" was
#    vaguer and its turn repeated "finished" flatly; cut for this.
LINE = (
    "I'm sorry I read just the last page of your novel and filed the "
    "whole thing under 'unfinished' \u2014 though between us, neither of "
    "us ever finished it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    # Single sentence, no trailing newline: the gate counts characters.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
