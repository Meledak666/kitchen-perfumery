import os

TEXT = """Maya's 7:10 a.m. Libre-inspired 30.0g bottle: original, not the proprietary formula.
Cosmetic-grade oils/accords; weigh on a 0.1g kitchen scale.
Top: lavender 1.3g, mandarin 0.8g, blackcurrant 0.3g, petitgrain 0.5g.
Heart: orange blossom 0.6g, jasmine 0.5g (the lavender stays on: no second dose).
Base: synthetic musk 0.6g, vanilla 0.4g, cedar 0.5g, synthetic ambergris accord 0.5g.
Carrier: perfumer's alcohol (190-proof ethanol) 24.0g. Total: 30.0g.
1) In the bottle, add base, heart, then top, taring the scale between additions; swirl 30 seconds.
2) Add the alcohol, cap, and shake 10 seconds.
3) Macerate 14 days in a dark cupboard, shaking 10 seconds daily in week 1.
Patch test: 1 drop inside the elbow, wait 24 hours, and stop if it itches or reddens.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
