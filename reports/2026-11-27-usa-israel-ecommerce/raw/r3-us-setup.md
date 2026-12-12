# Selling to US consumers from a Georgian LLC: setup and costs (research, 2026-11-27)

Research only, not legal or tax advice. Most fee data comes from vendor blogs; items marked [UNVERIFIED] were not confirmed on an official page. Everything in sections 1, 3, 5 needs a US cross-border CPA before money moves.

## Bottom line
- A Georgian company cannot get Stripe, Shopify Payments or (reliably) PayPal-receiving in its own name. A US LLC (Wyoming or New Mexico cheapest) is the practical route: it unlocks Stripe, Shopify Payments, Walmart, TikTok Shop, and a US bank/Wise account.
- Realistic year-1 cost of the US wrapper: about USD 500-1,500; recurring about USD 400-1,400/yr depending on whether a CPA files Form 5472.
- Biggest unsettled question is US income tax: whether dropshipping from US suppliers makes the LLC "engaged in a US trade or business" (ECI). Get a CPA opinion before launch.

## 1. Legal entity
- A Georgian company can technically sell to US customers directly, but it cannot open the US payment stack (see 2). Marketplaces that accept Georgia (Etsy via Payoneer, Amazon per third-party lists) are the only direct routes.
- Non-resident owners can form a US LLC with no US presence. Wyoming (USD 100 filing, USD 60/yr annual report), New Mexico (USD 50, no annual report), Delaware (USD 110, USD 400/yr franchise tax from 2026 per one source; USD 300 before).
- Registered agent USD 100-299/yr. EIN is free from the IRS but takes 1-8 weeks by fax/mail for a foreign owner with no SSN; services charge USD 50-200.
- Owner of the LLC: if the Georgian LLC is the member, the US LLC is a disregarded entity of a foreign corporation (1120-F territory if ECI). If Anri/Shota own it personally, owner is a nonresident alien. Choice affects tax; ask a CPA. [UNVERIFIED]
- Form 5472 + pro forma 1120 is due every year even with zero revenue; penalty USD 25,000 per missed form. Prep USD 300-1,200/yr (specialist flat-fee filers about 300-550).
- BOI (FinCEN): FinCEN final rule of 11 Aug 2026 (effective 14 Aug 2026) permanently exempts US-formed companies and US persons. A US-formed LLC with foreign owners files no BOI report. Source is law-firm summaries, not Federal Register text.
- Services: Stripe Atlas USD 500 (Delaware, first-year registered agent included, then USD 100/yr; EIN for no-SSN founders takes several weeks; Delaware tax extra; Georgia not named but "founders anywhere"). doola Starter USD 297/yr plus state fee (bundled agent + address; Tax+Compliance USD 1,999/yr). Firstbase Start USD 399 list (a USD 99 promo was seen) plus agent USD 299/yr; Delaware/Wyoming only.

## 2. Payments
- Stripe: official global page (stripe.com/global, fetched today) lists 51 countries; Georgia is NOT listed. Needs a US LLC (Atlas or self-formed) to use Stripe.
- Shopify Payments: official list of 41 countries; Georgia NOT listed. Eligibility is by business location; a US LLC counts as a US business. Whether a foreign-owned US LLC passes KYC is not stated on the page [UNVERIFIED].
- PayPal: community sources say Georgian accounts can send but not receive [UNVERIFIED, not from PayPal's own page]. A US LLC PayPal Business account is the workaround.
- Banks for the US LLC (non-resident, remote):
  - Mercury: US LLC + EIN + passport; no SSN. Tightened in 2025-26: registered-agent address no longer accepted as business address; brand-new LLCs with no revenue have been rejected. USD 0/month.
  - Relay: strictest; some non-residents asked for SSN; no registered-agent address. USD 0-120/month.
  - Wise Business: easiest; does not require US entity or address; not a bank (EMI). USD 0/month, per-transfer fees, USD 31 one-time for receiving details.
  - Typical combo: Wise first (works with Georgian-owned LLC), then Mercury. No Georgia-specific bar found, but also no official confirmation [UNVERIFIED].
  - Georgian owners and OFAC/KYC: expect enhanced questions; not verified.

## 3. Sales tax
- Marketplace facilitator laws: 45 states + DC require platforms to collect (the 5 states without statewide sales tax have none). Amazon and Etsy collect in all of them; TikTok Shop collects where facilitator laws apply; Walmart not confirmed [UNVERIFIED]. Sellers on marketplaces generally file nothing for those sales, but inventory in a marketplace warehouse (FBA) can create nexus.
- Own Shopify store: seller is responsible. Economic nexus is state-by-state; most common test is USD 100,000 or 200 transactions; New York is USD 500,000 AND 100 transactions; some states dropped the transaction test (Illinois changed 1 Jan 2026). Shopify Tax/TaxJar/Avalara needed. Register in each state once crossed.
- Dropshipping with US suppliers: to avoid being charged sales tax on wholesale, you give the supplier a resale certificate; many states require you to hold a sales-tax permit in the destination state first. Multistate (MTC) / Streamlined certificates are accepted by many states, but an out-of-state seller must usually be registered somewhere; a US LLC with an EIN registers for a permit state-by-state. Some small suppliers refuse certificates and charge tax anyway. Whether a foreign-owned US LLC can use the multistate form was not found [UNVERIFIED].
- Practical start: sell on marketplaces first (no filing), register states only when the Shopify store nears thresholds.

## 4. Marketplaces
- Amazon US: Georgia appears on third-party lists (doola, Viral Launch) and Georgia tax numbers are accepted per an Amazon tax-registration page; the official "countries accepted" page could not be fetched [UNVERIFIED, check in Seller Central]. Needs business docs, bank account that can receive USD, credit card, ID. Professional plan USD 39.99/mo [UNVERIFIED].
- TikTok Shop US: local sellers need a US entity and US address; cross-border track lists a USD 1,500 deposit (one source), company >= 60 days old. A US LLC with foreign beneficial owner can apply but is reviewed carefully; an older rule requiring 51% US ownership was reported in 2024 [UNVERIFIED]. Check TikTok Seller Center.
- Walmart Marketplace: invite-style application; US EIN/W-9 or W-8 path depending on entity; payouts via US bank or Payoneer/PingPong. Official page not retrieved [UNVERIFIED]. A US LLC is the safe route.
- Etsy: Georgia is on Etsy's official Payoneer list, so a Georgian seller can open a shop directly (Payoneer withdrawal fees up to ~3%). Etsy is for handmade/vintage/craft-supply; reselling dropshipped goods violates its rules (known policy; POD with disclosed production partner is allowed). US LLC alternative gives a US bank payout.
- eBay: needs business verification, payout bank/Payoneer; Georgia eligibility not found [UNVERIFIED].

## 5. Income tax
- US, foreign-owned LLC with no US trade or business: no US income tax; still Form 5472 + pro forma 1120 yearly. Georgia has no income tax treaty with the US (from memory, [UNVERIFIED]).
- ECI risk: sources conflict. Selling goods that ship from US suppliers to US buyers, via an LLC that has a US warehouse, employees or dependent agents, is likely "engaged in US trade or business" (full 1120 or 1120-F plus state taxes). Pure dropshipping with no US presence is argued by some to avoid it, but US-sourced inventory sales and the LLC's own activity make this uncertain. Treat as ECI until a CPA says otherwise. Budget a full 1120 + state returns: roughly USD 1,500-3,000+/yr [UNVERIFIED estimate]. US federal rate 21% if the owner is a corporation.
- Georgia side: Estonian model, 15% profit tax only on distributed profit (5% dividend withholding for individuals, per a 2023 source). Small business status (1% up to GEL 500,000) is for individual entrepreneurs, not LLCs. Whether US-source LLC profit is taxed in Georgia, and treatment of the foreign-income exemption, need a Georgian accountant [UNVERIFIED].

## Cost table (USD, indicative)
| Item | One-time | Yearly | Source |
|---|---|---|---|
| Wyoming LLC state | 100 | 60 | https://www.globalsolo.global/data/llc-costs-by-state |
| New Mexico LLC state | 50 | 0 | https://www.globalsolo.global/data/llc-costs-by-state |
| Delaware LLC state | 110 | 400 | https://www.globalsolo.global/data/llc-costs-by-state |
| Registered agent | 0 | 100-299 | https://doola.com/blog/how-much-does-it-cost-to-start-an-llc |
| EIN (self) / via service | 0 / 50-200 | 0 | same |
| Form 5472 + pro forma 1120 prep | 0 | 300-1,200 | https://www.globalsolo.global/data/llc-costs-by-state |
| Form 5472 penalty if missed | 25,000 per form | n/a | https://www.taxesforexpats.com/articles/foreign-business/foreign-owned-single-member-llc.html |
| Stripe Atlas (Delaware) | 500 | 100 agent + 400 DE tax | https://stripe.com/atlas |
| doola Starter | 0 + state fee | 297 | https://doola.com/blog/how-much-does-it-cost-to-start-an-llc |
| doola Tax+Compliance | 0 | 1,999 | same |
| Firstbase Start + Agent | 399 (promo 99) | 299 | https://www.rho.co/blog/firstbase-pricing |
| Mercury / Wise Business / Relay | 0 / 0 / 0 | 0 / 0 / 0-1,440 | https://www.globalsolo.global/blog/mercury-vs-wise-vs-relay-best-bank-2026 |
| Wise USD receiving details | 31 | 0 | same |
| TikTok Shop cross-border deposit | 1,500 | refundable? | https://www.mds.co/blog/tiktok-shop-seller-requirements [UNVERIFIED] |
| Sales tax software (Shopify Tax/TaxJar) | 0 | 0-~600+ | not researched [UNVERIFIED] |
| Full US income tax return (if ECI) | 0 | ~1,500-3,000+ | estimate [UNVERIFIED] |

Cheapest plausible setup: New Mexico or Wyoming LLC self-formed via a cheap agent (about USD 200-450 year 1), plus 5472 filing (about 300-550) = roughly USD 500-1,000/yr, before any ECI return and sales-tax compliance.

## Official sources checked
- Stripe availability: https://stripe.com/global (Georgia absent)
- Shopify Payments countries: https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries (Georgia absent)
- Etsy Payments countries: https://help.etsy.com/hc/articles/115015710408 (Georgia via Payoneer)
- BOI final rule: https://kpmg.com/us/en/articles/2026/cta-beneficial-ownership-info-boi-reporting-fincen-final-rule.html
- Georgian tax: https://taxsummaries.pwc.com/georgia/corporate/taxes-on-corporate-income ; https://ge.andersen.com/small-business-status-georgia-1-tax/
- Marketplace facilitator: https://trykintsugi.com/blog/marketplace-facilitator-laws-by-state.md
- Dropship sales tax: https://www.avalara.com/us/en/blog/what-is-a-drop-shipper-and-how-does-drop-shipping-affect-sales-tax.html
