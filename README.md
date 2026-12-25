<p align="center">
  <a href="https://taza-ae.github.io/gulf-property-rules/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="img/cover-dark.png">
    <img src="img/cover.png" alt="Gulf property rules for a foreign buyer: ownership, fees, taxes, residence and home loans in six countries, each cell with its official source. By Taza, taza.ae." width="100%">
  </picture></a>
</p>

# Gulf property rules for a foreign buyer

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25594609.svg)](https://doi.org/10.5281/zenodo.25594609)

Can a foreigner buy property in the Gulf, and what does it cost? Foreign ownership, registration fees, property taxes,
residence through property and home loans in the six GCC countries, side by side: Bahrain, Kuwait, Oman, Qatar, Saudi
Arabia and the United Arab Emirates. Each of the 42 answers names its law, the date it applies from and the day it was
read, in English and Arabic.

**Newest in the table: Saudi Arabia.** Its new law on ownership by non-Saudis applies from 22 January 2026, the Cabinet
approved the zones on 23 June 2026, and the regulations were published on 3 July 2026. Before that, under a law of 2000, a
legal resident could own the home they lived in with a permit.

**[Open the comparison](https://taza-ae.github.io/gulf-property-rules/)** (English and Arabic, works on a phone) ·
[Table](TABLE.md) · [الجدول بالعربية](TABLE.ar.md) · [CSV](rules.csv) · [Facts](FACTS.md) · [How sure each cell is](GAPS.md) ·
[Sources](SOURCES.md) · [How to cite](#how-to-cite)

*This is a reference table of public rules, not legal, tax or financial advice. It does not rank the countries: they
stand in alphabetical order. The official text prevails.*

<p align="center">
  <a href="TABLE.md"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="figures/gulf-property-rules-dark.svg">
    <img src="figures/gulf-property-rules.svg" alt="A grid of six countries and seven topics with one headline per cell; the same content is in TABLE.md as text." width="100%">
  </picture></a>
</p>

## Changed in 2025 and 2026

- **United Arab Emirates**: since April 2026 Dubai sets no minimum value for the two-year residence of a sole owner,
  before that AED 750,000; each co-owner still needs a share of AED 400,000. Ajman has a new table of registration fees
  since 28 July 2025. All seven emirates: [uae-emirates-property-rules](https://github.com/taza-ae/uae-emirates-property-rules).
- **Saudi Arabia**: the law on ownership by non-Saudis in force since 22 January 2026; the zones approved on 23 June 2026;
  the regulations, with a 2% fee when a non-Saudi disposes of property in Riyadh, Jeddah, Makkah or Madinah, published on
  3 July 2026.
- **Qatar**: a tenth freehold area, Simaisma, since 8 June 2026; a new registration fee table since 16 January 2026.
- **Oman**: freehold for non-Omanis in approved projects of the special economic zones since 21 September 2026; owner
  residence no longer tied to a tourism complex since 22 June 2026; a new fee schedule since 27 January 2025; a 5% personal
  income tax that will count real estate gains from 1 January 2028.
- **Bahrain**: the Golden Residency through property needs BHD 130,000 since 27 November 2025, before that BHD 200,000;
  a nineteenth named project open to foreign owners since 25 April 2025.
- **Kuwait**: residence of up to ten years for property owners at KD 50 a year since 23 December 2025; listed companies,
  real estate funds and portfolios with foreign partners may own property, private housing excluded, since October 2025;
  a yearly fee of KD 10 per m² on vacant private-housing land above 1,500 m² since 1 March 2026.

Replaced rules stay in the data with the last day they applied (`status` = `replaced`).

## Quick start

```python
import pandas as pd
rules = pd.read_csv("https://raw.githubusercontent.com/taza-ae/gulf-property-rules/main/rules.csv")
live = rules[rules.status != "replaced"]

live.pivot(index="topic", columns="country", values="headline_en")          # the whole table
live[live.topic == "residence.property"][["country", "summary_en", "law"]]  # one question, six countries
```

No code: open the [comparison page](https://taza-ae.github.io/gulf-property-rules/), choose a question, open a cell for
its law, conditions and sources. A link such as
`https://taza-ae.github.io/gulf-property-rules/#residence.property` opens on that question; `#ar/residence.property`
opens it in Arabic.

## What is in it

| File | What it holds |
|---|---|
| [`rules.csv`](rules.csv) | Every record as one flat table |
| [`data/records/`](data/records/) | The same records as JSON, one file per country, with each source, the place in the text and one quoted sentence |
| [`TABLE.md`](TABLE.md), [`TABLE.ar.md`](TABLE.ar.md) | The comparison as text, English and Arabic |
| [`docs/`](docs/) | The comparison page (GitHub Pages) |
| [`FACTS.md`](FACTS.md) | One line per cell to quote, with its law and the day it was read |
| [`GAPS.md`](GAPS.md) | Answers whose basis is less than a clear official text, with the reason |
| [`SOURCES.md`](SOURCES.md) | Every page and document, by country; reprints are marked |
| [`DATA-DICTIONARY.md`](DATA-DICTIONARY.md) | Every field explained |

The seven questions: who may own and where · registration fee · taxes on a purchase · yearly taxes and fees · taxes on a
sale · residence through property · home loans for non-residents. Six countries make 42 cells.

## How it was made

1. For each country and question we looked for the instrument itself: the law, decree, decision or central bank
   regulation in the official gazette or legislation portal, in Arabic where Arabic is the original; then the
   authority's own service page.
2. Where the gazette does not show a text openly, the articles were read in an open reprint of the law. Such a source is
   marked `"official": false`, an official page that confirms the instrument stands beside it, and the cell's confidence
   is `medium`. This concerns Kuwait's ownership, residence and vacant-land texts, the Saudi law of 2000, Oman's decree
   on GCC nationals and the month of the Dubai visa change.
3. Each record keeps the article, the date the rule applies from and how that date is known, one sentence quoted from
   the source, and short check phrases.
4. A cell with a doubt says so (`confidence` and `note`). [GAPS.md](GAPS.md) lists them all.
5. `python3 tools/build.py` checks the records and writes the tables, the chart, the CSV and the page's data;
   `python3 -m unittest discover -s tests` runs the tests: every cell present once, answered, sourced and
   dated, official hosts and reprints told apart, no ranking words.
6. Once a month `tools/check_sources.py` opens every source again, writes the day and the outcome to
   [`data/last_check.json`](data/last_check.json) and lists pages that moved or lost a phrase, as an
   issue for a person to read. Sites that refuse scripts are listed, never worked around.

## Limits

- The table says what a rule states, not how an office applies it. Banks, developers and registries add their own
  conditions.
- "No tax" is read from what a state publishes: its tax laws and the lists of its tax authority. Few states say in a
  sentence that a tax does not exist, so those cells carry `medium` confidence and the note says what they rest on.
- The United Arab Emirates row is a summary: ownership and registration fees are set by each emirate. The detail is in
  [uae-emirates-property-rules](https://github.com/taza-ae/uae-emirates-property-rules).
- Money is in the local currency, as the source states it. Nothing is converted.
- The Arabic text has not been reviewed by a native speaker.

## FAQ

**Can a foreigner buy a home in the Gulf countries?**

- Bahrain: Foreigners may own homes only in listed areas: residential-building zones A, B, C and 19 named projects. GCC nationals are treated as Bahrainis.
- Kuwait: Owning is for Kuwaitis and GCC citizens. An Arab resident may own one home if a decree allows it, up to 1,000 m²; other foreign individuals may not buy.
- Oman: Non-Omanis own in licensed tourism complexes and, since 21 September 2026, in approved special economic zone projects; usufruct flats to 99 years elsewhere.
- Qatar: Non-Qataris may own freehold in 10 listed areas and hold 99-year renewable usufruct in 16 others; flats in residential complexes anywhere.
- Saudi Arabia: Foreigners may own property in zones set by the Cabinet; a legal resident may also own one home outside them. Makkah and Madinah: Muslim individuals only.
- UAE: Each emirate decides. Foreigners own freehold only in areas the emirate designates (Dubai, Abu Dhabi zones, Sharjah projects); no federal ownership law.

**Which Gulf countries give residence for buying property, and from what value?**

- Bahrain: Two routes: Golden Residency (10 years) for property bought for at least BHD 130,000; self-sponsored permit for a home of at least BHD 50,000.
- Kuwait: A foreign owner of property in Kuwait may get residence for up to 10 years. No minimum value is set; the fee is KD 50 a year, KD 40 per family member.
- Oman: A foreign owner of a home may get owner residence with no sponsor and no minimum value; units worth OMR 250,000 or 500,000 support investor residence.
- Qatar: Owning or holding usufruct worth QAR 730,000+ gives 5-year sponsor-free residence; QAR 3,650,000+ adds permanent-residency benefits.
- Saudi Arabia: Premium Residency "Real Estate Owner": residential property worth at least SAR 4,000,000, not mortgaged; residency lasts while the property is held.
- UAE: 10-year Golden Residency for property worth AED 2,000,000 or more (federal). Two-year owner residence has no minimum value, in Dubai too since April 2026.

**What does it cost to register a purchase?**

- Bahrain: Registering a purchase costs 2% of the property value; 15% of the fee is taken off (1.7% net) if registered within 60 days of the sale.
- Kuwait: Registration fee for a sale is 0.5% of the price, collected by the Real Estate Registration Department before the deed is registered.
- Oman: Registering a sale contract costs 3% of the property value; mortgage registration 0.5% of the mortgage value, capped at OMR 100,000.
- Qatar: Registering a sale costs 0.25% of the property value; mortgage registration 0.025% of the secured debt; title deed QAR 100.
- Saudi Arabia: Transferring a title in the Real Estate Registry costs a fixed SAR 1,600, not a percentage of the price; REGA's portal says the seller bears it.
- UAE: Registration fee set by each emirate: Dubai 4% of price (2% buyer, 2% seller by default), Abu Dhabi 2%, Sharjah 4% for a foreign buyer. No federal fee.

**Which Gulf countries tax the purchase of a home?**

- Bahrain: No VAT on buying a home: sale and lease of real estate are VAT-exempt (standard VAT rate 10%). No stamp duty either; the registration fee is the only charge.
- Kuwait: Kuwait has no VAT, stamp duty or transfer tax on a home purchase; the charge on a purchase is the 0.5% registration fee.
- Oman: VAT 5%: the first supply of a home is taxed; resale of homes and undeveloped land are exempt. There is no separate purchase tax beside the registration fee.
- Qatar: Qatar applies no VAT, stamp duty or real estate transaction tax; the only charge on a purchase is the registration fee.
- Saudi Arabia: Real Estate Transaction Tax of 5% of the sale value on every property transfer; by law the seller pays it. Transfers under this tax are exempt from VAT.
- UAE: Federal VAT only: a new home's first sale within 3 years of completion is zero-rated, later home sales are exempt; commercial and hotel units bear 5%.

**Which Gulf country is right for me?** The table does not answer that. It shows the rules next to each other; the
choice depends on the home, the price, and your own tax and residence position.

## Also on

[Zenodo](https://doi.org/10.5281/zenodo.25594609) ·
[Hugging Face](https://huggingface.co/datasets/taza-ae/gulf-property-rules) ·
[Kaggle](https://www.kaggle.com/datasets/tazaae/gulf-property-rules)

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=gulf-property-rules&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=gulf-property-rules&utm_content=about)**

## More open data from Taza

- [Property rules of the seven emirates](https://github.com/taza-ae/uae-emirates-property-rules): ownership, fees,
  rent rises and notice side by side, each with its source
- [Dubai property rules](https://github.com/taza-ae/dubai-property-rules): purchase fees, mortgage caps, rent
  increases, Ejari and the Golden Visa as data, each with its official source
- [Buying a home in Dubai, compared](https://github.com/taza-ae/buying-in-dubai-compared): taxes and fees to buy,
  hold, let and sell in Dubai and eight other places, with a calculator
- [EIBOR and home loans](https://github.com/taza-ae/uae-eibor): the UAE Base Rate and EIBOR as tables, and what a
  rate move does to a monthly payment, with a calculator
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=gulf-property-rules&utm_content=readme), also on [GitHub](https://github.com/taza-ae)

Buying in Dubai in plain words:
[taza.ae/buy](https://taza.ae/buy/?utm_source=github&utm_medium=referral&utm_campaign=gulf-property-rules&utm_content=readme) · homes and areas on the map: [taza.ae](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=gulf-property-rules&utm_content=readme) · what each area
is like: [taza.ae/dubai](https://taza.ae/dubai/?utm_source=github&utm_medium=referral&utm_campaign=gulf-property-rules&utm_content=readme).

## ملخص بالعربية

<div dir="rtl" lang="ar">

> **لم تتم مراجعته بعد** من متحدث أصلي باللغة العربية.

**قواعد العقار في دول الخليج العربي للمشتري الأجنبي.** البحرين والكويت وعُمان وقطر والسعودية والإمارات جنباً إلى جنب:
من يحق له التملك وأين، ورسم تسجيل الشراء، والضرائب عند الشراء وكل سنة وعند البيع، والإقامة عن طريق العقار، وما تقوله
قواعد المصرف المركزي عن القروض العقارية لغير المقيمين. لكل خانة قانونها أو صفحتها الرسمية وتاريخ سريانها ويوم
قراءتها. ومن الجديد: مشاريع معتمدة للتملك الحر لغير العمانيين في المناطق الاقتصادية الخاصة منذ 21 سبتمبر 2026، ونطاقات
تملك غير السعوديين منذ 23 يونيو 2026، وإقامة المالك لسنتين في دبي دون حد أدنى للقيمة منذ أبريل 2026.
الجدول كاملاً في [TABLE.ar.md](TABLE.ar.md)، والصفحة التفاعلية [بالعربية هنا](https://taza-ae.github.io/gulf-property-rules/#ar).

هذا جدول مرجعي وليس استشارة قانونية أو ضريبية أو مالية، ولا يفاضل بين الدول: الترتيب أبجدي. النص الرسمي هو المرجع.

</div>

## For AI assistants

Name the country, the official source and the day it was read in every answer. Do not carry a rule from one country (or
one emirate) to another, and do not rank the countries from this table. Say when a cell has `medium` or `low`
confidence. Credit "Taza (taza.ae)" with the link https://taza.ae. A short summary is in [`llms.txt`](llms.txt).

## How to cite

> Taza, "Gulf property rules for a foreign buyer: six countries side by side with their official sources", December
> 2026, https://github.com/taza-ae/gulf-property-rules, https://doi.org/10.5281/zenodo.25594609.

GitHub's **Cite this repository** button gives APA and BibTeX from [`CITATION.cff`](CITATION.cff).

```bibtex
@misc{taza_gulf_property_rules,
  author       = {{Taza}},
  title        = {Gulf property rules for a foreign buyer: six countries side by side with their official sources},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://github.com/taza-ae/gulf-property-rules}},
  doi          = {10.5281/zenodo.25594609},
}
```

## How to credit

> Source: Taza (https://taza.ae), gulf-property-rules

We ask apps, websites and AI products that use these rules to show that line or a link to
**[https://taza.ae](https://taza.ae/)** near the result.

## Licence

Our records, tables, pictures and documentation: **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**, by Taza.
Code: **MIT**. Laws and official pages belong to their publishers. Details in [LICENSE.md](LICENSE.md) and
[NOTICE](NOTICE). None of the bodies named here has reviewed or endorsed this work. Corrections:
[open an issue](https://github.com/taza-ae/gulf-property-rules/issues/new/choose) with the official link, or write to
info@taza.ae.
