import os

TEXT = """Beginner Black Opium-inspired perfume (55-60 ml, 20%)
Weigh into clean glass bottle (0.1 g scale; tare, pipettes):
2.0 g black coffee absolute
2.5 g vanilla absolute
1.5 g jasmine absolute
1.2 g orange blossom absolute
1.2 g pear accord (fragrance oil)
0.4 g pink pepper essential oil
0.7 g patchouli essential oil
0.5 g cedarwood essential oil
40 g perfumer's alcohol (190-proof); total 50 g.
1. Base first: patchouli, cedar, vanilla, coffee; swirl. Warm-water bath 5 min softens absolutes.
2. Add jasmine and orange blossom, then pear and pink pepper last; swirl each time.
3. Add alcohol slowly, cap, shake 30 seconds.
4. Macerate 14 days dark/cool, shake daily week 1. Let sediment settle; pour clear part into spray bottle or coffee-filter. Cure 3-7 more days before wearing.
Safety: flammable; keep from flame/heat/children, ventilate. Patch test inside elbow, wait 24 h; skip if itching/redness, broken skin, near eyes. Label/date.
Too sweet next batch: +0.3 g coffee, -0.3 g vanilla.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as out:
        out.write(TEXT)


if __name__ == "__main__":
    main()
