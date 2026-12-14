"""Write the Coco Mademoiselle-inspired DIY perfume recipe entry."""
import os
from pathlib import Path

RECIPE = """Mademoiselle-Style Orange Rose Spray (inspired-by recipe)
Makes 10 ml spray: 30 drops (1.5 ml) oil = 15% scent. Mix base, then heart, then top.
You need: 10 ml glass spray bottle, 8.5 ml perfumer's alcohol (190-proof grain) or 100-proof vodka, a paper strip, essential/fragrance oils (drops):
Base: 2 patchouli, 1 vetiver, 2 vanilla, 2 white musk
Heart: 7 May rose, 5 jasmine, 3 lychee
Top: 5 Sicilian orange, 3 bergapten-free bergamot
1. Drop base oils into the bottle. Swirl.
2. Add heart oils; lychee links rose to citrus. Swirl.
3. Add top oils. Dip paper strip, sniff.
4. Pour in alcohol, cap, shake 30 seconds.
5. Rest overnight somewhere dark; shake; wear next day.
Wear: citrus 15 min, florals to 2 h, then soft musk.
Safety: patch test; avoid eyes; no sun on sprayed skin 12 h."""


def main():
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
