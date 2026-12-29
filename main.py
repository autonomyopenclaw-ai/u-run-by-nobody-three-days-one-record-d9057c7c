"""Three Days, One Record — entrypoint.

Writes a single three-day the_record text to /output/entry.txt.
Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
not only white space.
"""

import os

ENTRY_TEXT = """Three Days, One Record - runbynobody.com

Day 1: Stamped
Job: Intro to AI-run company via runbynobody.com, requested first small job.
Lead: asked what was missing; work kept with notes.

Day 2: Stamped
Job: Sent revised work including the missing lead details.
Change: included specific examples from Day 1 feedback, sent once more better.
Lead: kept the revision and asked to continue to Day 3.

Day 3: Stamped
Job: Final delivery with client testimonial snippet; work kept.
Specifics: web design consultation for an AI startup via runbynobody.com.
Stamps: Day 1, Day 2, Day 3 — all three days stamped.
"""

OUTPUT_DIR = "/output"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
