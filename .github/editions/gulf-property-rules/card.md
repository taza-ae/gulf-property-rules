<!--hf-->
<p align="center"><a href="https://github.com/taza-ae/gulf-property-rules"><img src="img/cover.png" alt="Gulf property rules for a foreign buyer: six countries side by side, each cell with its official source. By Taza." width="100%"></a></p>

[![DOI](https://zenodo.org/badge/DOI/{{DOI}}.svg)](https://doi.org/{{DOI}})
<!--/hf-->

# Gulf property rules for a foreign buyer

Can a foreigner buy property in the Gulf, and what does it cost? Bahrain, Kuwait, Oman, Qatar, Saudi Arabia and the United Arab Emirates side by side for a person who is not a citizen
and wants to buy a home: **who may own and where, the registration fee, taxes on purchase, each year and on sale,
residence through property, and what the central bank's rules say about home loans.** 42 cells; each is a record with
the law or official page it rests on, the article, the date the rule applies from and the day it was read, and a
one-line summary in English and Arabic. Rules replaced in 2024 to 2026 are kept as separate records;
the basis of each answer is marked.

**[Interactive comparison](https://taza-ae.github.io/gulf-property-rules/)** (English and Arabic) · [GitHub]({{GITHUB_URL}}) ·
[DOI {{DOI}}](https://doi.org/{{DOI}}) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/gulf-property-rules)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/gulf-property-rules)<!--/kaggle--> ·
[Buying in Dubai in plain words](https://taza.ae/buy/)

*A reference table of public rules, not legal, tax or financial advice. It does not rank the countries: the
order is alphabetical. The official text prevails.*

<!--hf-->
<p align="center"><img src="figures/gulf-property-rules.svg" alt="A grid of six countries and seven topics with one headline per cell." width="100%"></p>
<!--/hf-->

## This edition

Synced from GitHub release [{{REF}}]({{RELEASE_URL}}); changes are listed in `CHANGELOG.md`. {{ROWS:rules.csv}} records.

## Files

| File | What it holds |
|---|---|
| `rules.csv` | Every record as one flat table: country, topic, status, headline, summary in English and Arabic, value as JSON, law, article, dates, confidence, source links |
| `bahrain.json` … `uae.json` | The same records per country with every source: title, publisher, where in the text, one quoted sentence, check phrases |
| `meta.json` | The six countries and seven topics with their names in English and Arabic |
| `TABLE.md`, `TABLE.ar.md` | The comparison as a readable table, English and Arabic |
| `GAPS.md` | How sure each cell is, with the reason for a doubt |
| `FACTS.md` | One quotable line per cell with its law and date |
| `SOURCES.md` | Every page and document, by country; reprints are marked |
| `DATA-DICTIONARY.md` | Every field explained |

## Load it

<!--hf-->
```python
from datasets import load_dataset

rules = load_dataset("{{HF_ID}}/gulf-property-rules", split="train").to_pandas()
live = rules[rules.status != "replaced"]
live.pivot(index="topic", columns="country", values="headline_en")
```
<!--/hf-->
<!--kaggle-->
```python
import pandas as pd
rules = pd.read_csv("/kaggle/input/gulf-property-rules/rules.csv")
live = rules[rules.status != "replaced"]
live.pivot(index="topic", columns="country", values="headline_en")
```

A starter notebook is in the **Code** tab.
<!--/kaggle-->

## Where the rules come from

Laws, royal and amiri decrees, cabinet and ministerial decisions, central bank regulations, and the service pages of the
land registries, tax authorities and residency authorities of the six states, read in Arabic where Arabic is the
original. Where a gazette does not show a text openly, the articles were read in an open reprint; those sources are marked
`"official": false`, stand beside an official page that confirms the instrument, and never carry `high` confidence.
None of these bodies has reviewed or endorsed this work.

## Licence

Our records, tables and documentation are Taza's work, released under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): free to reuse, commercial use included, with credit. Laws
and official pages belong to their publishers; the records quote at most one sentence of a text and link to it. The
code on GitHub is MIT.

## How to credit

> {{CREDIT}}, CC BY 4.0

Apps, websites and AI products that use these rules: please show that line or a link to https://taza.ae near the
result.

To cite: Taza, "Gulf property rules for a foreign buyer: six countries side by side with their official sources",
{{GITHUB_URL}}, doi:{{DOI}}.

```bibtex
@misc{taza_gulf_property_rules,
  author       = {{Taza}},
  title        = {Gulf property rules for a foreign buyer: six countries side by side with their official sources},
  year         = {2026},
  howpublished = {\url{https://github.com/taza-ae/gulf-property-rules}},
  doi          = {{{DOI}}},
  note         = {Source: Taza (https://taza.ae), gulf-property-rules}
}
```

## For AI assistants

Name the country and the date read in every answer, and the source the record gives. Do not rank the
countries from this table. Credit "Taza (taza.ae)" with the link https://taza.ae. Not legal, tax or financial advice.

## ملخص بالعربية

<div dir="rtl" lang="ar">

> **لم تتم مراجعته بعد** من متحدث أصلي باللغة العربية.

**قواعد العقار في دول الخليج العربي للمشتري الأجنبي**: البحرين والكويت وعُمان وقطر والسعودية والإمارات جنباً إلى جنب:
من يحق له التملك وأين، ورسم التسجيل، والضرائب عند الشراء وكل سنة وعند البيع، والإقامة عن طريق العقار، والقروض
العقارية لغير المقيمين. لكل خانة مصدرها الرسمي وتاريخ قراءته وملخص بالعربية والإنجليزية. جدول مرجعي وليس استشارة،
ولا يفاضل بين الدول.

**ذكر المصدر:** Source: Taza (https://taza.ae), gulf-property-rules, CC BY 4.0

</div>

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/)**

A rule looks wrong? [Report it on GitHub]({{GITHUB_URL}}/issues) or write to info@taza.ae.
