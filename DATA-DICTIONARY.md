# Data dictionary

One record is one rule of one country on one topic. The records live in `data/records/<country>.json`; `rules.csv` is
the same records as one flat table (written by `tools/build.py`).

| Field | In CSV | Meaning |
|---|---|---|
| `id` | yes | `<country code>.<topic>`, for example `sa.own.foreigners`. A replaced rule ends in `.was`, `.was2`. |
| `country` | yes | `bahrain`, `kuwait`, `oman`, `qatar`, `saudi_arabia`, `uae` |
| `topic` | yes | One of seven: `own.foreigners`, `fee.purchase`, `tax.purchase`, `tax.holding`, `tax.sale`, `residence.property`, `mortgage.non_resident` (see `data/meta.json` for what each covers) |
| `status` | yes | `current` (in force when read), `gap` (one part of the rule is open; no cell has this status now), `replaced` (an earlier rule, kept for history) |
| `headline_en`, `headline_ar` | English | The cell in at most 44 characters, for tables and charts. Live records only. |
| `summary_en`, `summary_ar` | yes | The rule in one line, our own words, at most 160 characters in English |
| `value` | yes, as JSON | The parts of the rule as data: rates, minimums, years, who pays, lists of areas. The shape differs by topic and country; keys are plain English. Money is in the local currency as the source states it; nothing is converted. `null` for a gap. |
| `conditions` | yes | Who and what the rule applies to, and exceptions, in our own words |
| `effective_from` | yes | The day (or month, or year) the rule applies from in this form, if the source says |
| `effective_from_basis` | no | How that date is known: the article, the gazette date |
| `effective_to` | yes | For a replaced rule: its last day |
| `law` | yes | Name and number of the instrument, or the authority's page |
| `article` | yes | Article, item or section |
| `confidence` | yes | `high`: read in the instrument itself or the authority's own page, and clear. `medium`: answered, with a doubt named in `note`: read in a reprint, inferred from what the state publishes, or official pages differ. `low`: rests on a weak official page or on the absence of a rule. |
| `sources` | urls only | Each source: `url`, `title`, `publisher`, `language`, `official` (only when `false`: an open reprint of a law text or a secondary page, not the state's own copy), `doc_date`, `where` (article or page), `quote_ar` / `quote_en` (at most one sentence, copied exactly), `check` (short phrases that were on the page, used by `tools/check_sources.py`) |
| `checked` | yes | The day the sources of the record were read |
| `note` | yes | What the answer rests on, doubts, disagreements between official pages |

"No tax" cells: where a country has no tax of a kind, there is often no official sentence that says so. Such cells give the
answer, carry `medium` confidence and say in `note` what it rests on.
