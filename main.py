#!/usr/bin/env python3
"""One-line 3-ingredient recipe entry.

Gate: /output/entry.txt is UTF-8, 1-160 characters, one line,
naming three ingredients and the trick that elevates them.
"""
import os

ENTRY = (
    "200g spaghetti, 60g butter, 1 lemon: brown butter hazelnut-amber, "
    "whisk in a ladle of pasta water, toss silk-glossy, "
    "lemon zest + squeeze last — €28 trattoria."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    for ingredient in ("spaghetti", "butter", "lemon"):
        assert ingredient in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
