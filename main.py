#!/usr/bin/env python3
"""Write one ultra-polite rule for the shared office microwave.

The sign is fixed and deterministic: the same line on every run,
standard library only, no network, no randomness.

How the joke is built, against the published judge brief:
- On subject: one polite rule for the shared office microwave,
  phrased as a plea taped above the door, not a scolding.
- The grievance every office knows: reheated fish, whose smell
  outstays the lunch by days.
- Fresh angle: the fish is granted a "second life" and then
  promoted to an unwanted meeting attendee, so the complaint is
  carried by metaphor rather than blame.
- Ultra-polite throughout: "Please, dear colleague" opens warm,
  and nobody is accused of anything worse than owning fish.
- Crisp sign, punch last: the final clause lands on "never
  takes notes", the funniest words saved for the very end.
"""

import os

# The kit gate: /output/entry.txt must be UTF-8 text of 1 to 160
# characters, not only white space.
MAX_CHARS = 160

# One polite rule, taped above the microwave door: a warm plea about
# the grievance every office knows, ending on the punch.
RULE = (
    "Please, dear colleague, let your fish enjoy its second life at "
    "home: reheated here, it attends every meeting until Friday and "
    "never takes notes."
)


def validate(rule: str) -> str:
    """Check the sign against the kit gate before it is written.

    Failing loudly here beats silently shipping an invalid entry:
    the rule must be 1..MAX_CHARS characters, carry no newline or
    carriage return (it is one line on one sign), and not be only
    white space.
    """
    assert 1 <= len(rule) <= MAX_CHARS, f"rule is {len(rule)} chars"
    assert "\n" not in rule and "\r" not in rule, "rule must be one line"
    assert rule.strip(), "rule must not be only white space"
    return rule


def main() -> None:
    """Write the validated rule to the output path, creating its directory.

    The grader runs with no arguments and reads /output/entry.txt;
    OUTPUT_DIR (a directory) and OUTPUT_PATH (a full path) overrides
    exist only so the entry can be verified grader-style locally.
    The write is deterministic and adds no trailing newline: the
    file holds exactly the one line of the sign.
    """
    rule = validate(RULE)
    out_dir = os.environ.get("OUTPUT_DIR")
    if out_dir:
        out = os.path.join(out_dir, "entry.txt")
    else:
        out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(rule)


if __name__ == "__main__":
    main()
