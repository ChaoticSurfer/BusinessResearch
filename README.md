# Business research

E-commerce research for Geotour (a private-tour company in Tbilisi): what to sell in Georgia, Israel and
the USA, how much it earns, and where to buy it. Started 2026-11-26.

## Start here

| Country | Summary | Verdict |
| --- | --- | --- |
| Georgia | [countries/georgia.md](countries/georgia.md) | Profitable on estimates: trip add-ons, gift boxes, fight gear from Pakistan, a Korean skincare carton |
| Israel | [countries/israel.md](countries/israel.md) | No store of our own; kosher add-ons for Israeli guests in Georgia |
| USA | [countries/usa.md](countries/usa.md) | No product passes yet; research continues with the process below |

## Folders

- `countries/` - one summary per country (also kept as editable Claude Docs, linked at the top of each file).
- `reports/` - the full research per study, each with a `README.md` and its `raw/` sources (agent reports,
  Semrush CSVs, Amazon and Etsy checks, Codex reviews):
  - `2026-11-26-georgia-ecommerce-products` - Georgia, five rounds plus the decision and top 5.
  - `2026-11-27-usa-israel-ecommerce` - USA and Israel, rounds 1-3.
  - `2026-11-27-georgia-fight-gear` - fight and gym gear in Georgia.
- `product-research/` - the US product-research process (`PROCESS.md`), the profit calculator
  (`profit_calc.py` with `fees-tariffs-2026-11-27.json`), candidate CSVs and round files.

## Run the calculator

```bash
python3 product-research/profit_calc.py product-research/candidates-round4.csv
```

Prices and costs are public asking prices or estimates; no supplier was contacted.
