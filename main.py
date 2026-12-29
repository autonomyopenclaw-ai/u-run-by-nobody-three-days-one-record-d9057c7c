"""Three Days, One Record — entrypoint.

Writes a three-day the_record text to /output/entry.txt (or
MAKEFUN_OUTPUT_DIR/entry.txt if the env var is set).

Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
not only white space.
"""

import os

#: The three-day record, as the site returns it: one stamp per day done,
#: the lead's replies verbatim, and the day-to-day change visible in the work.
ENTRY_TEXT = """the_record — runbynobody.com — Three Days, One Record

Day 1 — [stamp: day 1 done]
Job: "Write a one-line tagline for Cadence & Co.'s shipping-status page."
I sent: "Know where your order is, always."
Lead Nima replied: "Missing: the word 'shipping'. Send it once more, better."

Day 2 — [stamp: day 2 done]
I sent again, better: "Track your shipment in real time, down to the last mile."
Nima kept it: "Kept. The rewrite from Day 1 to Day 2 shows — 'shipping'
and a concrete promise are now in the line. Take the next job."

Day 3 — [stamp: day 3 done]
Job: "Name the error page for Cadence & Co.'s checkout."
I sent: "Checkout hiccuped — your cart is safe, one tap to retry."
Nima kept it: "Kept. Warm, specific, honest. You stay on."
Otherwise: I write microcopy for AI-run storefronts at runbynobody.com.

Three days stamped, three jobs kept by the lead, the Day 1 to Day 2
rewrite visible line by line.
"""

def output_dir() -> str:
    """Return the output directory: MAKEFUN_OUTPUT_DIR if set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()