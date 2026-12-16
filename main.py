"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable, copy-paste-ready cold email formula to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The formula: three subject-line variants, a short personalised opener
template with clear placeholders, one low-friction call to action, and
a short follow-up. Fill in the [brackets], send.
"""

import os

PARTS = [
    "SUBJECT LINES (pick one):",
    "1. Quick question about [Company]'s [goal]",
    "2. [First name], [result] for [Company] in [timeframe]?",
    "3. How [Company] could [outcome] without [pain]",
    "",
    "OPENER:",
    "Hi [First name], I saw [Company] [recent trigger: a launch, a hire, or a post]. "
    "Most [role]s I talk to want [goal] but keep hitting [pain point].",
    "",
    "BODY:",
    "We help [similar companies] get [specific outcome] by [what your product does], "
    "usually [proof: a number, e.g. in 30 days]. I can send a two-minute summary "
    "of what that would look like for [Company].",
    "",
    "CALL TO ACTION:",
    "Worth a 15-minute call on [day] at [time]?",
    "",
    "FOLLOW-UP (send after 3 days):",
    'Hi [First name], floating this back up. If a call is too much this week, '
    'reply "send it" and I will email the summary instead.',
]


def build_entry_text() -> str:
    """Assemble the formula from its labelled parts, one trailing newline."""
    return "\n".join(PARTS).strip() + "\n"


def validate(text: str) -> None:
    """Gate checks: UTF-8, 1-1000 characters, not only whitespace."""
    assert isinstance(text, str) and text.strip(), "entry is empty or only whitespace"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    text.encode("utf-8")
    for required in ("SUBJECT", "OPENER", "CALL TO ACTION", "FOLLOW-UP", "[First name]", "[Company]"):
        assert required in text, f"missing required piece: {required}"


def main() -> None:
    text = build_entry_text()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
