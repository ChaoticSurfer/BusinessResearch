# US product research process (living document)

Goal: find a product a small company can sell in the US (Amazon first, own Shopify store second),
sourced from wherever is cheapest, that clears the profit bar below. Each round runs the funnel,
records what was killed and why, and changes this process when a step kept failing.

## Profit bar (v2)

A product passes only if, at the typical Amazon price, after duty, freight, Amazon referral and
fulfilment fees, returns and storage:
- **Profit before ads at least USD 10 a unit and at least 30% of price**, and
- **break-even ad click at least USD 0.80** (profit x 8% conversion), so a launch can buy some traffic.
- **Or, for expensive items (bar v2, round 4):** profit at least USD 20 a unit and break-even click at
  least USD 1.50, even if margin is under 30%. A USD 90 product at 25% earns more per sale and can pay
  for ads, which a USD 30 product at 33% can't.
Why USD 10: fixed costs of a US company are about USD 900-2,000 a year; at USD 10 a unit,
200 units a year cover them.

## Funnel (v3)

| Step | What | Kill if | Tool |
|---|---|---|---|
| 1 Generate | Candidates priced USD 35-90, under about 1.5 lb packed, not regulated (no food, supplements, drug claims, children's toys, electronics needing FCC, weapons) | Typical price under USD 30 | Trend sources, Semrush, Amazon category browsing |
| 2 Amazon page 1 | Organic results: median price, median reviews, open sellers (under 300 reviews and 300+ sold a month), page-1 sales floor | Median reviews over 400, or fewer than 4 open sellers, or page-1 sales floor under 3,000 a month | Browser, amz page-1 script |
| 2b Winnable demand | Newer listings (under 12 months, under 100 reviews) that hold the target price and sell 300+ a month | None found | Browser, Keepa-style history if available |
| 3 Cost | Supplier price at 100-500 units, weight and box size, origin country (check India, Nepal, Pakistan, Vietnam before China) | Supplier price above the calculator's "max cost" | Alibaba/Made-in-China/IndiaMART via search, agents |
| 4 Profit | Calculator: duty by origin and HTS, freight per kg, FBA tier from real size, referral by category | Fails the profit bar | `profit_calc.py` |
| 5 Deep check | 50 critical reviews (what to fix), patents/trademarks, compliance, seasonality, 4 weeks of tracking | A blocker | Browser, agents |

## Lessons by round

- **Round 1 (2026-11-27):** 200 ideas, 27 checked on Amazon, 5 costed. All failed: anything under
  about USD 25 loses its margin to Amazon's ~USD 9 per unit and China's 25-45% duty. Best was the
  sauna hat at about USD 6 (27%). Changes: start at USD 35+, check origin countries other than China,
  check the packed size tier early, never add up "bought in past month" badges as sales.
- **Round 2 (2026-11-27):** 42 higher-priced terms checked on Amazon (`round2-amazon-scan.md`).
  Only one group passed the Amazon step: adult build-it kits (book nook, miniature house, mechanical
  wooden model, 3D wooden puzzle, music box kit) at USD 32-40 with 4-19 open sellers each, plus
  cocktail smoker kits. Light premium goods (moissanite, fountain pens, cashmere, silk) are price-cut
  or brand-held. The calculator showed why kits still fail by air: at about 1 kg, air freight adds
  USD 7 a unit. Changes: (1) the calculator now prints the **highest supplier price** that still passes,
  so supplier research targets a number; (2) kits over 0.5 kg are costed **by sea** (air only for a
  test batch); (3) Amazon fees are roughly 15% + USD 7 a unit, so a product passes only when landed
  cost is under about 37% of price at USD 40 and 43% at USD 60.
- **Round 3 (2026-11-27):** supplier prices for the kit group (`round2-kit-sourcing.md`) and a deep
  check of fly tying and whiskey smoker kits (`round3-deep-check.md`). The fly tying kit passed at
  first (USD 19.88, 36%), but an outside review by Codex found three missing costs. With them it makes
  USD 14.16 (25%) and fails.
    - A steel vise brings Section 232 (25%) on top of MFN and the 25% China list: about 54% duty.
    - Per-shipment costs: broker, bond, ISF and harbor fee, about USD 275 a sea shipment, plus USD 0.50
      prep and label a unit; sea freight to FBA including LCL minimums is about USD 2.80/kg, not 1.50.
    - Returns are refunds: price back minus 80% of the referral fee, plus an admin fee; the unit is
      written off.

  The whiskey smoker kit fails, and a competitor enforces a US patent (11,744,256) against Amazon
  sellers. The generic 3D puzzle fails at USD 34.99. Changes: (1) the calculator now models Section
  232, shipment fees, prep and refund-based returns (calibrated to Codex's numbers within USD 0.03);
  (2) China plus Amazon FBA only passes when the supplier price is under about 17-20% of the Amazon
  price, so round 4 looks at **origins outside China** (India, Nepal, Pakistan, Vietnam: no 25% list
  duty) and **prices of USD 45 and up**; (3) following Codex, **proof that demand can be won without
  ads now comes before sourcing**: newer listings (under 12 months, under 100 reviews) holding the
  target price and selling 300+ a month.
- **Round 4 (2026-11-27):** products priced USD 45-150 from outside China (`round4-non-china.md`,
  `candidates-round4.csv`). India and Pakistan pay MFN + 10%; Nepal, Ukraine and Armenia pay MFN only.
  Best on estimated costs: a Pakistani 3-layer ventilated bee suit at USD 97.50 (USD 26.75 a unit, 27%,
  break-even click USD 2.14) and a Pakistani kilt outfit set at USD 90 (USD 20.83, 23%). Both pass bar v2
  but rest on unverified supplier prices and unproven new-listing demand. A leather work apron (USD 14)
  and a utility kilt (USD 10.80) fail. Change: the high-ticket rule above. Next: Amazon page-1 and
  listing-age checks for "ventilated bee suit" and "mens kilt set", then supplier quotes from Sialkot.
  **Amazon check (same day) killed both:** USD 95-100 ventilated bee suits show no "bought" badges at
  all (page-1 floor 2,200 a month, almost all to LONGADS USD 28 suits with 3,700 reviews); "mens kilt
  set" shows about 300 a month on page 1, all to UT Kilts at USD 16. Fight gear from the same Sialkot
  suppliers is also small on Amazon US: bjj gi 1,450 a month (median USD 64), judo gi 750 (USD 77),
  wrestling singlet 3,550 (USD 24), thai pads 1,850 (USD 42), none with open sellers.
  **Change:** demand found by research agents through search snippets proved wrong twice. The Amazon
  page-1 check (step 2) now always runs **before** any sourcing or costing work, done in the browser,
  never taken from an agent's snippets.
- **Amazon access:** Amazon sometimes shows an "I am human" check in one browser profile. Claude does not
  solve captchas; another connected Chrome profile (Browser 3 on 2026-11-27) worked without it.
