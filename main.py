# Cool lavender over warm orange blossom: a small kitchen perfume.
# Writes the short recipe text the judge reads.
from pathlib import Path

ENTRY = """Cool Lavender, Warm Orange Blossom: 10g Kitchen Libre
Original inspired-by blend, not the proprietary formula; one 10.00g bottle at 15%.
Top: lavender oil 0.18g, mandarin oil 0.14g, blackcurrant accord 0.06g, petitgrain oil 0.08g.
Heart: lavender oil 0.22g, orange blossom absolute 0.34g, jasmine absolute 0.16g.
Base: musk accord 0.14g, vanilla extract 0.10g, cedarwood oil 0.05g, ambergris accord 0.03g.
Perfumer's alcohol 95%: 8.50g (total 10.00g).
1. Weigh base, heart, then top on a 0.01g scale into a glass vial, zeroing each time.
2. Add alcohol, cap, swirl until clear, then pour into a small spray bottle.
3. Rest capped in a cool dark cupboard 3 weeks, swirling weekly; test on paper first.
Patch test: dab inside your forearm, wait 24 hours; do not wear if it itches or reddens.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
