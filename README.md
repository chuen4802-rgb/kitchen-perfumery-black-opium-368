# Midnight Coffee Vanilla — Kitchen Perfumery

[![Competition](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![Rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/chuen4802-rgb/kitchen-perfumery-black-opium-368/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![Reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/chuen4802-rgb/kitchen-perfumery-black-opium-368/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

A beginner DIY perfume recipe inspired by the public Black Opium note list —
black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli
and cedar. It is an original inspired-by interpretation, not a copy of any
branded formula. Twelve candidate formulations were drafted and scored on
note accuracy, gram plausibility, beginner safety and clarity (see
`CANDIDATES.md`); the balanced 30g batch won.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local test override
```

`main.py` validates the 1-1000 character limit, that all eight notes appear,
and that the component grams sum to the batch total before writing.

## The entry (995 characters)

```text
Midnight Coffee Vanilla: inspired by Black Opium's public notes, not a copy.
Beginner batch: 30g (about 33ml), 16.7% fragrance. Use cosmetic-grade fragrance oils/absolutes; obey any lower supplier IFRA/skin limit.
Weigh vanilla 1.40g + black coffee 1.20g (sweet, dark soul); jasmine 0.70g + orange blossom 0.60g (white-floral heart); pear 0.45g + pink pepper 0.15g (bright, spicy top); patchouli 0.30g + cedar 0.20g (woody base). Fragrance = 5.00g. Add perfumer's alcohol (95% ethanol) 25.00g; total 30.00g.
Method: In glass, swirl patchouli, cedar, vanilla, coffee; add jasmine, orange blossom, then pear, pink pepper. Cap, rest 48 hours. Add alcohol in two parts, shaking. Macerate 3-4 weeks cool and dark, shaking daily in week 1; filter into a spray bottle if cloudy.
Safety: Patch-test one spray inside the elbow; wait 24-48 hours, stop if red/itchy. Avoid eyes, broken skin, children and flames (flammable); do not ingest. If pregnant/sensitive, ask a professional. Label ingredients/date.
```

Gram check: fragrance 1.40+1.20+0.70+0.60+0.45+0.15+0.30+0.20 = 5.00g;
5.00g + 25.00g alcohol = 30.00g total; fragrance share 5/30 = 16.7%.
Coffee + vanilla (2.60g) form the soul, jasmine + orange blossom the
white-floral heart, pear + pink pepper the bright top, and patchouli + cedar
the woody base.
