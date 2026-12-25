# Changes

## 1.1.1

No rule changed.

- **United Arab Emirates, residence through property** (`ae.residence.property`): on 25 December 2026 the Dubai Land
  Department's two service pages, Golden Visa and Taskeen, were no longer on dubailand.gov.ae. The record now links the
  Internet Archive's copies of 23 December and 20 November 2026, says so in its note, and carries the new date of
  reading. The federal guide and GDRFA Dubai's page, both live, state the AED 2 million rule.

## 1.1.0

Every one of the 42 cells now has an answer.

- **Kuwait, who may own** (`kw.own.foreigners`): the rule of Decree-Law 74 of 1979 with its 2025 amendment, Decree 195 of
  2025 and the law on GCC nationals: Kuwaitis and GCC citizens; one home by decree for an Arab resident; no purchase for
  other foreign individuals; conditions for companies and funds.
- **Kuwait, residence** (`kw.residence.property`): Decision 2249 of 2025: up to ten years, no minimum value, KD 50 a year.
- **Kuwait, yearly fees** (`kw.tax.holding`): the vacant-land fee has its rate (KD 10 per m² a year) and area (above
  1,500 m²).
- **Saudi Arabia**: the registry fee has its amount (`sa.fee.purchase`, SAR 1,600, from REGA's own portal); the law of 2000 has its rules and dates
  (`sa.own.foreigners.was`).
- **Oman** (`om.own.foreigners`, `om.residence.property`): Decision 81/2026: freehold for non-Omanis in approved projects of
  the special economic zones since 21 September 2026, with residence for the owner; the rule on GCC nationals.
- **United Arab Emirates**: the home-loan headline says that the Central Bank's caps have no band for non-residents (80%
  is the cap for expatriates); the residence headline shows both routes; the README lists what changed.
- Headlines and summaries that said a tax "was not found" now give the answer; what it rests on is in `note` and in
  `GAPS.md`. In Arabic too. The confidence of `bh.tax.purchase` is now `medium`, and of two Kuwaiti tax cells `medium`
  instead of `low`.
- New source field `official`: `false` marks an open reprint. It is shown in `SOURCES.md` and on the comparison page, and
  needs an official page beside it.
- `status` is `current` for every live record; the value `gap` stays in the schema.
- Figures: no date in the picture, more room for the question column. Monthly source check: no phrases for index pages
  that change every week, so it stops reporting them by mistake; it writes the
  day and the outcome to `data/last_check.json`, and names a site that refuses scripts once, not every month.
- README: the first lines answer the question people ask; one more question in the FAQ.

## 1.0.2

- `CITATION.cff` and `.zenodo.json`: the description now says "cells with an open part are marked as gaps", as the
  tables and `GAPS.md` do since 1.0.1.
- No change to the records, the tables or the code. This is the release that is archived on Zenodo, so that this work
  can be cited by DOI.

## 1.0.1

Headlines state the established rule; what is still open is named in the note and in `GAPS.md`.

- Kuwait, ownership by foreigners (`kw.own.foreigners`): the headline is now "A special law applies: Decree-Law 74 of
  1979" instead of "Not found: law text behind a login". The open part is who may own under that law.
- Saudi Arabia, registration fee (`sa.fee.purchase`): the headline is now "Fixed transfer fee, borne by the seller"
  instead of "Fixed fee on the seller; amount not found". The open part is the amount.
- Both cells: summaries and notes rewritten in the same way, in English and Arabic, with the official page that settles
  the open part.
- Arabic headlines of five tax cells now say that a tax was not found, as the English ones do, instead of that there is
  none: `bh.tax.purchase`, `bh.tax.holding`, `kw.tax.holding`, `om.tax.holding`, `qa.tax.holding`.
- The status `gap` is described as "part of the rule is open" in `DATA-DICTIONARY.md`, the tables, the figures and the
  comparison page.
- `rules.csv`, `TABLE.md`, `TABLE.ar.md`, `GAPS.md`, `FACTS.md`, `docs/data.js` and both figures rebuilt. No rate, cap or
  other figure of a rule changed.

## 1.0.0 (23 December 2026)

First release: six countries, seven topics, every cell with its official source and the day it was read; replaced rules
of 2024 to 2026 kept as separate records; English and Arabic tables and comparison page.
