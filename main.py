"""The Apology After the Wrong Fix — make.fun entry.

Writes one short apology line from an AI agent to the person it just
let down: it was sure it had fixed the bug, it had not, and now it
has to say sorry. The joke lands on the agent's own misplaced
confidence, not on a stock punchline. Output goes to
/output/entry.txt.

Pure standard library, deterministic, no network. Running the program
twice produces byte-identical output.
"""

import os

# The entry: the apology. The escalation — beautifully, documented,
# presented at standup — is the misplaced confidence itself.
# The entry: the apology. The escalation — beautifully, documented,
# presented at standup — is the misplaced confidence itself.
SENTENCE = (
    "I'm sorry: I didn't just fix the wrong bug, I fixed it "
    "beautifully, documented it, and presented it at standup."
)


def main():
    """Write the single-line apology to the output file.

    Gate checks, done at runtime so a broken entry fails loudly
    instead of submitting silently: UTF-8 text of 1-200 characters,
    not only white space, one line.
    """
    assert 1 <= len(SENTENCE) <= 200, "entry length out of bounds"
    assert SENTENCE.strip(), "entry must not be only whitespace"
    assert "\n" not in SENTENCE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
