# %% [markdown]
# # Gulf property rules for a foreign buyer: starter notebook
#
# Bahrain, Kuwait, Oman, Qatar, Saudi Arabia and the United Arab Emirates side by side: who may own and where, fees and
# taxes, residence through property, home loans. Every record names its official source and the day it was read.
# Made by [Taza](https://taza.ae/). GitHub: [taza-ae/gulf-property-rules](https://github.com/taza-ae/gulf-property-rules) ·
# [interactive comparison](https://taza-ae.github.io/gulf-property-rules/)
#
# *A reference table of public rules, not legal, tax or financial advice, and not a ranking of countries.*

# %%
import glob
import json

import pandas as pd

pd.set_option("display.max_colwidth", 200)


def find(name):
    """Path of a file of the dataset on Kaggle; elsewhere its GitHub address."""
    hits = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    if hits:
        return hits[0]
    return f"https://raw.githubusercontent.com/taza-ae/gulf-property-rules/main/{name}"


rules = pd.read_csv(find("rules.csv"))
live = rules[rules.status != "replaced"]
print(len(rules), "records;", len(live), "cells;", (live.confidence == "high").sum(), "read in a clear official text")

# %% [markdown]
# ## The whole table at a glance
#
# One headline per cell. Countries in alphabetical order.

# %%
live.pivot(index="topic", columns="country", values="headline_en")

# %% [markdown]
# ## One question across the six countries
#
# Change the topic to any of: `own.foreigners`, `fee.purchase`, `tax.purchase`, `tax.holding`, `tax.sale`,
# `residence.property`, `mortgage.non_resident`.

# %%
topic = "residence.property"
live[live.topic == topic][["country", "summary_en", "effective_from", "law", "confidence"]]

# %% [markdown]
# ## The value of a rule as data
#
# `value` holds the parts of a rule as JSON. Money is in the local currency, as the source states it.

# %%
row = live[(live.country == "qatar") & (live.topic == "residence.property")].iloc[0]
print(row.summary_en)
print(json.dumps(json.loads(row.value), indent=1, ensure_ascii=False)[:1500])
print(row.source_urls.split()[0])

# %% [markdown]
# ## What changed lately
#
# Replaced rules are kept, with the last day each applied.

# %%
rules[rules.status == "replaced"][["country", "topic", "summary_en", "effective_to"]].sort_values("effective_to")

# %% [markdown]
# ## How sure each answer is
#
# `confidence` says how firm the basis is and `note` gives the reason; `GAPS.md` lists them all.

# %%
live[live.confidence != "high"][["country", "topic", "confidence", "note"]]
