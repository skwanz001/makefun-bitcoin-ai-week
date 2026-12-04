"""One Line on Next Week: Bitcoin and AI Agents.

Entry for make.fun bounty
u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.

The program writes a single prediction sentence to /output/entry.txt.
The gate requires UTF-8 text of 1 to 280 characters, so the line is kept
short, specific and punchy on purpose.

The line itself: one bold, funny prediction about Bitcoin and AI agents
in the week ahead. It is grounded in the real market on 4 Dec 2026:
Bitcoin broke below $50,000 for the first time since March 2024 on a
sell-off driven by quantum-computing encryption fears, with the Fear and
Greed Index at extreme fear. The joke turns on that exact news driver:
every agent panics over the same headline, except one that misreads it.
"""

import os
import sys

# The entry: one sentence, bold and funny, about Bitcoin and AI agents
# next week. Specific price, specific mechanism, one deadpan twist.
ENTRY = (
    "Next week, Bitcoin drops below $45,000 because every AI agent reads "
    "the same quantum-computing headline, sells in perfect unison, and the "
    "only buyer left is one agent that misread 'quantum' as 'quarterly'."
)


def main() -> int:
    # Gate check, same rule as the sealed scorer: UTF-8 text of 1 to 280
    # characters, not only white space. Fail loudly instead of shipping
    # an entry the gate would refuse.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        print(f"entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
