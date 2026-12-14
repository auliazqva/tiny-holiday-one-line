#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — one line, at most 140 characters.

Workshop method
---------------
Sixteen candidates were scored against the published brief, in its order:
charm and originality carry the most weight, then a crisp memorable name
and a celebration anyone could actually do today, then landing without
filler.  Generic greeting-card holidays (hug / kindness / gratitude days
with no specific ritual) were penalised, as were reruns of familiar
observances and ideas needing purchases, travel, or other people's
cooperation.  The winner is warm and specific: a two-word name you can
picture at once, a tiny treasure hunt in your own coat pockets, three
concrete things to do with what you find, and a thank-you to past-you as
the joke that lands without explaining itself.
"""

from pathlib import Path

# Candidate scores (0-10): charm, originality, memorability,
# doable_today, brevity; penalty subtracts for generic/filler ideas.
CANDIDATES = [
    ("Pocket Archaeology Day: excavate every coat pocket; spend, wear, or gift one treasure and thank past-you.",
     9.5, 9.5, 9.5, 9.5, 9.0, 0.0),
    ("Sockmate Day: wear your two loneliest unmatched socks and introduce them as a couple; they've waited long enough.",
     9.5, 8.0, 9.0, 9.5, 8.0, 0.5),
    ("Unsent Thank-You Day: finally send that thank-you you've been meaning to send, with one oddly specific detail.",
     9.0, 7.5, 8.5, 9.5, 8.5, 1.0),
    ("Little Victory Lap Day: after your smallest task, walk one slow lap around the table with both arms up.",
     9.0, 8.0, 8.5, 10.0, 8.5, 0.5),
    ("Forgotten Drawer Day: rescue one useful thing from the junk drawer and give it a job by dinner.",
     8.5, 8.5, 8.0, 9.5, 9.0, 0.0),
    ("Two-Chair Day: pull up an extra chair for future-you, and leave tomorrow's first task sitting on it.",
     8.5, 9.0, 7.5, 9.0, 8.0, 0.0),
    ("Second-Sip Day: take your first drink twice — once for thirst, once slowly, just to notice it.",
     8.0, 8.5, 8.0, 10.0, 8.5, 0.5),
    ("Window Wave Day: wave at one window you pass today, in case someone lonely is waving back unseen.",
     8.5, 7.5, 8.0, 9.0, 8.5, 1.0),
    ("Name Your Houseplant Day: give your quietest plant a grand title and address it formally all day.",
     8.5, 7.0, 8.5, 8.0, 8.5, 1.0),
    ("Last-Bite Ceremony Day: eat the final bite standing by a window and silently thank whoever cooked.",
     8.5, 8.0, 7.5, 9.0, 8.5, 0.5),
    ("Borrowed View Day: swap seats with someone for one meal and describe what their side of the room sees.",
     8.0, 8.5, 7.5, 7.0, 7.5, 0.0),
    ("Shadow Hug Day: at noon, hug your own shadow on the pavement; it has followed you faithfully all year.",
     8.5, 8.0, 8.0, 7.5, 8.0, 1.0),
    ("Tiny Parade Day: march once around the kitchen behind a spoon, humming your own parade music.",
     8.5, 7.5, 8.5, 9.5, 9.0, 1.5),
    ("Orphan Button Day: sew, glue, or proudly display one lost button instead of returning it to the tin.",
     7.5, 8.5, 7.5, 7.0, 8.0, 0.5),
    ("National Hug Day: hug someone you love and tell them how much they mean to you today.",
     7.0, 2.0, 6.0, 9.0, 8.0, 4.0),
    ("Kindness Day: do one kind thing for a stranger and spread a little joy wherever you go.",
     6.5, 1.5, 5.0, 9.0, 8.0, 4.5),
]


def score(candidate):
    line, charm, originality, memorability, doable, brevity, penalty = candidate
    if not 1 <= len(line) <= 140:
        return float("-inf")
    # Brief order: charm + originality most, then name + doable, then no filler.
    return (3.0 * charm + 3.0 * originality + 1.5 * memorability
            + 1.5 * doable + 1.0 * brevity - penalty)


WINNER = max(CANDIDATES, key=score)[0]


def main():
    # Self-check before writing: exactly one line, 1-140 characters.
    assert 1 <= len(WINNER) <= 140, f"winner length {len(WINNER)} out of 1-140"
    assert "\n" not in WINNER and "\r" not in WINNER, "winner must be single-line"
    assert WINNER.strip() == WINNER and WINNER.strip(), "winner must be non-blank"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(WINNER, encoding="utf-8")


if __name__ == "__main__":
    main()
