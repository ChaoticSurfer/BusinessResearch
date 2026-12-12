"""Amazon US unit-profit calculator for product research (see PROCESS.md).

Usage: python3 profit_calc.py candidates.csv
Each CSV row is one product; output is one line per product with landed cost, Amazon fees,
profit before ads, margin, break-even click price and PASS/FAIL against the profit bar.
Fee and tariff tables come from fees-tariffs-2026-11-27.json (2027 FBA rates, sales start 2027).
"""
import csv
import json
import math
import sys
from pathlib import Path

TABLES = json.loads((Path(__file__).parent / "fees-tariffs-2026-11-27.json").read_text())

PROFIT_BAR_USD = 10.0
MARGIN_BAR = 0.30
# Round 4: for expensive items the margin can be lower if each sale earns enough to pay for ads.
HIGH_TICKET_PROFIT_USD = 20.0
HIGH_TICKET_MIN_CPC = 1.50
CONVERSION_FOR_CPC = 0.08
FBA_2027_COLUMN = {"under_10": 3, "10_to_50": 4, "over_50": 5}
SMALL_STANDARD_BRACKETS = [(2, "<=2oz"), (4, "2-4oz"), (6, "4-6oz"), (8, "6-8oz"), (10, "8-10oz"),
                           (12, "10-12oz"), (14, "12-14oz"), (16, "14-16oz")]
LARGE_STANDARD_BRACKETS = [(4, "<=4oz"), (8, "4-8oz"), (12, "8-12oz"), (16, "12-16oz"),
                           (20, "1-1.25lb"), (24, "1.25-1.5lb"), (28, "1.5-1.75lb"), (32, "1.75-2lb"),
                           (36, "2-2.25lb"), (40, "2.25-2.5lb"), (44, "2.5-2.75lb"), (48, "2.75-3lb")]
INBOUND_PLACEMENT_PER_UNIT = 0.60
PREP_AND_LABEL_PER_UNIT = 0.50
STORAGE_PER_UNIT = 0.36  # about two months of off-peak standard-size storage (Q4 is about 1.11)
SHIPMENT_FIXED_USD = 275.0  # customs broker 150 + bond 75 + ocean filing (ISF) 50, per shipment
HARBOR_FEE_RATE = 0.00125  # ocean shipments only
FORMAL_ENTRY_THRESHOLD = 2500.0


def price_band(price):
    if price < 10:
        return "under_10"
    return "10_to_50" if price <= 50 else "over_50"


def extra_tariff(origin, china_list_pct, s232_pct):
    """Layers on top of MFN, as a fraction of customs value. Goods under Section 232 (steel,
    aluminium, copper content) pay 232 instead of the July 2026 forced-labor Section 301 duty."""
    rates = TABLES["tariffs_by_origin"]["forced_labor_301_rates"]
    china_lists = china_list_pct / 100 if origin == "China" else 0.0
    if s232_pct:
        return s232_pct / 100 + china_lists
    if origin == "China":
        return 0.125 + china_list_pct / 100
    if origin in rates["plus_12_5_pct"]:
        return 0.125
    if origin in rates["plus_10_pct"]:
        return 0.10
    return 0.0


def bracket_rows(tier_table):
    """The non-apparel table nests brackets under "rows"; the apparel table does not."""
    return tier_table.get("rows", tier_table)


def fba_fee(price, oz, dims_in, apparel):
    longest, median, shortest = sorted(dims_in, reverse=True)
    table = TABLES["fba_apparel" if apparel else "fba_nonapparel"]
    column = FBA_2027_COLUMN[price_band(price)]
    if oz <= 16 and longest <= 15 and median <= 12 and shortest <= 0.75:
        rows = bracket_rows(table["small_standard"])
        for limit, key in SMALL_STANDARD_BRACKETS:
            if oz <= limit:
                return rows[key][column], "small standard"
    if longest > 18 or median > 14 or shortest > 8 or oz > 320:
        raise ValueError("bulky size: price it by hand from the bulky table")
    dim_oz = longest * median * shortest / 139 * 16
    ship_oz = max(oz, dim_oz)
    large = table["large_standard"]
    rows = bracket_rows(large)
    for limit, key in LARGE_STANDARD_BRACKETS:
        if ship_oz <= limit:
            return rows[key][column], f"large standard {ship_oz / 16:.2f} lb"
    if "over_3lb_to_20lb" not in large:
        raise ValueError("apparel over 3 lb: the table has no rate; price it by hand")
    base = large["over_3lb_to_20lb"]["base"][column]
    return base + 0.08 * math.ceil((ship_oz - 48) / 4), f"large standard {ship_oz / 16:.2f} lb"


def referral_fee(price, category):
    rule = TABLES["referral"][category]
    if "pct" in rule:
        fee = price * rule["pct"] / 100
    else:
        band = next(t for t in rule["tiers"] if price <= t.get("to", float("inf")))
        fee = price * band["pct"] / 100
    return max(fee, rule.get("min", 0.0))


def evaluate(row):
    price = float(row["price"])
    unit_cost = float(row["unit_cost"])
    units = int(row["units"])
    kg = float(row["packed_kg"])
    dims = [float(x) for x in row["dims_in"].split("x")]
    duty_rate = float(row["mfn_pct"]) / 100 + extra_tariff(
        row["origin"], float(row.get("china_list_pct") or 0), float(row.get("s232_pct") or 0))
    shipment_value = unit_cost * units
    if shipment_value > FORMAL_ENTRY_THRESHOLD:
        mpf = min(max(shipment_value * 0.003464, 34.58), 670.86)
    else:
        mpf = 2.77
    entry_per_unit = (mpf + SHIPMENT_FIXED_USD + shipment_value * HARBOR_FEE_RATE) / units
    landed = (unit_cost + kg * float(row["freight_per_kg"]) + unit_cost * duty_rate + entry_per_unit
              + PREP_AND_LABEL_PER_UNIT)
    fulfil, tier = fba_fee(price, kg * 35.274, dims, row["apparel"] == "yes")
    fulfil = fulfil * (1 + TABLES["surcharges"]["fuel_and_logistics"]["rate"])
    referral = referral_fee(price, row["category"])
    # A refunded order: price back to the buyer, 80% of the referral fee credited back, Amazon keeps
    # a refund admin fee (20% of referral, capped at USD 5); the unit is assumed unsellable.
    returns = float(row["returns_pct"]) / 100 * (price - 0.8 * referral + min(5.0, 0.2 * referral))
    profit = price - landed - fulfil - referral - INBOUND_PLACEMENT_PER_UNIT - STORAGE_PER_UNIT - returns
    margin = profit / price
    break_even_cpc = profit * CONVERSION_FOR_CPC
    passed = profit >= PROFIT_BAR_USD and (
        margin >= MARGIN_BAR
        or (profit >= HIGH_TICKET_PROFIT_USD and break_even_cpc >= HIGH_TICKET_MIN_CPC))
    return {
        "name": row["name"], "price": price, "landed": landed, "duty_pct": duty_rate * 100,
        "fba": fulfil, "tier": tier, "referral": referral, "profit": profit, "margin": margin,
        "cpc": break_even_cpc, "verdict": "PASS" if passed else "FAIL",
    }


def max_unit_cost(row):
    """Highest supplier price at which the product still meets the profit bar (search in cents)."""
    cents = 0
    while cents < 100_000:
        trial = evaluate({**row, "unit_cost": str((cents + 1) / 100)})
        if trial["verdict"] != "PASS":
            break
        cents += 1
    return cents / 100 if cents else None


def main(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    results = [{**evaluate(row), "max_cost": max_unit_cost(row)} for row in rows]
    results.sort(key=lambda r: -r["profit"])
    print(f"{'product':34} {'price':>6} {'landed':>7} {'duty%':>6} {'fba':>6} {'refer':>6} "
          f"{'profit':>7} {'margin':>7} {'cpc':>5}  verdict  {'max cost':>8}  tier")
    for r in results:
        max_cost = f"{r['max_cost']:8.2f}" if r["max_cost"] is not None else "    none"
        print(f"{r['name'][:34]:34} {r['price']:6.2f} {r['landed']:7.2f} {r['duty_pct']:6.1f} {r['fba']:6.2f} "
              f"{r['referral']:6.2f} {r['profit']:7.2f} {r['margin']:7.0%} {r['cpc']:5.2f}  {r['verdict']:7}  "
              f"{max_cost}  {r['tier']}")


if __name__ == "__main__":
    main(sys.argv[1])
