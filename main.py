"""Back Pay, Served Down Your Neck.

One shameless sentence in the umbrella's own voice: it did not break,
it collected. A hundred free drizzles thrown away, one real storm kept
and served down the owner's neck as back pay. Deterministic, stdlib
only, no network; writes the line to entry.txt under OUTPUT_DIR
(default /output).
"""

import os

LINE = "I became a bowl on purpose: a hundred drizzles I threw away for free, so in the one real storm I kept the rain — call it back pay, served down your neck."


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
