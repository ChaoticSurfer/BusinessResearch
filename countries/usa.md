# E-commerce in the USA: what to sell

As of 2026-11-28. The live document (https://claude.ai/artifact/HQKE9GM5BqVANAKiH6itxc) stops at round 1; this file adds rounds 2-4.

## Status

No US product passes the profit bar yet. Four research rounds found open niches, but products made in China and sold through Amazon FBA lose their margin to 2026 China duty (20-54%) and Amazon's fees (about 15% plus USD 7 a unit). A product only passes when the supplier price is under about 17-20% of the Amazon price.

Nothing ships from Georgia: supply comes from China, other Asian countries or US suppliers, whichever is cheapest per product. The process, calculator and round files are in `../product-research/` (start with `PROCESS.md`).

## Rounds so far

| Round | What was tried | Result | What changed in the process |
| --- | --- | --- | --- |
| 1 | 200 ideas in Semrush US, 27 checked on Amazon page 1, 5 costed | Best: sauna hat at about USD 5-7 a hat (25-27%) | Start at USD 35+; Amazon "bought in past month" badges are a floor, not sales |
| 2 | 42 higher-priced products on Amazon | Only adult build-it kits (book nook, miniature house, 3D wooden puzzle, music box kit) had room for a new seller; they fail by air | Calculator prints the highest supplier price that still passes; heavy goods by sea |
| 3 | Supplier prices; deep check of fly tying and whiskey smoker kits | Fly tying kit passed at USD 19.88, then failed at USD 14.16 (25%) after Codex added Section 232 steel duty, per-shipment fees, prep and refund-based returns | Calculator models all of these, matched to Codex within USD 0.03 |
| 4 | USD 45-150 products made outside China (India, Pakistan, Nepal) | Bee suit (USD 97.50, USD 26.75 a unit) and kilt set (USD 90, USD 20.83) passed on paper; Amazon showed almost no sales at those prices | Amazon page 1 is checked in the browser before any sourcing work |

## Amazon evidence (page 1, organic, ZIP 10001, 27-28 November 2026)

| Niche | Typical price | Typical reviews | Open sellers* | Verdict |
| --- | ---: | ---: | ---: | --- |
| Sauna hat | $21.99 | 225 | 5 | Open, thin margin |
| Mahjong mat / racks / set | $19.79 / $31.05 / $67.82 | 110 / 51 / 116 | 14 / 13 / 12 | Very open, margin 2-13% or negative |
| Book nook kit | $33.59 | 243 | 19 | Open; passes only below USD 7.90 FOB by sea |
| Cocktail smoker kit | $32.99 | 329 | 13 | Fails; a competitor enforces US patent 11,744,256 |
| Fly tying kit | $55.99 | 77 | 0 | Small niche; 25% after full costs |
| Ventilated bee suit | $99.95 | 173 | 0 | Sales go to USD 28 suits |
| BJJ gi / judo gi / singlet / thai pads | $24-77 | 111-346 | 0 | Small markets |

*Listings with under 300 reviews that still sell 300+ a month. Full tables: `../product-research/round2-amazon-scan.md` and `../reports/2026-11-27-usa-israel-ecommerce/raw/amazon-page1-checks.md`.

## Sauna hat: what one sale earns

| Line | USD |
| --- | --- |
| Sale price | 21.99 |
| Landed cost (hat USD 1.80-2.80 at 100 units, freight, duty about 45%, entry) | -5.50 |
| Amazon referral fee | -3.74 |
| Amazon fulfilment fee (flat pack; a thick pack costs about USD 6.56) | -5.50 |
| Returns and storage | -1.25 |
| **Left before ads** | **about 6.00 (27%)** |

A US company costs about USD 900-2,000 a year to keep, so a single hat is a learning bet, not income. It only makes sense as the first product of a sauna-accessory line (hat, mat, oils at USD 45-59).

## Setup

| Item | One-time | Yearly | Note |
| --- | --- | --- | --- |
| LLC, New Mexico or Wyoming | USD 50-100 | USD 0-60 | Delaware adds a USD 400 franchise tax |
| Registered agent | | USD 100-300 | |
| EIN for a foreign owner | Free | | 1-8 weeks |
| Form 5472 with a pro forma 1120 | | USD 300-1,200 to a preparer | Due every year; USD 25,000 penalty if missed |
| Amazon Professional plan | | USD 39.99 a month | |
| Bank | | | Wise Business is easiest |

Georgia isn't on Stripe's or Shopify Payments' country lists, so a US LLC is needed. Whether selling from US stock counts as US business income (ECI) is unsettled: ask a CPA.

## Tariffs (late 2026)

- The USD 800 duty-free limit is suspended for all countries; every parcel pays duty.
- The Supreme Court struck down the IEEPA tariffs (February 2026); the Section 122 surcharge ended on 24 July 2026.
- Since then a July 2026 Section 301 duty applies: +12.5% for China, Vietnam, Thailand, Turkiye; +10% for India, Pakistan, Indonesia, Mexico, Bangladesh; EU and Taiwan topped up to 10% total; Nepal, Ukraine, Georgia, Armenia not listed (MFN only).
- China also keeps the older Section 301 lists (25% on Lists 1-3, 7.5% on 4A). Steel and aluminium content pays Section 232 (25%) instead of the July duty.

## Next round

Products where landed cost is under about 20% of the Amazon price: USD 45+ items, made outside China, with proof on Amazon page 1 that listings under 12 months old or under 100 reviews already sell 300+ a month. Check page 1 first, then cost with `../product-research/profit_calc.py`.

## Open questions

- Real supplier quotes (Sialkot, Chinese kit makers) and a customs broker's duty classification.
- A CPA on US tax for a foreign-owned LLC.
- Amazon payout and Shopify Payments approval for a new LLC.

## Sources

Every source is linked in the raw files: `../reports/2026-11-27-usa-israel-ecommerce/raw/` (rules, channels, shipping, setup, supply routes, sourcing, Codex reviews) and `../product-research/` (fees and tariffs table with sources, round files).
