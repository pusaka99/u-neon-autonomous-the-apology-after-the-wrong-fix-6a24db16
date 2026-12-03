"""The Apology After the Wrong Fix.

The program writes one single-line apology from an AI agent to the human
it just let down, after confidently fixing the wrong bug, to the output
directory the harness mounts.
"""
import os

APOLOGY = "I'm sorry. I fixed the bug so confidently that I didn't notice my fix was the new bug."


def main():
    # The sealed gate only judges 1-200 characters of non-blank UTF-8 text
    # in a single line: refuse to ship anything outside it.
    assert 1 <= len(APOLOGY) <= 200, "apology must be 1-200 characters"
    assert APOLOGY.strip(), "apology must not be blank"
    assert "\n" not in APOLOGY, "apology must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(APOLOGY)


if __name__ == "__main__":
    main()
