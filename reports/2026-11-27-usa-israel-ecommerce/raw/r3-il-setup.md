# Israel local-stock online store: setup research (2026-11-27)

Research only, not legal or tax advice. Everything marked [UNVERIFIED] came from one weak source, a vendor page, or a search summary I could not confirm. Items marked [ACCOUNTANT] need an Israeli accountant/lawyer. gov.il pages returned 403 to automated fetch, so the official Tax Authority text was only seen via search snippets. No Konimbo/Cheetah/HFD/Tranzila/Cardcom pricing pages were reachable, so those prices are missing.

## 1. Legal and tax

| Question | Finding | Source | Status |
|---|---|---|---|
| Does a foreign company need a VAT file in Israel? | Tax Authority "Form 22" is the application to open a VAT file for a foreign trader; a non-resident must appoint an Israeli representative (individual resident in Israel or an Israeli-registered company). Service itself is free. | https://www.gov.il/en/service/vat22 (via search snippet; page 403) | Partly verified [ACCOUNTANT] |
| Representative detail | Representative must be an Israeli-resident individual or Israeli company; notice within 30 days of starting activity. | https://www.lookuptax.com/docs/country/israel | [UNVERIFIED] secondary |
| Foreign online sellers to consumers | Sources conflict. US trade.gov: foreign companies must collect VAT if they have an online presence targeting Israeli consumers. Lookuptax: no regime forces remote sellers to register. | https://www.trade.gov/knowledge-product/israel-ecommerce ; https://www.lookuptax.com/docs/country/israel | Conflict [ACCOUNTANT] |
| Proposed digital-store rule | Herzog Fox proposal: foreign online-store operators selling digital services to Israeli individuals must register for VAT without a Section 60 representative. Digital services only; enactment not confirmed. | https://herzoglaw.co.il/en/?p=30530 | [UNVERIFIED] |
| Practical reading | Goods held in Israel and sold from Israeli stock are a local supply in Israel, so a VAT file (licensed dealer) is almost certainly needed. Cleanest route is an Israeli Ltd, which also needs Israeli bank/payment accounts. My inference, not a source claim. | n/a | [ACCOUNTANT] |
| VAT rate | 18% (trade.gov page still says 17%, outdated). Imports above $75 pay 18% on full value (see 4). | https://www.ynetnews.com/business/article/b1excwnxmg | Verified via Ynet |
| Exempt dealer (osek patur) ceiling 2026 | NIS 122,833 turnover; exempt dealers do not charge VAT, report once a year. Above it: licensed dealer (osek murshe), reports monthly or bi-monthly. | https://www.greeninvoice.co.il/magazine/פתיחת-תיק-מעמ/ | Verified (osek patur is for individuals; a Ltd is not normally exempt: [ACCOUNTANT]) |
| Company (Ltd) registration fee | Corporations Authority 2026 fee schedule exists but I could not read the figure. | https://www.gov.il/BlobFolder/reports/companies-fee-rates-2020/he/companies-fee-rates-2025.pdf | Missing |
| Accountant fees | Double-entry bookkeeping for a small-medium Ltd: NIS 1,200-4,000/month incl. VAT; licensed dealer (sole trader) NIS 600-1,200/month incl. VAT. Undated. | https://www.midrag.co.il/Content/Price/22913 | [UNVERIFIED] undated |
| Foreign company registration alternative | Gov.il has a service "registration of foreign company" (branch route). Details not read. | https://www.gov.il/he/service/application-registration-foreign-company | Not read |

### Consumer Protection Law (distance sales)

| Rule | Finding | Source | Status |
|---|---|---|---|
| Cancellation | 14 days from receipt of goods or of the transaction-details document, whichever is later; fee up to 5% or NIS 100 (lower) may be kept. Covers online and social/WhatsApp shops. Sections 14c-14i. | https://skills.sh/skills-il/security-compliance/israeli-ecommerce-compliance ; https://mondaq.com/consumer-law/626544/consumer-protection-law-prescribes-a-general-arrangement-for-canceling-transactions | Secondary sources |
| Extended window | Customers 65+, disabled, new immigrants: 4 months (from one source). | https://resources.kirby.com/knowledge/cancelation-policy-israel | [UNVERIFIED] |
| Statute text | Official law on WIPO Lex. | https://www.wipo.int/wipolex/en/text/128083 | Not read |
| Hebrew terms, price incl. VAT, product regulation (cosmetics, electrical, toys, food) | No authoritative source found. Consumer prices in Israel are quoted incl. VAT by practice; product categories have separate regimes (Ministry of Health, Standards Institute). | skills.sh page above | [UNVERIFIED] [ACCOUNTANT]/lawyer |

## 2. Payments

| Provider | Finding | Source | Status |
|---|---|---|---|
| Shopify Payments | Not available in Israel; Shopify staff said no news on launch. Israel-based stores use third-party gateways. | https://community.shopify.com/t/is-shopify-payments-available-in-israel/287393 | Community posts, dated |
| Tranzila | Shopify app, supports Bit. Its own LLMs file says it is not recommended for non-Israeli businesses; Israeli clearing needs a Supplier ID (merchant number). | https://apps.shopify.com/tranzila-payment-app ; https://www.tranzila.com/llms.txt | Verified (site text) |
| PayPlus | Shopify one-click clearing, Bit, Apple/Google Pay, "50+ credit methods", tax-authority-compliant invoicing. Foreign-owner eligibility and fees not stated; open-account phone 03-9444788. | https://payplus.co.il/en/shopify-guide | Fees missing |
| Grow (Meshulam) | Per-transaction fees, no fixed monthly fee; ~1.4% quoted for small volume on one reseller plan; tourist cards 3.5%. Own price list at grow.business/fees (not opened). | https://www.greeninvoice.co.il/market/clearing/meshulam ; https://intercom.help/jgive-support/en/articles/11931888 | [UNVERIFIED] |
| Cardcom | Rates given on inquiry; dispute fee NIS 19.90 + VAT, credit op fee NIS 7.90 + VAT (one article). | https://quasa.io/he/media/payplus-av-cardcom-htst-hmkhyr-qvbt-yvtr-mhmlh-hmpvrsmt | [UNVERIFIED] |
| Foreign-owned company eligibility | Not documented anywhere I found. Expect KYC on UBOs >=25% and Israeli Ltd certificate (Airwallex Israel checklist used as proxy). Must ask each provider in writing. | https://help.airwallex.com/hc/en-gb/articles/14927547013775 | Inference |
| Installments (tashlumim), Bit | Supported via Israeli gateways (Tranzila, PayPlus list Bit); installment terms depend on acquirer, not checked. | sources above | Partly |

## 3. Suppliers, fulfilment, couriers

| Item | Finding | Source | Status |
|---|---|---|---|
| Israeli dropship platforms | DropShipISR (WooCommerce), DropNinja (affiliate system, Israeli manufacturers, site >2 yrs old), Homie IL (home goods, ~800 SKU, 24h processing, Shopify), PetDrop Israel (~400 pet SKUs), Silver Israel (silver jewelry wholesale), Fashion Israel Wholesale, Trendsi Israel branch. | https://aviv-malka.com/israeli-dropshipping-suppliers-list/ ; https://dropshipisr.com/ ; https://www.dropninja.co.il/ ; https://silverisrael.co.il/ | [UNVERIFIED] marketing blogs; verify each exists |
| Directories | b2b.co.il, kankanim.co.il; wholesale markets Rehovot and Ramat Gan (apparel). | https://aviv-malka.com/local-dropshipping-israel-suppliers/ | Secondary |
| Margins/delivery | Local suppliers' margins 20-40% lower than AliExpress; example cost NIS 28, sells NIS 89; delivery 2-5 business days vs 15-35 from China; some suppliers require a monthly minimum. | same | [UNVERIFIED] one blog |
| Local print-on-demand | No Israeli POD supplier found. Only global (Printful etc.). Needs Hebrew search for local print shops (e.g. "ספק הדפסה לפי דרישה ישראלי"). | https://www.shopify.com/il-he/print-on-demand | Gap |
| 3PL/fulfilment | ShipBob has no Israeli warehouse (ships from abroad). Local logistics: Nisko, Rav-Dim, Mapal named, no prices. Pallet/pick prices not found. | https://www.shipbob.com/shipbob-locations/middle-east/israel/ ; https://www.d.co.il/Article6424 | Prices missing |
| Couriers | No published Cheetah/HFD rates found. One undated article: Israel Post NIS 100 one-off parcel vs NIS 19 at 1,000/month. | https://www.d.co.il/Article6528/ | [UNVERIFIED] |

## 4. Market

| Fact | Source | Status |
|---|---|---|
| June 2026: AliExpress+Temu+Shein ~75% of Israeli online orders, Amazon ~6%; KSP top local site with 18% of orders across top 20 local sites; top local: KSP, SuperPharm, Shufersal | https://en.globes.co.il/en/article-1001553175 | Verified (Globes, 2026-08-23) |
| AliExpress logistics arm Parcel Home: ~45 pickup points April 2026, local warehouses cut delivery to 7-10 days | same | Verified |
| Azrieli, Melisron, Shufersal marketplaces closed Dec 2023 (Azrieli loss ~NIS 300m) | same | Verified |
| Market size: Statista 2025 e-commerce revenue ~USD 7.7bn (an expectation); trade.gov: >USD 10bn by 2027; online fashion >USD 1bn in 2024 | https://statista.com/statistics/1325283/ecommerce-market-revenue-israel ; https://www.trade.gov/knowledge-product/israel-ecommerce | [UNVERIFIED] estimates; no CBS/Bank of Israel figure found |
| Categories: electronics, tourism, food, fashion; free delivery a major driver | trade.gov page above | Verified |
| Seasonal peaks: Black Friday, Cyber Monday, 11.11, ShoppingIL (early Nov), Jewish holidays (Sept/Rosh Hashanah, April/Passover; gift holidays incl. Sukkot, Hanukkah) | https://www.trade.gov/knowledge-product/israel-ecommerce ; https://www.jpost.com/israel-news/with-shoppingil-and-singles-day-israelis-prepare-to-buy-online-684364 | Partly; no order-volume data for holidays |
| VAT-free import limit: Smotrich raised $75 to $130 (Feb 2026); Knesset cancelled, back to $75; above $75 pays 18% on full value. Ynet date unclear (Dec 2025 vs Jul 2026). Retailers lobbied for it as protecting local commerce. | https://www.ynetnews.com/business/article/b1excwnxmg ; https://www.vatupdate.com/2025/12/22/israel-doubles-vat-free-limit-on-online-imports-to-150-sparking-retailer-backlash/ | Conflicting; confirm current limit |
| Local-win niches (urgent gifts, holiday, bulky, kosher, Judaica, baby, pets, home), successful small Shopify/Wix stores | Not found with sources in this pass | Gap; only supplier-blog hint that home, baby, apparel, sports, tech accessories suit local supply |

## 5. Platforms and marketplaces

| Item | Finding | Source | Status |
|---|---|---|---|
| Shopify | No Shopify Payments in Israel; Hebrew Shopify site exists; gateways via apps (Tranzila, PayPlus). | https://apps.shopify.com/tranzila-payment-app | Verified |
| Wix | Native Israeli provider connections: PayPlus, Grow/Meshulam, Meshulam. Wix dropshipping apps (Spocket, Modalyst) are global. | https://support.wix.com/en/article/connecting-payplus-as-a-payment-provider ; https://support.wix.com/en/article/connecting-grow-by-meshulam-as-a-payment-provider | Verified |
| Konimbo | Israeli builder; has Priority ERP connector. Pricing/features not found. | https://market.priority-software.com/p/110-priority-konimbo-plugin/ | Gap |
| Zap marketplace | Mirakl-based; sellers upload via file/API, operator approval; "buy directly in Zap" since May 2023; fees/eligibility not stated, "joining as a store" page not read. | https://www.zap.co.il/faq.aspx?faqid=8 ; https://www.zap.co.il/joinzap.aspx | Partly |
| KSP, Shufersal | KSP is a retailer (blocks Zap price feeds); no third-party seller program found. Shufersal marketplace closed 2023. | https://en.globes.co.il/en/article-1001553175 | Verified closure |
| Amazon | No Israeli fulfilment centre; local Delivery programme for Israeli sellers since 2019; weak start; 6% share. | https://en.globes.co.il/en/article-1001553175 | Verified |

## Open questions to close
1. Israeli accountant: Ltd vs foreign-company branch vs Form 22 + representative; real VAT-dealer obligations for a Georgian LLC selling from Israeli stock; cost quote.
2. Written answers from Cardcom, PayPlus, Grow, Tranzila on foreign ownership, fees, installments, Bit.
3. Quotes: Cheetah, HFD, Israel Post business, 3PL (Nisko, Rav-Dim, Mapal or small-seller fulfilment).
4. Existing supplier checks; local POD shops; Konimbo pricing; Hebrew RTL quality per platform.
5. Local-delivery niche evidence and small-store examples (Hebrew search of Israeli e-commerce press).
