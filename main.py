"""Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.

Choices: built only from the public notes (blackcurrant + pear; iris,
jasmine, orange blossom; praline, vanilla, patchouli, tonka bean).
A 50 g alcohol spray was picked over an oil roll-on because 20%
concentrate (10 g) in 40 g perfumer's alcohol projects the sweet
gourmand base better, and every amount is weighable on a 0.1 g kitchen
scale. Concentrate split is top 2.5 g / heart 3.5 g / base 4.0 g
(25/35/40), so the fruity opening lifts, florals carry the middle, and
the praline-vanilla base lasts. Notes that are not sold as plain
essential oils are named as buyable absolutes, butters or accords.
"""
import os

TEXT = """La Vie-inspired Kitchen Perfume (50g spray, 20% strength)
An original inspired-by blend from the public notes only.
Weigh on a 0.1g scale into a clean glass bottle:
Top: blackcurrant bud absolute 1.4g, pear accord 1.1g
Heart: orris (iris) butter 1.5g, jasmine absolute 1.2g, neroli (orange blossom) oil 0.8g
Base: praline accord (ethyl-maltol based) 1.5g, vanilla absolute 1.2g, tonka bean absolute 0.7g, patchouli oil 0.6g
Perfumer's alcohol 40g
1) Add base, then heart, then top; stir until orris and praline dissolve.
2) Pour in alcohol, cap and swirl. Rest dark and cool 2 weeks, shaking daily.
3) Chill 24h, coffee-filter into a spray bottle, rest 48h before wearing.
Safety: patch-test on inner elbow and wait 24h; do not use if red or itchy, and keep off broken skin and eyes."""

assert 1 <= len(TEXT) <= 800, len(TEXT)

if __name__ == "__main__":
    print(TEXT)
    print(f"\n[{len(TEXT)} chars]")
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
