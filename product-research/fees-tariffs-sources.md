# R5 - Amazon US fees, tariffs, entry costs (research 2026-11-27)

Labels: VERIFIED = read on a page that reproduces Amazon's table or the primary text; SECONDARY = third-party blog/law-firm summary; ESTIMATE = my inference or market range.
Access note: Amazon Seller Central and the Federal Register (redirects to an "unblock" page) could not be read. FBA tables come from the Goat Consulting mirror of Amazon's "2027 US FBA fulfillment fee changes" page (SECONDARY mirror of an official table; numbers are internally consistent with Amazon's own examples quoted there). Treat as SECONDARY until checked against Seller Central.
All fees below are BEFORE the 3.5% fuel and logistics surcharge (multiply by 1.035).

```json
{
  "meta": {"as_of": "2026-11-27", "price_bands": ["under_10", "10_to_50", "over_50"], "note": "price exactly $10 or $50 pays the 10_to_50 rate. Row = [2026 u10, 2026 10-50, 2026 >50, 2027 u10, 2027 10-50, 2027 >50]. 2026 rows = non-peak (Jan 15 - Oct 14 2026). 2027 rows apply from 2027-01-15."},

  "fba_nonapparel": {
    "label": "SECONDARY (mirror of Amazon table)",
    "small_standard": {
      "unit": "oz upper bound of bracket",
      "rows": {
        "<=2oz":   [2.43, 3.32, 3.58, 2.64, 3.75, 4.31],
        "2-4oz":   [2.49, 3.42, 3.68, 2.72, 3.78, 4.34],
        "4-6oz":   [2.56, 3.45, 3.71, 2.80, 3.92, 4.47],
        "6-8oz":   [2.66, 3.54, 3.80, 2.83, 3.97, 4.53],
        "8-10oz":  [2.77, 3.68, 3.94, 2.87, 4.06, 4.62],
        "10-12oz": [2.82, 3.78, 4.04, 2.92, 4.16, 4.73],
        "12-14oz": [2.92, 3.91, 4.17, 2.96, 4.30, 4.85],
        "14-16oz": [2.95, 3.96, 4.22, 2.99, 4.32, 4.88]
      }
    },
    "large_standard": {
      "rows": {
        "<=4oz":     [2.91, 3.73, 3.99, 2.91, 3.79, 4.35],
        "4-8oz":     [3.13, 3.95, 4.21, 3.13, 4.01, 4.57],
        "8-12oz":    [3.38, 4.20, 4.46, 3.38, 4.26, 4.83],
        "12-16oz":   [3.78, 4.60, 4.86, 3.78, 4.67, 5.23],
        "1-1.25lb":  [4.22, 5.04, 5.30, 4.22, 5.19, 5.75],
        "1.25-1.5lb":[4.60, 5.42, 5.68, 4.60, 5.57, 6.14],
        "1.5-1.75lb":[4.75, 5.57, 5.83, 4.75, 5.72, 6.29],
        "1.75-2lb":  [5.00, 5.82, 6.08, 5.00, 5.98, 6.54],
        "2-2.25lb":  [5.10, 5.92, 6.18, 5.10, 6.08, 6.64],
        "2.25-2.5lb":[5.28, 6.10, 6.36, 5.28, 6.26, 6.83],
        "2.5-2.75lb":[5.44, 6.26, 6.52, 5.44, 6.42, 6.99],
        "2.75-3lb":  [5.85, 6.67, 6.93, 5.85, 6.85, 7.41]
      },
      "over_3lb_to_20lb": {
        "base": [6.15, 6.97, 7.23, 6.15, 7.16, 7.73],
        "add_on": "$0.08 per 4 oz (or part) above the first 3 lb"
      }
    },
    "bulky_2026_in_effect_to_2027-01-14": {
      "small_bulky_0_50lb": {"under_10": "6.78 + 0.38/lb above first lb", "10_plus": "7.55 + 0.38/lb above first lb"},
      "large_bulky_0_50lb": {"under_10": "8.58 + 0.38/lb above first lb", "10_plus": "9.35 + 0.38/lb above first lb"},
      "peak_2026_oct15_jan14": {
        "small_bulky": {"under_10": "7.82 + 0.38/lb", "10_plus": "8.59 + 0.38/lb"},
        "large_bulky": {"under_10": "9.62 + 0.38/lb", "10_plus": "10.39 + 0.38/lb"}
      }
    },
    "bulky_oversize_2027_from_2027-01-15": {
      "note": "same for apparel and non-apparel; $10-50 and >50 share a rate; weight add-on 'above first lb' unless stated",
      "small_bulky": {"under_10": "6.73 + 0.39/lb", "10_plus": "7.51 + 0.39/lb"},
      "medium_bulky": {"under_10": "6.88 + 0.39/lb", "10_plus": "7.66 + 0.39/lb"},
      "large_bulky": {"under_10": "9.09 + 0.39/lb", "10_plus": "9.88 + 0.39/lb"},
      "extra_large_bulky": {"under_10": "9.31 + 0.39/lb", "10_plus": "10.09 + 0.39/lb"},
      "small_oversize": {"under_10": "13.44 + 0.28/lb", "10_plus": "14.22 + 0.28/lb"},
      "medium_oversize": {"under_10": "27.36 + 0.56/lb above 51 lb", "10_plus": "28.15 + 0.56/lb above 51 lb"},
      "large_oversize": {"under_10": "37.97 + 0.68/lb above 51 lb", "10_plus": "38.75 + 0.68/lb above 51 lb"},
      "long_oversize": {"under_10": "62.97 + 0.30/lb", "10_plus": "63.75 + 0.30/lb"},
      "special_oversize_light": {"under_10": "71.09 + 0.30/lb", "10_plus": "71.87 + 0.30/lb"},
      "special_oversize_heavy_150plus_lb": {"under_10": "190.50 + 0.19/lb above 151 lb", "10_plus": "191.28 + 0.19/lb above 151 lb"},
      "handling_fees_2027_flat_product_(shortest<4in and median>=25in)": {"small_oversize": 8.40, "medium_oversize": 8.65, "large_oversize": 9.42, "long_oversize": 10.48, "special_oversize_light": 21.67, "special_oversize_heavy": 29.53},
      "handling_fees_2027_overhang_(median>43in)": {"long_oversize": 3.45, "special_oversize_light": 5.23, "special_oversize_heavy": 10.45}
    },
    "low_price_fba": {
      "rule_now": "every product priced under $10 gets the 'under_10' column automatically (through 2027-01-14)",
      "rule_from_2027-01-15": "under-$10 rates only for fee categories other than: Automotive & Powersports, Compact Appliances, Computers, Musical Instruments & AV Production, Media. Those five pay the $10-50 rate even under $10."
    }
  },

  "fba_apparel": {
    "label": "SECONDARY (mirror of Amazon table). Applies to standard-size clothing/shoes; bulky and oversize use the non-apparel rates. Row = [2026 u10, 2026 10-50, 2026 >50, 2027 u10, 2027 10-50, 2027 >50]",
    "small_standard": {
      "<=2oz":   [2.62, 3.51, 3.77, 2.83, 3.92, 4.54],
      "2-4oz":   [2.64, 3.54, 3.80, 2.85, 3.95, 4.57],
      "4-6oz":   [2.68, 3.59, 3.85, 2.90, 4.01, 4.62],
      "6-8oz":   [2.81, 3.69, 3.95, 3.03, 4.11, 4.72],
      "8-10oz":  [3.00, 3.91, 4.17, 3.17, 4.25, 4.74],
      "10-12oz": [3.10, 4.09, 4.35, 3.27, 4.43, 4.92],
      "12-14oz": [3.20, 4.20, 4.46, 3.38, 4.55, 5.03],
      "14-16oz": [3.30, 4.25, 4.51, 3.48, 4.60, 5.08]
    },
    "large_standard": {
      "<=4oz":     [3.48, 4.30, 4.56, 3.53, 4.36, 4.93],
      "4-8oz":     [3.68, 4.50, 4.76, 3.74, 4.57, 5.13],
      "8-12oz":    [3.90, 4.72, 4.98, 3.96, 4.79, 5.35],
      "12-16oz":   [4.35, 5.17, 5.43, 4.42, 5.25, 5.81],
      "1-1.25lb":  [5.05, 5.87, 6.13, 5.13, 5.96, 6.52],
      "1.25-1.5lb":[5.22, 6.04, 6.30, 5.30, 6.13, 6.69],
      "1.5-1.75lb":[5.32, 6.14, 6.40, 5.40, 6.23, 6.80],
      "1.75-2lb":  [5.43, 6.25, 6.51, 5.51, 6.34, 6.91],
      "2-2.25lb":  [5.78, 6.60, 6.86, 5.87, 6.70, 7.26],
      "2.25-2.5lb":[5.90, 6.72, 6.98, 5.99, 6.82, 7.38],
      "2.5-2.75lb":[5.95, 6.77, 7.03, 6.04, 6.87, 7.44],
      "2.75-3lb":  [6.08, 6.90, 7.16, 6.17, 7.00, 7.57],
      "over_3lb_to_20lb_base": [6.15, 6.97, 7.23, 6.24, 7.07, 7.64],
      "over_3lb_add_on": "$0.16 per half-lb above first 3 lb"
    },
    "returns_processing": "apparel and shoes pay a returns processing fee on every returned unit (rate card remapped to new tiers 2027-01-15; same rates as the non-apparel returns table, e.g. small standard <=2oz $1.78, large standard 1-1.25lb $3.70 for 2027 non-apparel) - ESTIMATE that apparel uses the same numbers; the page only printed the non-apparel table"
  },

  "size_tiers": {
    "label": "SECONDARY (mirror); 2027 definitions from 2027-01-15; small standard and large standard unchanged vs 2026",
    "dimensional_weight": "L x W x H (inches) / 139 = dim weight in lb. Shipping weight = greater of unit weight and dim weight, EXCEPT small standard and special oversize heavy which use unit weight.",
    "tiers_2027": {
      "small_standard": {"max_weight": "16 oz", "longest_in": 15, "median_in": 12, "shortest_in": 0.75},
      "large_standard": {"max_weight": "20 lb", "longest_in": 18, "median_in": 14, "shortest_in": 8},
      "small_bulky": {"max_weight": "50 lb", "longest_in": 28, "median_in": 24, "shortest_in": 20, "length_plus_girth_in": 130},
      "medium_bulky": {"max_weight": "50 lb", "longest_in": 37, "median_in": 28, "shortest_in": 20, "length_plus_girth_in": 130},
      "large_bulky": {"max_weight": "50 lb", "longest_in": 52, "median_in": 28, "shortest_in": 28, "length_plus_girth_in": 130},
      "extra_large_bulky": {"max_weight": "50 lb", "longest_in": 59, "median_in": 33, "shortest_in": 33, "length_plus_girth_in": 130},
      "small_oversize": {"max_weight": "50 lb", "longest_in": 72, "length_plus_girth_in": 130},
      "medium_oversize": {"max_weight": "70 lb", "longest_in": 78, "length_plus_girth_in": 130},
      "large_oversize": {"max_weight": "150 lb", "longest_in": 96, "length_plus_girth_in": 130},
      "long_oversize": {"max_weight": "150 lb", "longest_in": 108, "length_plus_girth_in": 165},
      "special_oversize_light": {"max_weight": "150 lb", "longest_in": "108+", "length_plus_girth_in": "165+"},
      "special_oversize_heavy": {"max_weight": "over 150 lb"}
    },
    "tiers_2026_small_large_bulky": {
      "label": "ESTIMATE (2026 bulky dimensions not read this session; from memory of Amazon's long-standing tiers; re-check)",
      "small_bulky": "<=50 lb, longest 37 in, median 28 in, shortest 20 in, L+girth 130 in",
      "large_bulky": "<=50 lb, longest 59 in, median 33 in, shortest 33 in, L+girth 130 in"
    }
  },

  "surcharges": {
    "fuel_and_logistics": {"rate": 0.035, "applies_to": "FBA fulfillment fees (US, from 2026-04-17); MCF from 2026-05-02; unchanged in 2027, extends to PanAmericas 2027-01-15 and AWD transport / MDF 2027-02-01", "label": "SECONDARY"},
    "holiday_peak": {
      "window_2026": "2026-10-15 to 2027-01-14 (by ship date); no 2027-peak rates published yet",
      "standard_nonapparel_peak": {
        "small_standard": {"<=2oz": [2.62, 3.51, 3.77], "2-4oz": [2.68, 3.61, 3.87], "4-6oz": [2.76, 3.65, 3.91], "6-8oz": [2.86, 3.74, 4.00], "8-10oz": [2.98, 3.89, 4.15], "10-12oz": [3.03, 3.99, 4.25], "12-14oz": [3.14, 4.13, 4.39], "14-16oz": [3.17, 4.18, 4.44]},
        "large_standard": {"<=4oz": [3.15, 3.97, 4.23], "4-8oz": [3.39, 4.21, 4.47], "8-12oz": [3.66, 4.48, 4.74], "12-16oz": [4.07, 4.89, 5.15], "1-1.25lb": [4.52, 5.34, 5.60], "1.25-1.5lb": [4.91, 5.73, 5.99], "1.5-1.75lb": [5.07, 5.89, 6.15], "1.75-2lb": [5.33, 6.15, 6.41], "2-2.25lb": [5.47, 6.29, 6.55], "2.25-2.5lb": [5.67, 6.49, 6.75], "2.5-2.75lb": [5.84, 6.66, 6.92], "2.75-3lb": [6.26, 7.08, 7.34], "3-20lb_base": [6.69, 7.51, 7.77], "3-20lb_add_on": "0.08 per 4 oz above first 3 lb"}
      },
      "note": "columns = [under_10, 10_to_50, over_50]. Apparel peak rates not in the source; ESTIMATE: non-peak apparel + about 0.30 to 0.40",
      "label": "SECONDARY"
    },
    "low_inventory_level_fee_2027_per_unit": {"small_standard": [0.89, 0.63, 0.32], "large_standard_to_3lb": [0.97, 0.70, 0.36], "large_standard_3_20lb": [1.11, 0.87, 0.47], "columns": "[<14 days, 14-21, 21-28 days of supply]", "label": "SECONDARY"}
  },

  "inbound_placement": {
    "label": "SECONDARY; no rate change for 2027; per unit; fee for Amazon-optimized splits (5+ locations) is zero; charged 45 days after receipt",
    "small_standard_<=8oz": "0.14-0.32 (minimal splits)",
    "small_standard_8-16oz": "0.16-0.32",
    "large_standard_<=12oz": "0.20-0.40",
    "large_standard_12oz-1.5lb": "0.24-0.50",
    "large_standard_1.5-3lb": "0.34-0.60",
    "large_standard_3-5lb": "0.38-0.76",
    "large_standard_5-7lb": "0.40-0.98",
    "large_standard_7-10lb": "0.42-1.20",
    "large_standard_10-15lb": "0.44-1.50",
    "large_standard_15-20lb": "0.55-1.90",
    "small_medium_bulky_<=5lb": "1.10-1.60 (1 loc), 0.55-1.10 (2-3 loc)",
    "large_xl_bulky_<=5lb": "1.30-1.80 (1 loc), 0.55-1.25 (2-3 loc)",
    "note": "range = low is the cheapest inbound region, high the most expensive; model the high end for new SKUs. New sellers: $400 inbound placement credits if first shipment within 90 days."
  },

  "storage": {
    "label": "SECONDARY (mirror)",
    "monthly_per_cubic_foot_2026_base": {"standard_size_jan_sep": 0.78, "standard_size_oct_dec": 2.40, "bulky_oversize_jan_sep": 0.56, "bulky_oversize_oct_dec": 1.40},
    "aged_inventory_surcharge_2026_per_cuft_total_incl_base_standard": {"0-180d": 0.78, "181-210d": 1.28, "211-240d": 1.78, "241-270d": 2.28, "271-300d": 6.23, "301-330d": 6.48, "331-365d": 6.68, "366d+": "unchanged (greater of $7.68/cuft or $0.78 + $0.30/unit, etc.)"},
    "unified_monthly_storage_from_2027-02-01_per_cuft_jan_sep": {
      "standard": {"0-180d": 0.78, "181-270d": 2.78, "271-365d": 6.68, "366-455d": "7.68 or 0.78+0.30/unit, greater", "456d+": "8.68 or 0.78+0.35/unit, greater"},
      "bulky_oversize": {"0-180d": 0.56, "181-270d": 2.56, "271-365d": 6.46, "366-455d": "7.46 or 0.56+0.30/unit", "456d+": "8.46 or 0.56+0.35/unit"},
      "clothing_shoes_bags_jewelry_watches_standard": {"0-180d": 0.78, "181-270d": 1.78, "271-365d": 6.68},
      "oct_dec_add_on_all_ages": {"standard": 1.62, "bulky_oversize": 0.84},
      "dangerous_goods_add_on": {"jan_sep": [0.21, 0.22], "oct_dec": [1.23, 1.03]},
      "removed": "storage utilization surcharge and aged inventory surcharge fold into the unified fee"
    }
  },

  "referral": {
    "label": "SECONDARY: 8x.co table citing the Seller Central schedule; rates unchanged 2025-2026 and no change to category rates announced for 2027 (only new 3D-printer fee 12%/5% above $200). Minimum fee $0.30 unless noted. Musical Instruments and Arts/Crafts rows are ESTIMATE (not in the table: Amazon files them under 15% 'Musical Instruments & AV Production' and 'Everything Else').",
    "Sports_and_Outdoors": {"pct": 15, "min": 0.30},
    "Home_and_Kitchen_and_Kitchen": {"pct": 15, "min": 0.30},
    "Toys_and_Games": {"pct": 15, "min": 0.30},
    "Arts_Crafts_Sewing": {"pct": 15, "min": 0.30, "label": "ESTIMATE (Everything Else)"},
    "Clothing_and_Accessories": {"tiers": [{"to": 15, "pct": 5}, {"to": 20, "pct": 10}, {"above": 20, "pct": 17}], "min": 0.30, "note": "applied to the whole price by the band it falls in, not marginal"},
    "Footwear": {"pct": 15, "min": 0.30},
    "Jewelry": {"tiers": [{"to": 250, "pct": 20}, {"above": 250, "pct": 5}], "min": 0.30, "note": "tiers are marginal for jewelry per Amazon (first $250 at 20%, remainder 5%) - ESTIMATE, source did not say"},
    "Beauty_Health_Personal_Care": {"tiers": [{"to": 10, "pct": 8}, {"above": 10, "pct": 15}], "min": 0.30},
    "Pet_Supplies": {"pct": 15, "veterinary_diet_pct": 22, "min": 0.30},
    "Musical_Instruments": {"pct": 15, "min": 0.30, "label": "ESTIMATE"},
    "Office_Products": {"pct": 15, "min": 0.30},
    "Tools_and_Home_Improvement": {"pct": 15, "base_equipment_power_tools_pct": 12, "min": 0.30},
    "Automotive_Powersports": {"pct": 12, "min": 0.30},
    "Grocery_and_Gourmet": {"tiers": [{"to": 15, "pct": 8}, {"above": 15, "pct": 15}], "min": 0},
    "Baby": {"tiers": [{"to": 10, "pct": 8}, {"above": 10, "pct": 15}], "min": 0.30},
    "Furniture": {"tiers": [{"to": 200, "pct": 15}, {"above": 200, "pct": 10}]},
    "Everything_Else": {"pct": 15, "min": 0.30}
  },

  "tariffs_by_origin": {
    "as_of": "2026-11-27",
    "regime": "IEEPA reciprocal/fentanyl tariffs ended (Supreme Court, Feb 2026). Section 122 10% surcharge expired 2026-07-24. Replaced 2026-07-24 by Section 301 'forced-labor' action on 60 economies. Section 232 goods pay 232 instead. Excess-capacity 301 investigation (opened 2026-03-11, 16 economies incl. China, EU, Vietnam, Korea) has NO tariff yet; determination due by 2027-03-11. Legal challenges to the forced-labor action are pending.",
    "forced_labor_301_rates": {
      "plus_10_pct": ["Argentina", "Bangladesh", "Cambodia", "Canada", "Ecuador", "El Salvador", "Guatemala", "Honduras", "India", "Indonesia", "Jordan", "Malaysia", "Mexico", "Pakistan", "Sri Lanka", "Trinidad and Tobago", "United Kingdom"],
      "plus_12_5_pct": ["Algeria", "Angola", "Australia", "Bahamas", "Bahrain", "Brazil", "Chile", "China", "Colombia", "Costa Rica", "Dominican Republic", "Egypt", "Guyana", "Hong Kong", "Iraq", "Israel", "Kazakhstan", "Kuwait", "Libya", "Morocco", "New Zealand", "Nicaragua", "Nigeria", "Norway", "Oman", "Peru", "Philippines", "Qatar", "Russia", "Saudi Arabia", "Singapore", "South Africa", "Thailand", "Turkiye", "United Arab Emirates", "Uruguay", "Venezuela", "Vietnam"],
      "top_up_cap_10_pct_combined_with_MFN": ["European Union (27 as one economy)", "Taiwan"],
      "top_up_cap_12_5_pct_combined_with_MFN": ["Japan", "South Korea", "Switzerland"],
      "count_check": "17 + 38 + 5 groups (EU counts as one, plus Taiwan, Japan, Korea, Switzerland) = 60 economies per source; the EU as 1 economy makes the arithmetic work only if EU/Taiwan/Japan/Korea/Switzerland are 5 of the 60. Lists differ slightly between sources (one source puts Sri Lanka in both tiers) - treat as SECONDARY.",
      "label": "SECONDARY (Great Lakes Customs Law summary of the Federal Register notice 91 FR 47318 of 2026-07-28; USTR fact sheet confirms 10%/12.5% tiers and '60 economies' but not the names)",
      "exemptions": "USMCA-qualifying Canada/Mexico goods; Section 232 goods; CAFTA-DR textiles/apparel entering free; civil aircraft, pharma, informational materials, donations, accompanied baggage; annex-listed goods (shortage items); some country-specific product exemptions (unlisted). Annexes amended 2026-07-31. Bangladesh/Cambodia/Indonesia/Malaysia textile TRQs announced but not set up, so 10% applies."
    },
    "china": {
      "stack": "MFN + Section 301 list rate + 12.5% forced-labor 301 (example in source: 3% MFN + 25% List 3 + 12.5% = 40.5%)",
      "section_301_lists_label": "SECONDARY (ecovadis, STR Trade)",
      "list_1": {"rate": 0.25, "what": "industrial machinery, autos parts, electronics components, aerospace (July 2018, $34bn)"},
      "list_2": {"rate": 0.25, "what": "semiconductors, plastics, chemicals, motorcycles, railway parts (Aug 2018, $16bn)"},
      "list_3": {"rate": 0.25, "what": "bulk of consumer-adjacent goods: furniture, lighting, bags/luggage, tools, many home goods, hardware, auto parts, seafood, vacuums, sports equipment parts, handbags (Sept 2018, ~$200bn, raised 10% to 25% in 2019)"},
      "list_4a": {"rate": 0.075, "what": "much consumer finished goods: apparel, footwear, textiles, many toys/sporting goods, small appliances, many electronics, kitchenware (Sept 2019, cut from 15% to 7.5% in Feb 2020)"},
      "list_4b": "never took effect",
      "special_2026": "permanent magnets and natural graphite 25% and rubber medical gloves 100% from 2026-01-01 (not consumer-relevant)",
      "exclusions": "178 product exclusions were extended through 2026-11-10; current status after that date NOT verified (ESTIMATE: check USTR)",
      "note_on_toys_apparel": "Rule of thumb for a calculator: tariff = MFN + (25% if HTS is on List 1-3 else 7.5% if List 4A else 0) + 12.5%. The List assignment must be looked up per 8/10-digit HTS (hts.usitc.gov, Chapter 99 9903.88.xx). ESTIMATE: ~85-90% of consumer goods HTS from China sit on List 3 or 4A.",
      "typical_totals": "List 4A goods ~ MFN + 7.5 + 12.5 = MFN + 20%; List 3 goods ~ MFN + 37.5%"
    },
    "others_extra_tariff_over_MFN": {
      "Vietnam": {"extra": 0.125, "source": "forced-labor 301 12.5% tier", "excess_capacity_301": "pending (no rate)"},
      "India": {"extra": 0.10},
      "Nepal": {"extra": 0.0, "label": "ESTIMATE: not in the 60-economy list in the one list read, so MFN only. Nepal is also a small exporter (no LDC-GSP for apparel; US GSP expired 2020-12). Verify with the Federal Register annex."},
      "Pakistan": {"extra": 0.10},
      "Turkiye": {"extra": 0.125},
      "Bangladesh": {"extra": 0.10, "note": "apparel TRQ mechanism announced but not yet set up"},
      "Mexico": {"extra": 0.10, "note": "0 if USMCA-qualifying"},
      "Indonesia": {"extra": 0.10},
      "Thailand": {"extra": 0.125},
      "Taiwan": {"extra": "top-up so that MFN + 301 = 10%; 0 if MFN >= 10%"},
      "note": "Rates for these countries may have separate Agreements on Reciprocal Trade carve-outs; 10 partners agreed forced-labor import bans (names not published on the fact sheet). MFN for most consumer goods: 0-7% non-textile, apparel 10-32%."
    }
  },

  "entry_costs": {
    "mpf": {
      "label": "SECONDARY (Livingston, Expeditors read via fetch; FY2027 effective 2026-10-01)",
      "ad_valorem_rate": 0.003464,
      "formal_min_FY2027": 34.58, "formal_max_FY2027": 670.86,
      "formal_min_FY2026": 33.58, "formal_max_FY2026": 651.50,
      "informal_automated_FY2027": 2.77, "informal_manual_FY2027": 8.30,
      "note": "informal entry = value <= $2,500 (MPF flat); above $2,500 = formal entry, 0.3464% subject to min/max. Also harbor maintenance fee 0.125% on ocean only (not air)."
    },
    "broker_fee": {"label": "ESTIMATE", "informal_entry_usd": "35-100", "formal_entry_usd": "100-250 per entry plus 10-20 USD per extra HTS line", "single_entry_bond_usd": "50-100 (continuous bond ~ 400-600/yr)", "isf_not_needed_for_air": true, "other": "express carriers (DHL/FedEx/UPS) charge a disbursement/duty advance fee ~ 2-3% (min ~ 15-30)"},
    "note_de_minimis": "ESTIMATE/from memory: the Section 321 $800 de minimis for commercial goods was suspended globally in 2025, so every small shipment pays duties + MPF."
  },

  "freight_per_kg": {
    "label": "ESTIMATE: no per-kg lane quotes were published in the sources found. Signals (SECONDARY, TAC/Baltic index): Baltic Air Freight Index global -1.1% w/w in week to 2026-11-02 but +22.8% y/y; Shanghai-outbound index +8.7% w/w to 2026-11-13, led by North America, and -4.7% y/y. Forwarder (not integrator) airport-to-airport rates, USD per chargeable kg, 20-200 kg consolidation, before duties, in Q4 peak.",
    "China_to_US": {"20_50kg": "6.0-9.0", "50_100kg": "5.0-7.5", "100_200kg": "4.5-6.5", "express_integrator_door_to_door": "9-14"},
    "India_to_US": {"20_50kg": "6.5-10.0", "50_100kg": "5.5-8.5", "100_200kg": "5.0-7.5", "express_integrator_door_to_door": "9-15"},
    "Vietnam_to_US": {"20_50kg": "6.5-9.5", "50_100kg": "5.5-8.0", "100_200kg": "5.0-7.0", "express_integrator_door_to_door": "9-14"},
    "advice": "get 2-3 forwarder quotes; use the high end for the calculator in Nov-Jan, subtract ~15-25% in Feb-Sep. Chargeable weight = max(actual, L x W x H cm / 6000)."
  }
}
```

## Sources (URL per table; label)

1. FBA fulfillment non-apparel and apparel 2026 and 2027, size tiers, dim weight (139), low-price FBA rule, peak 2026, bulky/oversize, handling fees, storage 2026/2027, low-inventory fee, inbound placement, returns processing, 3.5% surcharge: https://www.goatconsulting.com/amazon-fulfillment/amazon-fba-fee-changes-for-2027 (SECONDARY mirror of Amazon's "2027 US FBA fulfillment fee changes"; official page not readable). Cross-check: https://amzprep.com/amazon-fba-fees/ , https://novadata.io/resources/news/amazon-2027-fba-fee-changes-us , https://ppc.land/amazon-sellers-face-average-0-19-fba-fee-rise-from-january-15-2027/ (announcement 2026-11-05; average +$0.19/unit), https://sellingpartners.aboutamazon.com/update-to-u-s-referral-and-fulfillment-by-amazon-fees-for-2026 (official 2026 announcement, not fully read).
2. Referral fees: https://eightx.co/blog/average-amazon-referral-fee-by-category (SECONDARY; cites Seller Central schedule). Official: https://sellercentral.amazon.com/gp/help/external/200336920 (login-gated).
3. Forced-labor Section 301 (60 economies, tiers, stacking, exemptions): https://greatlakescustomslaw.com/section-301-forced-labor-tariff-rates-by-country-2026/ (SECONDARY); USTR fact sheet (tiers 10%/12.5%, 60 economies, no names): https://ustr.gov/about/policy-offices/press-office/fact-sheets/2026/july/fact-sheet-ustr-section-301-action-response-failure-60-economies-ban-imports-produced-forced-labor (VERIFIED for structure); Federal Register notice 2026-15181 (not readable here): https://www.federalregister.gov/documents/2026/07/28/2026-15181/notice-of-actions-in-section-301-investigations-of-acts-policies-and-practices-of-various-economies ; also https://www.ghy.com/trade-compliance/ustr-section-301-forced-labor-60-economies/ , https://tariffsentinel.com/changes/section-301-forced-labor-60-economies-2026 (not read).
4. China Lists 1-4A: https://ecovadis.com/blog/section-301-china-tariffs/ and https://www.icontainers.com/trump-tariff-tracker-us-trade-policy/ (SECONDARY); CRS overview https://www.everycrsreport.com/reports/IF12990.html .
5. MPF FY2027: https://www.livingstonintl.com/cbp-to-increase-user-fees-for-fiscal-year-2027-effective-october-1-2026/ (SECONDARY, read); FY2026: https://info.expeditors.com/newsflash/cbp-announces-fee-changes-for-fiscal-year-2026 (SECONDARY, read).
6. Air freight direction: https://www.stattimes.com/air-cargo/global-air-freight-rates-ease-11-as-peak-season-demand-remains-strong-1361201 and https://aircargoweek.com/?p=115679 (SECONDARY index moves only). Per-kg ranges and broker fees: ESTIMATE.

## Gaps and cautions
- Nothing here is VERIFIED against Seller Central; FBA numbers are a mirror table. Re-check before shipping the calculator.
- 2026 bulky dimension limits, apparel peak rates, apparel returns fee, Musical Instruments / Arts & Crafts referral rows, Nepal tariff status, jewelry tier mechanics (marginal vs whole) are ESTIMATE.
- Per-HTS List 1-3 vs 4A assignment and the China exclusion status after 2026-11-10 need a lookup per product.
