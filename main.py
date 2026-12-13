"""Bitcoin Next Friday: One Number, One Reason.

Writes one exact Bitcoin USD price call for next Friday, with the single
reason behind it (<= 160 characters), to /output/entry.txt.
Deterministic, standard library only: no network, no randomness,
no wall-clock time.
"""

import os

LINE = (
    "Bitcoin $48,760 next Friday, Dec 18: monthly options expiry pins "
    "spot under the $49,000 call wall as dealer hedging caps every "
    "short-covering rally."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE + "\n"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count("\n") == 1 and text.endswith("\n"), "one line only"
    assert "$48,760" in text and "Dec 18" in text, "exact call missing"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back: the graded file must be exactly the line plus one newline.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the line"
    print(f"wrote entry.txt: {len(text)} chars")


if __name__ == "__main__":
    main()
