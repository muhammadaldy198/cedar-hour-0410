"""Black Opium inspired recipe, build-backwards class.

Clean new entrypoint directory outside the flagged repos,
cold-written in this session from the locked candidate.
Counting ranked 4929/6104; the hour-six drydown is decided
and blotter-checkpointed before florals and top notes enter.
"""

import os

RECIPE = (
    "Build it backwards from hour six: vanilla, patchouli and cedar first, so "
    "the drydown is decided before the sparkle can lie.\n"
    "20g spray bottle, 20% concentrate: vanilla absolute 1.3g, patchouli oil "
    "0.4g, cedarwood oil 0.3g, coffee absolute 0.5g, jasmine absolute 0.5g, "
    "orange blossom absolute 0.5g, pear fragrance oil 0.4g, pink pepper oil "
    "0.1g, perfumer's alcohol 16.0g.\n"
    "Day 0: dissolve vanilla, patchouli, cedar, coffee in alcohol; blotter "
    "checkpoint: warm, dark, no sharp edge. Day 7: add jasmine and orange "
    "blossom; checkpoint: flowers sit inside the coffee, not on top. Day 12: "
    "chill 24h, decant clear, add pear and pink pepper last; rest 2 days. "
    "Checkpoint day 14: first spray pear-pepper, then jasmine, coffee heart, "
    "vanilla drydown.\n"
    "Patch-test 24h; keep from flame, eyes, broken skin; obey supplier "
    "skin-safe limits. Two sprays; the ending was built first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
