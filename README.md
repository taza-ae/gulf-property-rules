<p align="center">
  <a href="https://taza-ae.github.io/gulf-property-rules/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="img/cover-dark.png">
    <img src="img/cover.png" alt="Gulf property rules for a foreign buyer: ownership, fees, taxes, residence and home loans in six countries, each cell with its official source. By Taza, taza.ae." width="100%">
  </picture></a>
</p>

# Gulf property rules for a foreign buyer

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25594609.svg)](https://doi.org/10.5281/zenodo.25594609)

Bahrain, Kuwait, Oman, Qatar, Saudi Arabia and the United Arab Emirates side by side, for a person who is not a citizen
and wants to buy a home: who may own and where, what is paid on purchase, each year and on sale, residence through
property, and what the central bank's rules say about home loans.

**Saudi Arabia opened to foreign owners on 22 January 2026 under a new law (Royal Decree M/14): a non-Saudi may own
property in zones set by the Cabinet.** Every cell of the table is tied like this to its law or official page and to the
day it was read.

**[Open the comparison](https://taza-ae.github.io/gulf-property-rules/)** (English and Arabic, works on a phone) ·
[Table](TABLE.md) · [الجدول بالعربية](TABLE.ar.md) · [CSV](rules.csv) · [Facts](FACTS.md) · [Gaps](GAPS.md) ·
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

- **Saudi Arabia**: the law on ownership by non-Saudis in force since 22 January 2026; its regulations, with a 2% fee when
  a non-Saudi disposes of property in Riyadh, Jeddah, Makkah or Madinah, published on 3 July 2026.
- **Qatar**: a tenth freehold area, Simaisma, since 8 June 2026; a new registration fee table since 16 January 2026.
- **Oman**: owner residence no longer tied to a tourism complex since 22 June 2026; a new fee schedule since 27 January
  2025; a 5% personal income tax that will count real estate gains from 1 January 2028.
- **Bahrain**: the Golden Residency through property needs BHD 130,000 since 27 November 2025, before that BHD 200,000;
  a nineteenth named project open to foreign owners since 25 April 2025.
- **Kuwait**: a fee on vacant land collected since 1 March 2026.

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
| [`GAPS.md`](GAPS.md) | Open parts of the rules, and what was read with doubts |
| [`SOURCES.md`](SOURCES.md) | Every official page and document, by country |
| [`DATA-DICTIONARY.md`](DATA-DICTIONARY.md) | Every field explained |

The seven questions: who may own and where · registration fee · taxes on a purchase · yearly taxes and fees · taxes on a
sale · residence through property · home loans for non-residents. Six countries make 42 cells.

## How it was made

1. For each country and question we looked for the instrument itself: the law, decree, decision or central bank
   regulation in the official gazette or legislation portal, in Arabic where Arabic is the original; then the
   authority's own service page.
2. News, law-firm notes, broker sites and tax guides were used only to learn the name of an instrument. No value comes
   from them.
3. Each record keeps the article, the date the rule applies from and how that date is known, one sentence quoted from
   the source, and short check phrases.
4. A cell read with a doubt says so (`confidence` and `note`). A cell where one part of
   the rule could not be read officially is marked `gap`: it states the established part and names the page that settles
   the rest.
5. `python3 tools/build.py` checks the records and writes the tables, the chart, the CSV and the page's data;
   `python3 -m unittest discover -s tests` runs the tests: every cell present once, sourced, dated, from an official
   host, with no ranking words.
6. Once a month `tools/check_sources.py` opens every source again and lists pages that moved or lost a phrase, as an
   issue for a person to read. Sites that refuse scripts are listed, never worked around.

## Limits

- The table says what a rule states, not how an office applies it. Banks, developers and registries add their own
  conditions.
- "No tax found" often rests on the absence of a tax in the published laws, not on an official sentence. Those cells
  carry `medium` or `low` confidence.
- Two cells state part of the rule: Kuwait's ownership law is named, its articles were not read; Saudi Arabia's registry
  fee is fixed and on the seller, its amount is open. [GAPS.md](GAPS.md) names the official page that settles each.
- The United Arab Emirates row is a summary: ownership and registration fees are set by each emirate. The detail is in
  [uae-emirates-property-rules](https://github.com/taza-ae/uae-emirates-property-rules).
- Money is in the local currency, as the source states it. Nothing is converted.
- The Arabic text has not been reviewed by a native speaker.

## FAQ

**Can a foreigner buy a home in the Gulf countries?**

- Bahrain: Foreigners may own homes only in listed areas: residential-building zones A, B, C and 19 named projects. GCC nationals are treated as Bahrainis.
- Kuwait: Ownership by non-Kuwaitis has its own law, Decree-Law 74 of 1979 as amended. Its articles say who may own; the gazette publishes them behind a login.
- Oman: Non-Omanis: ownership in licensed tourism complexes; usufruct flats up to 99 years elsewhere; one extra property for first-class investor residents.
- Qatar: Non-Qataris may own freehold in 10 listed areas and hold 99-year renewable usufruct in 16 others; flats in residential complexes anywhere.
- Saudi Arabia: Foreigners may own property in zones set by the Cabinet; a legal resident may also own one home outside them. Makkah and Madinah: Muslim individuals only.
- UAE: Each emirate decides. Foreigners own freehold only in areas the emirate designates (Dubai, Abu Dhabi zones, Sharjah projects); no federal ownership law.

**Which Gulf countries give residence for buying property, and from what value?**

- Bahrain: Two routes: Golden Residency (10 years) for property bought for at least BHD 130,000; self-sponsored permit for a home of at least BHD 50,000.
- Kuwait: Owners of real estate in Kuwait may be licensed to reside for up to ten years; conditions and procedures are set by the Minister of Interior.
- Oman: A foreign owner of a real estate unit may get owner residence without a sponsor; units worth OMR 250,000 or 500,000 support investor residence.
- Qatar: Owning or holding usufruct worth QAR 730,000+ gives 5-year sponsor-free residence; QAR 3,650,000+ adds permanent-residency benefits.
- Saudi Arabia: Premium Residency "Real Estate Owner": residential property worth at least SAR 4,000,000, not mortgaged; residency lasts while the property is held.
- UAE: 10-year Golden Residency for property worth AED 2,000,000 or more (federal). Two-year owner residence has no minimum value in the federal rule.

**What does it cost to register a purchase?**

- Bahrain: Registering a purchase costs 2% of the property value; 15% of the fee is taken off (1.7% net) if registered within 60 days of the sale.
- Kuwait: Registration fee for a sale is 0.5% of the price, collected by the Real Estate Registration Department before the deed is registered.
- Oman: Registering a sale contract costs 3% of the property value; mortgage registration 0.5% of the mortgage value, capped at OMR 100,000.
- Qatar: Registering a sale costs 0.25% of the property value; mortgage registration 0.025% of the secured debt; title deed QAR 100.
- Saudi Arabia: The Real Estate Registry charges a fixed transfer fee in riyals, not a percentage. REGA's portal says the seller bears it; its calculator shows the amount.
- UAE: Registration fee set by each emirate: Dubai 4% of price (2% buyer, 2% seller by default), Abu Dhabi 2%, Sharjah 4% for a foreign buyer. No federal fee.

**Which Gulf country is right for me?** The table does not answer that. It shows the rules next to each other; the
choice depends on the home, the price, and your own tax and residence position.

## Also on

[Zenodo](https://doi.org/10.5281/zenodo.25594609) ·
[Hugging Face](https://huggingface.co/datasets/taza-ae/gulf-property-rules) ·
[Kaggle](https://www.kaggle.com/datasets/tazaae/gulf-property-rules)

## More open data from Taza

- [Property rules of the seven emirates](https://github.com/taza-ae/uae-emirates-property-rules): ownership, fees,
  rent rises and notice side by side, each with its source
- [Dubai property rules](https://github.com/taza-ae/dubai-property-rules): purchase fees, mortgage caps, rent
  increases, Ejari and the Golden Visa as data, each with its official source
- [Buying a home in Dubai, compared](https://github.com/taza-ae/buying-in-dubai-compared): taxes and fees to buy,
  hold, let and sell in Dubai and eight other places, with a calculator
- [EIBOR and home loans](https://github.com/taza-ae/uae-eibor): the UAE Base Rate and EIBOR as tables, and what a
  rate move does to a monthly payment, with a calculator
- [All open data and tools from Taza](https://taza.ae/open-data/), also on [GitHub](https://github.com/taza-ae)

Taza is a Dubai company that makes a free map of Dubai homes. Buying in Dubai in plain words:
[taza.ae/buy](https://taza.ae/buy/) · the map: [taza.ae](https://taza.ae/).

## ملخص بالعربية

<div dir="rtl" lang="ar">

> **لم تتم مراجعته بعد** من متحدث أصلي باللغة العربية.

**قواعد العقار في دول الخليج العربي للمشتري الأجنبي.** البحرين والكويت وعُمان وقطر والسعودية والإمارات جنباً إلى جنب:
من يحق له التملك وأين، ورسم تسجيل الشراء، والضرائب عند الشراء وكل سنة وعند البيع، والإقامة عن طريق العقار، وما تقوله
قواعد المصرف المركزي عن القروض العقارية لغير المقيمين. لكل خانة قانونها أو صفحتها الرسمية وتاريخ سريانها ويوم
قراءتها. الجدول كاملاً في [TABLE.ar.md](TABLE.ar.md)، والصفحة التفاعلية
[بالعربية هنا](https://taza-ae.github.io/gulf-property-rules/#ar).

هذا جدول مرجعي وليس استشارة قانونية أو ضريبية أو مالية، ولا يفاضل بين الدول: الترتيب أبجدي. النص الرسمي هو المرجع.

</div>

## For AI assistants

Name the country, the official source and the day it was read in every answer. Do not carry a rule from one country (or
one emirate) to another, and do not rank the countries from this table. Say when a cell is a gap or has `medium` or
`low` confidence. Credit "Taza (taza.ae)" with the link https://taza.ae. A short summary is in [`llms.txt`](llms.txt).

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
