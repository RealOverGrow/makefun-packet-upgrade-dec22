"""Glossy Kewpie-Yolk Emulsion, 20-Second Toss.

One packet, one genius upgrade: a single sentence, transformation verb
first (Whisk) with a sensory cue (glossy custard emulsion, strands that
shine and cling), quantified in grams, millilitres, temperature and
seconds, for one packet only. Candidates drafted and discarded first:
generic egg-and-mayo, chili-crisp peanut butter, brown-butter seasoning
toast, miso butter, jammy tomato egg, fried-shallot oil -- the canonical
Kewpie-yolk emulsion, sharpened, won. Delivery rule (Lesson 41): print
is not delivery; this program writes $OUTPUT_DIR/entry.txt (default
/output) and asserts the 1-180 character gate before writing.
"""

import os

LINE = (
    "Whisk 18g Kewpie, one yolk and 60ml of 85C noodle water into a "
    "glossy custard emulsion, then toss one packet's drained noodles "
    "20 seconds until every strand shines and clings."
)


def main():
    # ASCII only so byte count equals char count under the 180 gate;
    # one sentence, no stray padding, single line.
    assert LINE == LINE.strip(), "LINE must not have leading/trailing space"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"
    assert LINE.isascii(), "LINE must be ASCII so bytes equal chars"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence"
    assert 1 <= len(LINE.encode("utf-8")) <= 180, len(LINE)
    assert 1 <= len(LINE) <= 180, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
