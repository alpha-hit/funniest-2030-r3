"""The Funniest 2030 Prediction in One Line - round 3 entry.

Variants drafted fresh this session:
1. "In 2030, my $19 smart umbrella won't open until its 30-second ad
   ends, so I'll arrive soaked but fully informed about canned soup."
   CHOSEN: concrete price and ad length, an instant visual (standing
   in rain watching an ad), a plausible subscription-era annoyance,
   and the twist lands last. Broadly relatable, wholesome, one line.
2. "In 2030, the bus will arrive exactly on time, announce 'no delays
   today,' and 40 passengers will applaud like it just landed a plane."
   Rejected: warm and visual, but barely futuristic; the same joke
   works in any decade, so it reads as a generic transit gripe.
3. "In 2030, my toothbrush will book my dentist, rate my flossing
   2 stars, and still lose to the sock that vanishes in every wash."
   Rejected: three jokes competing in one line; the sock twist is
   unrelated to the setup, so the punchline feels bolted on.

Round 2 ranked near the bottom with a niche angle, so this round
changes angle decisively: no family/racing niche, no saturated
fridge/robot-barista/drone territory - just an everyday object, a
specific number, and a self-inflicted soaking everyone can picture.
"""

import os

LINE = (
    "In 2030, my $19 smart umbrella won't open until its 30-second ad "
    "ends, so I'll arrive soaked but fully informed about canned soup."
)


def main():
    assert len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "prediction.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
