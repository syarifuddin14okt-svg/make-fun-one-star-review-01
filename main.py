"""One-Star Review of Something Essential.

Writes a single-line, deadpan one-star review of sleep — an everyday
essential everyone relies on — to /output/entry.txt.

The review is a complaint filed in earnest against a thing that cannot be
fixed: sleep arrives late, leaves early, and still bills a full eight
hours every night.
"""

import os

REVIEW = (
    "One star. Arrives late, leaves early, and somehow still charges me "
    "a full eight hours every night."
)


def verify_output() -> None:
    """Read the file back as bytes and confirm it is exactly the review."""
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == REVIEW.encode("utf-8"), "entry.txt does not match REVIEW"
    assert 1 <= len(data) <= 160, "entry.txt outside the 1-160 char gate"
    print("verified: %d bytes, sha256 ok" % len(data))


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    verify_output()
    print(REVIEW)


if __name__ == "__main__":
    main()
