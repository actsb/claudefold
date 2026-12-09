# Research brief, agent 3 (prices and channels): power banks, recalls and airline limits

Date of research: Dec 9, 2026. About 50 web searches plus page fetches.
Rules followed: no Amazon prices, ratings, review counts or price history are recorded here. ASINs come only from Amazon search-result URLs (pages not opened).

How the prices were gathered:
- **Fetched (Dec 9, 2026)**: the page itself was loaded today: anker.com product pages, belkin.com, target.com, verizon.com, and the Shopify product feeds (`/products/<handle>.js`) of iniushop.com, baseus.com and us.ugreen.com.
- **Snippet (Dec 9, 2026)**: Best Buy (HTTP 503), Walmart (bot wall), Costco (HTTP 429) and B&H (403) would not load. Their prices come from search-result snippets seen on Dec 9, 2026. Those snippets carry no capture date, so the post should say "seen in search results Dec 9, 2026" or call the price UNVERIFIED.
- **Wh**: the maker's figure is used where one is published. Otherwise the figure is marked "est." (mAh × 3.6–3.7 V nominal ÷ 1000).

---

## IMPORTANT recall findings (read first)

1. **Anker Zolo 20K (A1689) should NOT be a pick.** The model number A1689 ("Anker Zolo Power Bank 20K, 30W, built-in USB-C cable") is one of the five models in CPSC recall **25-466, Sep 18, 2025** (A1647, A1652, A1257, A1681, A1689; about 481,000 units; sold Aug 2023 to Jun 2025 at Best Buy, Target, Walmart and online for $30–$50; remedy: refund or Anker gift card). Source: https://www.cpsc.gov/Recalls/2025/Anker-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Manufactured-by-Anker-Innovations-1 . Only some serial numbers are affected, and Anker checks them at https://anker.com/rc2506 . A buyer cannot check the serial before buying. Best Buy still lists the "Zolo Power Bank 2025 Upgraded Version 20000mAh 30W" under Model A1689, and the 45W dual-cable "2025 Upgraded" version under A1681, which is also on the recall list. **Recommendation: drop the Zolo 20K and use the UGREEN Nexode 20,000 mAh (35524) as the 20K pick.**
2. **Our recall page has a gap.** `brand/pages/recall-check.html` lists the June 12, 2025 Anker A1263 recall but **not** the Sep 18, 2025 Anker recall 25-466 (a grep finds no A1681, A1689, Zolo or 481,000). Add it before the post links to the page.
3. **Anker MagGo naming trap.** The recalled **A1652** is "MagGo Power Bank (10K)" with 7.5W wireless charging. The pick is **A1654** ("MagGo Power Bank (10K)", Qi2 15W, with a smart display and a foldable stand), which is not recalled. Both carry the same retail name, so the post must give the model number. Costco Australia sells both (A1652H11 and A1654H11). Costco US once sold an "Anker 10,000 mAh Power Bank with Kickstand 2-pack" with 7.5W magnetic charging; its model number was not visible (UNVERIFIED), so the post should not mention it.

Other recall facts checked on cpsc.gov:
- **Anker A1263** PowerCore 10000: recall 25-338, Jun 12, 2025, about 1,158,000 units; made Jan 2016 to Oct 2019; serial-based. Source: cpsc.gov "More than One Million Anker Power Banks Recalled".
- **Belkin**:
  - Recall 26-090, Nov 13, 2025: BPB002 (serials starting "35S"), PB0003 (all serials) and the MMA008 stand. About 83,500 US units, sold Aug 2020 to Aug 2025 at Best Buy, Target, Walmart, belkin.com, Amazon and TikTok for $29–$180.
  - Separate recall 25-061, Dec 5, 2024: BPD005 (BoostCharge Pro Apple Watch charger + 10K power bank), all units, refund.
  - **BPD008 is in neither recall.**
- **INIU BI-B41**: recall 26-135, Dec 5, 2025. About 210,000 units; serials 000G21, 000H21, 000I21 and 000L21; sold only on Amazon Aug 2021 to Apr 2022 for about $18. **P50 is not affected.**
- **Baseus**:
  - BS-30KP365 (65W 30,000 mAh): recall 25-248, May 1, 2025. About 55,380 units; serials ending 0–9 or "D"; replacements end in "A"; sold Apr 2020 to Apr 2025.
  - Earlier recall Jun 27, 2024: PPCXM06 and PPCXW06 (6,000 mAh magnetic), about 132,000 units, refund. PPCXM06A is excluded.
  - **PicoGo AM61 (SKU E0028V00) is in neither recall.**
- **UGREEN**: no CPSC recall found (searched Dec 9, 2026).
- **2026 power-bank recalls** (all from our recall-check page, which uses the CPSC data):

| Brand | Recall date | Units | Where and when sold |
|---|---|---|---|
| HAIARA | Oct 29, 2026 | about 11,000 | Amazon, May 2025 to Sep 2026 |
| NEWDERY | Sep 24, 2026 | about 21,380 | Amazon, Oct 2023 to Nov 2024 |
| XO Poppy Power Trip magnetic | TJX/Marshalls recall (date on our page) | | TJX/Marshalls, Apr 2025 to Mar 2026 |
| Ororo PD10K-PRO battery packs | | | ororowear.com and Amazon, Sep to Oct 2026 |
| VEEKTOMX mini | | | Amazon, Jan to Sep 2024 |
| Super Off-Road 12,000 mAh solar | | | promotional giveaway, 2019–2023 |

**None of the recommended exact models (A1259, A1654, P50, BPD008, AM61, UGREEN 35524) is under an open CPSC recall as of Dec 9, 2026.**

---

## 1. Anker Nano Power Bank (30W, Built-In USB-C Cable): model A1259 (A1259H11 / A1259H11-1 on retail SKUs)

- **Capacity:** 10,000 mAh. Anker does not publish a Wh figure on the product or spec page; **est. 36 Wh** (3.6 V). UNVERIFIED.
- **Ports and size:** 30W in and out on a single port, 24W total. 1 USB-C, 1 USB-A and the built-in cable; 215 g (service.anker.com spec page).

| Store | Price | Source / date |
|---|---|---|
| Anker (anker.com) | $49.99 | fetched Dec 9, 2026; no sale shown, 10+ bulk $36.46 |
| Best Buy (A1259H11-1, Black) | $35.99 (comp. value $49.99); another snapshot $49.99 | snippet Dec 9, 2026 |
| Best Buy (other SKUs) | $24.99–$37.99 | snippets, undated (Black Friday banner on one) |
| Walmart (ip/5274782036) | $43.49 and $49.99 (two listings) | snippet Dec 9, 2026 |
| Target (A-1010181269, sold & shipped by Anker, marketplace) | $54.99 (purple); $49.99–$54.99 range | fetched Dec 9, 2026 |
| List price | $49.99 | anker.com |

- **Sale depth:** The lowest non-Amazon price seen was $24.99 at Best Buy against its $39.99 "comparable value" (undated snippet, about 38% off its own reference). Against the $49.99 list price, Best Buy's $35.99 is 28% off. No Black Friday 2026 anker.com price was found for A1259. Anker's BF 2026 guide listed only the 45W retractable model.
- **Warranty:** Anker's US policy (fetched Dec 9, 2026) gives 24 months to "GaNPrime / Prime / MagGo Power Bank" and 18 months to "Other". The Nano line is not named in the fetched row, so assume **18 months (UNVERIFIED)**. Some Amazon listing text says 24 months; not used.
- **Returns:** anker.com gives 30 days for any reason. Orders placed Nov 10 to Dec 7, 2026 can be returned until Jan 31, 2027. Target gives 30 days in store.
- **Recall:** not recalled. The recalled A1257 is a different 22.5W 10K model.
- **Cost per Wh:** $49.99 / 36 = **$1.39/Wh** (anker.com). At Best Buy's $35.99 it is $1.00/Wh.
- **ASIN:** search link only. Amazon search-result URLs show B0DPB2G8DD and B0DPB38717 (titles "Anker Nano Power Bank, 10,000mAh … Built-in USB-C Cable, 30W Recharging…") and B0D82YWQ7L (older title). No second independent source was found.

```json
"stores": [
 {"name":"Anker","url":"https://www.anker.com/products/a1259-built-in-cable-power-bank-10000mah","seen":"$49.99, Dec 9 2026"},
 {"name":"Best Buy","url":"https://www.bestbuy.com/product/anker-nano-power-bank-10000mah-30w-w-built-in-usb-c-cable-black/JJ858RCWXJ","seen":"$35.99 in search results, Dec 9 2026"},
 {"name":"Walmart","url":"https://www.walmart.com/ip/Anker-Nano-Power-Bank-10K-Portable-Charger-Built-in-USB-C-Cable-PD-30W-Max-Output-1-USB-C-1-USB-A-Compatible-iPhone-16-15-Series-MacBook-Galaxy-iPad/5274782036","seen":"$43.49 in search results, Dec 9 2026"}
]
```

Alternative third store: Target https://www.target.com/p/anker-nano-power-bank-10-000mah-portable-charger-with-built-in-usb-c-cable-30w-recharging-30w-max-output/-/A-1010181269 ($54.99, fetched Dec 9, 2026; Anker marketplace seller).

## 2. Anker MagGo Power Bank (10K), Qi2 15W, smart display: model A1654 (A1654H11)

- **Capacity:** 10,000 mAh, **38.5 Wh** (3.85 V), from the anker.com product page fetched Dec 9, 2026. Anker's FAQ says about 6,000–7,000 mAh reaches the phone.

| Store | Price | Source / date |
|---|---|---|
| Anker (anker.com) | $89.99 ("Save $10", implies $99.99 reference) | fetched Dec 9, 2026 |
| Best Buy (Model A1654, white, SKU 10535341) | $71.99 (comp. value $89.99) | snippet Dec 9, 2026 |
| Walmart (ip/5805055586) | $89.99 | snippet Dec 9, 2026 |
| Costco Next (Anker storefront, item 100015936/7) | promo $55.99–$59.99 vs "Costco price" $71.99–$89.99; 24-month warranty | snippets, undated (UNVERIFIED) |
| List price | $89.99–$99.99 | anker.com |

- **Sale depth:** On Black Friday 2026 anker.com was reported at $69.99, down from $89.99 (22% off). This comes from a secondary roundup (digitalcitizen.life, page blocked) and is UNVERIFIED. Anker Canada's own BF guide showed CA$74.99, down from CA$129.99 (42% off). The Costco Next promo price of $55.99 is 38% below $89.99 (undated).
- **Warranty:** 24 months (Anker US policy row "GaNPrime / Prime / MagGo Power Bank"; the Costco listing also says 24 months).
- **Returns:** anker.com, 30 days (holiday extension to Jan 31, 2027).
- **Recall:** A1654 is not recalled. **Do not confuse it with A1652** (MagGo 10K 7.5W), which is in recall 25-466.
- **Cost per Wh:** $89.99 / 38.5 = **$2.34/Wh** at anker.com; $71.99 / 38.5 = $1.87/Wh at Best Buy.
- **ASIN:** search link only. B0CFDPQXN4 (an amazon.com/dp share URL whose search-result title reads "Anker MagGo Power Bank, 10,000mAh Qi2-Certified 15W…") and B0CFDQ9QH5 (same title, likely another color). Searching for "B0CFDPQXN4" returned no review site using it.

```json
"stores": [
 {"name":"Anker","url":"https://www.anker.com/products/a1654-maggo-10000mah-qi2-power-bank-magsafe-compatible","seen":"$89.99, Dec 9 2026"},
 {"name":"Best Buy","url":"https://www.bestbuy.com/product/anker-maggo-power-bank-qi2-certified-15w-10000mah-portable-charger-white/JJ858RJ7HG","seen":"$71.99 in search results, Dec 9 2026"},
 {"name":"Walmart","url":"https://www.walmart.com/ip/Anker-MagGo-Power-Bank-Qi2-Certified-15W-Ultra-Fast-MagSafe-Compatible-Portable-Charger-10-000mAh-Battery-Pack-Smart-Display-Foldable-Stand-iPhone-15/5805055586","seen":"$89.99 in search results, Dec 9 2026"}
]
```

Note: the Best Buy A1654 white listing is the one with "Model: A1654" in the snippet. The black listing JJ858R7485 shows model "A1654H11-1" with a conflicting 5,000 mAh spec, so avoid linking it. Best Buy's US site also sells the newer **MagGo 10K Slim A1664** at $63.99 (black, SKU 10535347; snippet) if the writer wants a cheaper Qi2 Anker. A1664 is not recalled.

## 3. INIU Pocket Rocket P50 (Carry P50-E1), 10,000 mAh 45W: current INIU model, not BI-B41

- **Capacity:** 10,000 mAh, **typ. about 37 Wh** (INIU's German shop page for P50-E1; English pages give no Wh).
- **Size:** 158.8 g, 3.3 × 2.0 × 1.0 in (press coverage).

| Store | Price | Source / date |
|---|---|---|
| INIU (iniushop.com) | **$34.99**, no compare-at price; most colors in stock (Glacier Blue out) | Shopify feed fetched Dec 9, 2026 |
| Walmart | INIU 45W slim 10K at $23.99; P50 "NanoPower" listing out of stock | snippet, undated; exact-model match UNVERIFIED |
| Target | INIU Pocket Power 10000 20W $29.99 (different model) | snippet; not the P50 |
| Newegg | $59.79 (marketplace) | snippet, undated |
| Launch/list price | $32.99 | Notebookcheck launch report |

- **Sale depth:** Black Friday 2026 was $27.99 vs $32.99 (15% off), Nov 19–30, but that deal was at Amazon only (Digital Trends), so the post should not quote it as a price. On iniushop, codes have taken about 10–15% off (P50EXTRA10, TasteMe15; undated).
- **Warranty:** **3 years** ("3-Year Warranty — Any quality issues? A new one is on us," iniushop product description, fetched Dec 9, 2026).
- **Returns:** not stated on the fetched page (UNVERIFIED).
- **Recall:** P50 is not recalled. INIU's guide says a unit is fine if its model is not BI-B41 or it was bought outside Amazon USA.
- **Cost per Wh:** $34.99 / 37 = **$0.95/Wh** (iniushop).
- **ASIN:** search link only. B0HMG4MPYM (search-result title "INIU Carry P50 Power Bank 45W Smallest 10,000mAh"); several other 45W 10K INIU ASINs (B0DQD35SQ4, B0FC6D44MT…) do not name P50 in the title.
- **Channel caveat:** the only exact-model US store page confirmed is iniushop.com. **No Best Buy, Target or Costco page for the exact P50 was found.**

```json
"stores": [
 {"name":"INIU","url":"https://iniushop.com/products/new-colorful-iniu-carry-p50-e1-power-bank-45w-smallest-10000mah","seen":"$34.99, Dec 9 2026"}
]
```

## 4. Belkin BoostCharge Pro Magnetic Power Bank with Qi2 15W 10K: model BPD008 (BPD008btBK / BPD008btWH)

- **Capacity:** 10,000 mAh; Belkin gives no Wh; **est. 36–37 Wh**.
- **Output:** Belkin's own pages conflict: one says 12W USB-C out, the support article says 7.5W wireless + 5W USB-C when used together.

| Store | Price | Source / date |
|---|---|---|
| Belkin (belkin.com) | $99.99, no sale; "Only a few left! In Stock" | fetched Dec 9, 2026 |
| Walmart (ip/7901500518, "BoostCharge Pro Wireless Power Bank 10K w/ Qi2 … Pop-up Kickstand") | $119.99; Walmart Business $99.99 | snippet Dec 9, 2026 |
| Abt (BPD008BTBK) | $99.99 | snippet, undated |
| B&H (BPD008BTBK) | page blocked (403) | — |
| List price | $99.99 | belkin.com |

- **Sale depth:** no non-Amazon sale found for 2026.
- **Warranty:** **2 years**, plus a $2,500 Connected Equipment Warranty (belkin.com, fetched Dec 9, 2026).
- **Recall:** BPD008 is not recalled. Belkin's recalls covered BPB002 (serials 35S…), PB0003, MMA008 (26-090) and BPD005 (25-061).
- **Cost per Wh:** $99.99 / 36 (est.) = **$2.78/Wh**, the worst value of the set.
- **ASIN:** not found.
- **Verdict input:** the price is high for 15W Qi2 when Anker A1654 sells for $72–90 and A1664 for $64. Consider listing Belkin only as a "not recalled, but overpriced" note.

```json
"stores": [
 {"name":"Belkin","url":"https://www.belkin.com/p/magnetic-power-bank-with-qi2-15w-10k/BPD008btWH.html","seen":"$99.99, Dec 9 2026"},
 {"name":"Walmart","url":"https://www.walmart.com/ip/Belkin-BoostCharge-Pro-Wireless-Power-Bank-10K-w-Qi2-MagSafe-Compatible-Built-in-Pop-up-Kickstand-iPhone-15-15-Plus-Pro-Max-14-More-Black/7901500518","seen":"$119.99 in search results, Dec 9 2026"}
]
```

Note: the Walmart title mentions a "pop-up kickstand". BPD008 has a kickstand per Belkin, but confirm the model on the live page (UNVERIFIED). Verizon sells "BoostCharge Pro Magnetic Power Bank with Qi2 15W" for $79.99 (fetched Dec 9, 2026), but its image code points to **BPD007** (Abt lists BPD007 as an 8K unit), so it is not the same model.

## 5. Baseus PicoGo AM61 Qi2.2 Magnetic Power Bank 10,000 mAh 45W, with built-in USB-C cable (SKU E0028V00)

- **Capacity:** 10,000 mAh, **37 Wh** (Galaxus listing for "Baseus PicoGo 10000 mAh 45 W 37 Wh"; probable match, 213 g). Techtest.org measured about 25.96 Wh delivered over USB-C, about 70% of rated.
- **Charging:** Qi2.2 25W wireless, 45W wired.

| Store | Price | Source / date |
|---|---|---|
| Baseus (baseus.com) | **$69.99** (compare-at $69.99); page also advertises "Save $16 with code AM61" → $53.99 with code | Shopify feed and page fetched Dec 9, 2026 |
| Best Buy (Model AM61, SKU 12379079, Baseus marketplace) | no price in snippet; "4 payments starting at $16.50" ≈ $66 (my arithmetic) | snippet, undated |
| Newegg (E0028V) | listed, no price captured | snippet |
| List price | $69.99 | baseus.com |

- **Sale depth:** with code AM61, $53.99 is 23% off $69.99 (baseus.com, Dec 9, 2026). Baseus's PicoGo landing page showed AM52 at $53.99 vs $79.99 and AM41 at $42.99 vs $69.99 (undated).
- **Warranty:** baseus.com says "Hassle-Free Warranty", length not stated. Amazon listing text says 24 months; not used (UNVERIFIED).
- **Returns:** baseus.com gives only **7 days** for no-reason returns in original condition, and 30 business days for a defect. This is short; say so.
- **Recall:** AM61 is not recalled. Baseus's recalls were BS-30KP365 (25-248) and PPCXM06/PPCXW06 (2024).
- **Cost per Wh:** $69.99 / 37 = **$1.89/Wh**; $53.99 / 37 = $1.46/Wh with the code.
- **ASIN:** search link only. B0FHBB3D4Q (search-result title "Baseus Picogo Qi2.2 25W Magsafe Portable Charger Power Bank 10000mAh 45W, with Built-in Cable…"). B0G474J6GD shows model E0028Z (a slim variant), not E0028V.
- **Newer alternative:** PicoGo Air AM71 (Qi2.2 25W, 10K, 30W wired), launched Nov 24, 2026 at $49.99 intro / $69.99 regular on baseus.com (Gizmochina). Too new for a track record.

```json
"stores": [
 {"name":"Baseus","url":"https://www.baseus.com/products/picogo-am61-qi2-2-magnetic-power-bank-10000mah-45w","seen":"$69.99 ($53.99 with code AM61), Dec 9 2026"},
 {"name":"Best Buy","url":"https://www.bestbuy.com/product/baseus-picogo-qi2-2-certified-10000mah-magnetic-power-bank-45w-pd-fast-charge-with-built-in-usb-c-cable-black/J3GWGXK3TC/sku/12379079","seen":"listed (Model AM61), price not shown in search results, Dec 9 2026"}
]
```

## 6. UGREEN Nexode Power Bank 20,000 mAh 130W with Smart Digital Display: model 35524 (35524B), the 20K pick in place of the Zolo

- **Capacity:** 20,000 mAh, **72 Wh** (14.4 V × 5,000 mAh, from the us.ugreen.com product description fetched Dec 9, 2026). Under the FAA's 100 Wh no-approval limit.
- **Output:** 100W from one USB-C port, 130W total across two.

| Store | Price | Source / date |
|---|---|---|
| UGREEN (us.ugreen.com) | **$57.99** (compare-at $79.99) | Shopify feed fetched Dec 9, 2026 |
| Best Buy (SKU 6621269, 35524B) | $54.99 (comp. value $89.99); later snapshot $59.98; open-box $50.99 | snippet Dec 9, 2026 |
| Walmart | $79.99 (out of stock) and $152.98 ("NOBRAND" third-party) | snippet Dec 9, 2026 |
| List price | $79.99 (UGREEN); Best Buy reference $89.99 | |

- **Sale depth:** UGREEN's Black Friday page showed $54.99 vs $79.99 (31% off; undated). Slickdeals logged Best Buy at $56.49 and $56.99 (undated). Today's $57.99 is 27% off list.
- **Warranty:** **2-year product warranty** and a 30-day "Worry-Free Trial" (us.ugreen.com site banner, fetched Dec 9, 2026).
- **Recall:** no CPSC recall of any UGREEN power bank found.
- **Cost per Wh:** $57.99 / 72 = **$0.81/Wh**, the best value of the set.
- **ASIN:** search link only. B0CXHNGDC1 (search-result title "UGREEN Nexode 20000mAh 130W Portable PD Power Bank…") and B0HQ5BZKZH ("…with Smart Digital Display", shown as unavailable).
- **Costco alternative:** "UGREEN Nexode Power Bank, 20,000 mAh 130W Portable Charger with Built-in Cable", model PB723, item 1988551. It was $39.99 vs $49.99 on Dealmoon (marked expired, "last update 09-29"). Costco page blocked (429), so the current price is UNVERIFIED. URL: https://www.costco.com/p/-/ugreen-nexode-power-bank-20000-mah-130w-portable-charger-with-built-in-cable/4000405321 . It is a different model from 35524; UGREEN's own built-in-cable version (SKU 55365) is $70.99 vs $79.99 on us.ugreen.com.

```json
"stores": [
 {"name":"UGREEN","url":"https://us.ugreen.com/products/ugreen-nexode-power-bank-20000mah-130w","seen":"$57.99, Dec 9 2026"},
 {"name":"Best Buy","url":"https://www.bestbuy.com/site/ugreen-nexode-130w-20000mah-power-bank-3-port-portable-charger-for-laptops-tablets-cell-phones-black/6621269.p?skuId=6621269","seen":"$54.99–$59.98 in search results, Dec 9 2026"}
]
```

## 7. Anker Zolo Power Bank 20K 30W: model A1689. NOT RECOMMENDED

- The model number is in CPSC recall 25-466 (Sep 18, 2025); see the top of this brief. Anker Canada lists A1689 at CA$49.99. Best Buy lists the "2025 Upgraded Version" under the same model number, A1689.
- **Use in the post:** a "check yours" item, not a pick. Find the model on the back, then check the serial at anker.com/rc2506. Do not throw the unit away until Anker confirms eligibility.
- **Remedy:** refund or gift card. Phone 1-800-988-7973.

---

## Counterfeits and Temu/AliExpress look-alikes

- **Anker:** most retail-boxed products carry a scratch-off 16- or 20-digit security code. Buyers check it at anker.com/verify; the code is printed only on products sold in physical stores. Anker says anything bought through its authorized channels (anker.com/wheretobuy) is genuine, and a missing label does not by itself prove a fake. Source: service.anker.com "How to verify the authenticity of Anker products?"
- **Warning signs** from consumer guides (paraphrase; not lab-verified):
  - capacity claims that are impossible for the size (for example "200,000 mAh" pocket banks; a Czech AliExpress test in 2026 found real capacity about 25 times lower, arecenze.cz);
  - no Wh rating on the case, which airlines require for carry-on checks;
  - weight well under spec (genuine A1259 is 215 g, P50 158.8 g, AM61 about 213 g);
  - QR codes that lead to look-alike domains;
  - static or pixelated holograms.
- **Older test results:** CHOICE (Australia) tested 31 models and found no power bank whose usable capacity came close to its claim. Which? (UK, 2019) found that over three-quarters of 35 unknown-brand chargers and power banks bought on online marketplaces failed its safety tests.
- **Temu:** no Temu-specific power bank test was found (UNVERIFIED). Advise buying exact model numbers from maker stores or big-box retailers.
- **Marketplace sellers:** Best Buy "JJ858…/J3GW…" listings and Target "Sold & shipped by Anker" are marketplace listings run by the brand itself. Those are fine, but the return terms differ (Target in store: 30 days).

---

## Summary table (non-Amazon prices; Dec 9, 2026)

| Pick | Model | Wh | Cheapest confirmed (fetched) | Cheapest seen (snippet) | $/Wh (fetched) | Warranty | Recall status |
|---|---|---|---|---|---|---|---|
| Anker Nano 30W built-in cable | A1259 | ~36 est. | $49.99 anker.com | $35.99 Best Buy | $1.39 | 18 mo (UNVERIFIED; "Other") | Not recalled |
| Anker MagGo 10K Qi2 | A1654 | 38.5 | $89.99 anker.com | $71.99 Best Buy | $2.34 | 24 mo | Not recalled (≠ A1652, recalled) |
| INIU Pocket Rocket P50 | P50(-E1) | ~37 | $34.99 iniushop | — | $0.95 | 3 yr | Not recalled (≠ BI-B41) |
| Belkin BoostCharge Pro Qi2 15W 10K | BPD008 | ~36 est. | $99.99 belkin.com | $99.99 Walmart Business | $2.78 | 2 yr + $2,500 CEW | Not recalled (≠ BPB002/PB0003/BPD005) |
| Baseus PicoGo AM61 | E0028V00 | 37 | $69.99 baseus.com ($53.99 w/ code) | — | $1.89 ($1.46 w/ code) | not stated | Not recalled (≠ BS-30KP365, PPCXM06/W06) |
| UGREEN Nexode 20K 130W | 35524 | 72 | $57.99 us.ugreen.com | $54.99 Best Buy | **$0.81** | 2 yr | No recall found |
| Anker Zolo 20K 30W | A1689 | — | — | — | — | — | **Model in recall 25-466 (serial-based): do not recommend** |

Sources (main): cpsc.gov recall pages 25-338, 25-466, 26-090, 25-061, 26-135, 25-248 and the Jun 2024 Baseus recall; anker.com/rc2506; anker.com product pages and the refund-policy page; belkin.com BPD008 page; iniushop/baseus/us.ugreen Shopify product feeds; target.com A-1010181269; verizon.com; Best Buy, Walmart and Costco search-result snippets (Dec 9, 2026); Notebookcheck; Gizmochina (Nov 24, 2026); Dealmoon; Slickdeals; service.anker.com authenticity article.
