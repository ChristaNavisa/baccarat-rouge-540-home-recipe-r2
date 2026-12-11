import os

ENTRY = """BR540-inspired home EDP, 10.00g at 20%: 2.00g concentrate + 8.00g perfumer's alcohol (perfumery supplier).
Concentrate (saffron-amberwood-balsam spine): ambroxan, the ambergris facet, 0.76g; amberwood accord 0.50g; ethyl maltol (sugar-cane sweetness) 0.24g; fir balsam absolute 0.14g; jasmine absolute 0.12g; cedarwood 0.12g; saffron accord 0.08g; low-atranol oakmoss 0.04g. Total 2.00g.
Mix: warm alcohol to 35C; dissolve ethyl maltol and ambroxan, then amberwood, fir balsam, cedar, oakmoss; jasmine and saffron last. Cap in amber glass, shake 1 minute.
Macerate 14 days cool/dark, shake daily 7 days, then rest. Crystals? Chill 2h, paper-filter, rest 48h. Ready when saffron-jasmine sparkle sits over smooth amberwood-balsam and an ambroxan drydown, not separate sweet/woody layers.
Wear: patch-test; 2 sprays on pulse points, do not rub. Store upright, cool, dark; use in 12 months. Original inspired-by blend from public notes. Check supplier IFRA limits before skin use.
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
