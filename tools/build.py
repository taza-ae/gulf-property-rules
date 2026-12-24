#!/usr/bin/env python3
"""Validate the records and build every generated file of gulf-property-rules.

    python3 tools/build.py           check the records, then write the generated files
    python3 tools/build.py --check   check the records and that the generated files are up to date (CI)

Sources of truth (edit these): data/meta.json and data/records/<country>.json.
Generated (never edit by hand): rules.csv, TABLE.md, TABLE.ar.md, GAPS.md, SOURCES.md, FACTS.md,
figures/gulf-property-rules.svg, figures/gulf-property-rules-dark.svg, docs/data.js.
Standard library only.
"""
import csv
import glob
import io
import json
import os
import re
import sys
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
STATUSES = {"current", "replaced", "gap"}
CONFIDENCE = {"high", "medium", "low"}
REPO_URL = "https://github.com/taza-ae/gulf-property-rules"
PAGE_URL = "https://taza-ae.github.io/gulf-property-rules/"
NOT_ADVICE = ("A reference table of public rules, read on the dates given. It is not legal, tax or financial advice, "
              "and it does not rank the countries: the order is alphabetical. The official text prevails.")
AR_NOTE = ("لم تتم مراجعته بعد من متحدث أصلي باللغة العربية. النص الرسمي في مصدره هو المرجع، وهذا الجدول للمعلومات "
           "فقط وليس استشارة قانونية أو ضريبية أو مالية، ولا يفاضل بين الدول: الترتيب أبجدي بحسب الاسم الإنجليزي.")
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


def load():
    meta = json.load(open(os.path.join(ROOT, "data", "meta.json"), encoding="utf-8"))
    records = []
    for path in sorted(glob.glob(os.path.join(ROOT, "data", "records", "*.json"))):
        for r in json.load(open(path, encoding="utf-8"))["records"]:
            r["_file"] = os.path.relpath(path, ROOT)
            records.append(r)
    return meta, records


def validate(meta, records):
    errors = []
    countries = {c["id"]: c for c in meta["countries"]}
    topics = {t["id"] for t in meta["topics"]}
    ids = set()
    for r in records:
        where = "%s: %s" % (r.get("_file"), r.get("id"))
        for k in ("id", "country", "topic", "status", "summary_en", "summary_ar", "checked", "sources", "confidence"):
            if not r.get(k):
                errors.append("%s: missing %s" % (where, k))
        if r.get("id") in ids:
            errors.append("%s: duplicate id" % where)
        ids.add(r.get("id"))
        c = countries.get(r.get("country"))
        if not c:
            errors.append("%s: unknown country" % where)
        elif not str(r.get("id", "")).startswith(c["code"] + "." + str(r.get("topic"))):
            errors.append("%s: id does not match country and topic" % where)
        if r.get("topic") not in topics:
            errors.append("%s: unknown topic %s" % (where, r.get("topic")))
        if r.get("status") not in STATUSES:
            errors.append("%s: bad status" % where)
        if r.get("confidence") not in CONFIDENCE:
            errors.append("%s: bad confidence" % where)
        for k in ("effective_from", "effective_to", "checked"):
            v = r.get(k)
            if v is not None and not DATE.match(str(v)):
                errors.append("%s: %s is not a date: %s" % (where, k, v))
        if r.get("status") == "gap" and r.get("value") is not None:
            errors.append("%s: a gap has no value" % where)
        if r.get("status") == "gap" and not r.get("note"):
            errors.append("%s: a gap needs a note on what was tried" % where)
        if r.get("status") != "replaced":
            for k in ("headline_en", "headline_ar"):
                if not r.get(k):
                    errors.append("%s: missing %s" % (where, k))
                elif len(r[k]) > 44:
                    errors.append("%s: %s longer than 44 characters" % (where, k))
        if r.get("status") == "replaced" and not r.get("effective_to"):
            errors.append("%s: a replaced record needs effective_to" % where)
        if len(r.get("summary_en") or "") > 160:
            errors.append("%s: summary_en longer than 160 characters" % where)
        reprints = [s for s in r.get("sources", []) if not s.get("official", True)]
        if reprints and len(reprints) == len(r.get("sources", [])):
            errors.append("%s: a reprint needs an official source beside it" % where)
        if reprints and r.get("confidence") == "high":
            errors.append("%s: a cell read in a reprint cannot have high confidence" % where)
        for s in r.get("sources", []):
            for k in ("url", "title", "publisher", "language"):
                if not s.get(k):
                    errors.append("%s: a source lacks %s" % (where, k))
            if not str(s.get("url", "")).startswith("https://"):
                errors.append("%s: source url must be https: %s" % (where, s.get("url")))
            if s.get("official", True) not in (True, False):
                errors.append("%s: official is true or false" % where)
            for k in ("quote_ar", "quote_en"):
                if len(s.get(k) or "") > 400:
                    errors.append("%s: %s longer than one sentence allows" % (where, k))
    for c in meta["countries"]:
        for t in meta["topics"]:
            live = [r for r in records if r["country"] == c["id"] and r["topic"] == t["id"]
                    and r["status"] != "replaced"]
            if len(live) != 1:
                errors.append("%s / %s: %d live records, expected 1" % (c["id"], t["id"], len(live)))
    return errors


def ordered(meta, records):
    co = {c["id"]: i for i, c in enumerate(meta["countries"])}
    to = {t["id"]: i for i, t in enumerate(meta["topics"])}
    return sorted(records, key=lambda r: (to[r["topic"]], co[r["country"]], r["status"] == "replaced",
                                          str(r.get("effective_from") or "")))


def live(records, country, topic):
    return next(r for r in records if r["country"] == country and r["topic"] == topic and r["status"] != "replaced")


def nice_date(d):
    if not d:
        return ""
    p = str(d).split("-")
    if len(p) == 3:
        return "%d %s %s" % (int(p[2]), MONTHS[int(p[1]) - 1], p[0])
    if len(p) == 2:
        return "%s %s" % (MONTHS[int(p[1]) - 1], p[0])
    return p[0]


def read_days(records):
    days = sorted({r["checked"] for r in records})
    return nice_date(days[0]) if len(days) == 1 else "%s to %s" % (nice_date(days[0]), nice_date(days[-1]))


def md(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def src_links(r, limit=None):
    out, seen = [], set()
    for s in r.get("sources", []):
        if s["url"] in seen:
            continue
        seen.add(s["url"])
        out.append("[%s](%s)" % (md(s["publisher"].split(" (")[0]), s["url"].replace(" ", "%20").replace("|", "%7C")))
    if limit and len(out) > limit:
        out = out[:limit] + ["+%d in rules.csv" % (len(out) - limit)]
    return "; ".join(out)


def count_sources(records):
    """Distinct addresses: official pages and documents, and open reprints marked "official": false."""
    urls = {s["url"]: s.get("official", True) for r in records for s in r["sources"]}
    return sum(1 for v in urls.values() if v), sum(1 for v in urls.values() if not v)


def build_csv(meta, records):
    cols = ["id", "country", "topic", "status", "headline_en", "summary_en", "summary_ar", "value", "conditions",
            "effective_from", "effective_to", "law", "article", "confidence", "source_urls", "checked", "note"]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(cols)
    for r in ordered(meta, records):
        row = dict(r)
        v = r.get("value")
        row["value"] = "" if v is None else json.dumps(v, ensure_ascii=False, separators=(",", ":"))
        row["source_urls"] = " ".join(dict.fromkeys(s["url"].replace(" ", "%20") for s in r.get("sources", [])))
        w.writerow([row.get(c) if row.get(c) is not None else "" for c in cols])
    return buf.getvalue()


def build_table(meta, records, lang):
    ar = lang == "ar"
    n_src, n_re = count_sources(records)
    L = []
    if ar:
        L += ['<div dir="rtl" lang="ar">', "", "# قواعد العقار في دول الخليج العربي للمشتري الأجنبي", "",
              "> **%s**" % AR_NOTE, "",
              "ست دول وسبعة موضوعات. كل خانة معها مصدرها الرسمي وتاريخ التحقق. آخر تحقق: %s. "
              "[النسخة الإنجليزية](TABLE.md) · [الصفحة التفاعلية](%s)" % (meta["checked"], PAGE_URL), ""]
    else:
        L += ["# Gulf property rules for a foreign buyer: the table", "",
              "Six countries, seven topics, %d cells, %d official sources and %d open reprints of law texts. Every cell "
              "names its source and the day it was read; last check %s. [Arabic](TABLE.ar.md) · [interactive page](%s) · "
              "[CSV](rules.csv)"
              % (len(meta["countries"]) * len(meta["topics"]), n_src, n_re, nice_date(meta["checked"]), PAGE_URL), "",
              "*%s*" % NOT_ADVICE, ""]
    for t in meta["topics"]:
        L += ["## " + (t["name_ar"] if ar else t["name_en"]), ""]
        if not ar:
            L += [t["what_en"], ""]
        L += ["| الدولة | القاعدة | سارية منذ | المصادر |" if ar else "| Country | Rule | In force since | Sources |",
              "|---|---|---|---|"]
        for c in meta["countries"]:
            r = live(records, c["id"], t["id"])
            text = md(r["summary_ar"] if ar else r["summary_en"])
            if r["status"] == "gap":
                text = ("**جزء من القاعدة ما زال مفتوحاً (GAPS.md).** " if ar else "**Part of the rule is open, see GAPS.md.** ") + text
            since = str(r.get("effective_from") or "") if ar else nice_date(r.get("effective_from"))
            L.append("| %s | %s | %s | %s |" % (c["name_ar"] if ar else c["name_en"], text, since, src_links(r, 4)))
        L.append("")
        old = [r for r in ordered(meta, records) if r["topic"] == t["id"] and r["status"] == "replaced"]
        if old and not ar:
            L += ["Replaced rules:", ""]
            names = {c["id"]: c["name_en"] for c in meta["countries"]}
            for r in old:
                L.append("- %s, until %s: %s (%s)" % (names[r["country"]], nice_date(r["effective_to"]),
                                                      md(r["summary_en"]), src_links(r, 2)))
            L.append("")
    if ar:
        L += ["</div>", ""]
    return "\n".join(L)


def build_gaps(meta, records):
    names = {c["id"]: c["name_en"] for c in meta["countries"]}
    tn = {t["id"]: t["name_en"] for t in meta["topics"]}
    L = ["# How sure each cell is", "",
         "Every cell of the table has an answer. This page lists the cells whose basis is less than a clear official "
         "text: an answer read in a reprint of the law, inferred from what a state publishes, or stated differently on "
         "two official pages. Corrections with an official link are welcome in [an issue](%s/issues/new/choose)."
         % REPO_URL, ""]
    gaps = [r for r in ordered(meta, records) if r["status"] == "gap"]
    if gaps:
        L += ["## Cells with an open part (%d of %d)" % (len(gaps), len(meta["countries"]) * len(meta["topics"])), ""]
    for r in gaps:
        L += ["### %s: %s" % (names[r["country"]], tn[r["topic"]]), "", r["summary_en"], "", r.get("note") or "", ""]
    L += ["## Answers with a doubt", "",
          "Cells marked `medium` or `low` in `rules.csv`, with the reason.", ""]
    for r in ordered(meta, records):
        if r["status"] == "current" and r["confidence"] != "high" and r.get("note"):
            L += ["- **%s, %s** (%s): %s" % (names[r["country"]], tn[r["topic"]].lower(), r["confidence"], r["note"].replace("\n", " ")), ""]
    return "\n".join(L)


def build_sources(meta, records):
    L = ["# Sources", "",
         "Every page and document a cell rests on, by country. Laws, decrees and regulations are official texts of their "
         "states; this repository quotes at most one sentence of each and links to the rest. Publishers' own terms apply "
         "to their pages. None of these bodies has reviewed or endorsed this work.", "",
         "Where a gazette does not show a text openly, the articles were read in an open reprint. Those lines say "
         "*reprint, not the official copy*; the record then also cites an official page that confirms the instrument, "
         "and its `confidence` is never `high`.", "",
         "Read on %s. `tools/check_sources.py` opens each address again and looks for the phrases noted when it was "
         "read; sites that refuse scripts are listed for a person to open, never worked around." % read_days(records), ""]
    for c in meta["countries"]:
        seen = {}
        for r in records:
            if r["country"] != c["id"]:
                continue
            for s in r["sources"]:
                seen.setdefault(s["url"], (s, []))[1].append(r["id"])
        L += ["## %s (%d)" % (c["name_en"], len(seen)), ""]
        for url, (s, ids) in sorted(seen.items(), key=lambda kv: (kv[1][0]["publisher"], kv[1][0]["title"])):
            date = (", %s" % s["doc_date"]) if s.get("doc_date") else ""
            if not s.get("official", True):
                date += "; *reprint, not the official copy*"
            L.append("- %s. [%s](%s) (%s%s). Used by %s." % (md(s["publisher"]), md(s["title"]), url.replace(" ", "%20"),
                                                             s["language"], date, ", ".join("`%s`" % i for i in sorted(set(ids)))))
        L.append("")
    return "\n".join(L)


def build_facts(meta, records):
    n_src, n_re = count_sources(records)
    live_n = [r for r in records if r["status"] != "replaced"]
    L = ["# Facts to quote", "",
         "Each line is one cell of the table in our own words, with its law and the day the official source was read. "
         "Credit: Taza (https://taza.ae), gulf-property-rules. %s" % NOT_ADVICE, "",
         "- The table has %d cells (6 countries, 7 topics), %d of them answered. It rests on %d official pages and "
         "documents and %d open reprints of law texts, and keeps %d replaced rules."
         % (len(live_n), sum(r["status"] == "current" for r in live_n), n_src, n_re,
            sum(r["status"] == "replaced" for r in records)), ""]
    for t in meta["topics"]:
        L += ["## " + t["name_en"], ""]
        for c in meta["countries"]:
            r = live(records, c["id"], t["id"])
            if r["status"] == "gap":
                continue
            law = (" Basis: %s." % r["law"].rstrip(".")) if r.get("law") else ""
            L.append("- **%s.** %s%s Read %s." % (c["name_en"], r["summary_en"], law, nice_date(r["checked"])))
        L.append("")
    return "\n".join(L)


def wrap(text, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur] if cur else lines


def build_figure(meta, records, dark):
    """The table at a glance: one headline per cell. Same family as the other Taza charts."""
    P = dict(bg="#0b1726", card="#11233a", ink="#e6f0f6", mute="#93abbd", line="#22384f", head="#7fd6c2",
             band="#162c46") if dark else dict(bg="#ffffff", card="#ffffff", ink="#102a3e", mute="#5b7183",
                                               line="#dfe6ec", head="#0a6a7e", band="#f3f7f9")
    cs, ts = meta["countries"], meta["topics"]
    x0, y0, cw, rh, W = 222, 96, 164, 78, 222 + 164 * 6 + 20
    H = y0 + rh * len(ts) + 44
    F = '-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif'
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="%s" role="img" '
         'aria-label="Gulf property rules for a foreign buyer: one headline per country and topic.">' % (W, H, F),
         '<rect width="%d" height="%d" fill="%s"/>' % (W, H, P["bg"]),
         '<text x="20" y="34" font-size="20" font-weight="700" fill="%s">Six Gulf countries, seven questions a foreign buyer asks</text>' % P["ink"],
         '<text x="20" y="56" font-size="13" fill="%s">One headline per cell; the full rule, its law and its official source are in the table. Alphabetical order.</text>' % P["mute"]]
    for j, c in enumerate(cs):
        o.append('<text x="%d" y="%d" font-size="13.5" font-weight="700" fill="%s">%s</text>'
                 % (x0 + j * cw + 8, y0 - 12, P["head"], escape("UAE" if c["id"] == "uae" else c["name_en"])))
    for i, t in enumerate(ts):
        y = y0 + i * rh
        if i % 2 == 0:
            o.append('<rect x="12" y="%d" width="%d" height="%d" rx="8" fill="%s"/>' % (y, W - 24, rh, P["band"]))
        for k, ln in enumerate(wrap(t["name_en"], 22)):
            o.append('<text x="20" y="%d" font-size="13.5" font-weight="700" fill="%s">%s</text>' % (y + 28 + k * 17, P["ink"], escape(ln)))
        for j, c in enumerate(cs):
            r = live(records, c["id"], t["id"])
            col = P["ink"]
            for k, ln in enumerate(wrap(r["headline_en"], 22)[:3]):
                o.append('<text x="%d" y="%d" font-size="12.5" fill="%s">%s</text>' % (x0 + j * cw + 8, y + 26 + k * 16, col, escape(ln)))
    o.append('<text x="20" y="%d" font-size="12" fill="%s">Source: Taza (taza.ae), gulf-property-rules. Not legal, tax or financial advice.</text>'
             % (H - 16, P["mute"]))
    o.append("</svg>")
    return "\n".join(o) + "\n"


def build_js(meta, records):
    keep = ("id", "country", "topic", "status", "headline_en", "headline_ar", "summary_en", "summary_ar", "conditions",
            "effective_from", "effective_to", "law", "article", "confidence", "checked", "note")
    out = []
    for r in ordered(meta, records):
        d = {k: r.get(k) for k in keep if r.get(k) is not None}
        seen, d["sources"] = set(), []
        for s in r["sources"]:
            if s["url"] in seen:
                continue
            seen.add(s["url"])
            d["sources"].append({"u": s["url"].replace(" ", "%20"), "t": s["title"], "p": s["publisher"].split(" (")[0],
                                 "l": s["language"], "w": s.get("where"),
                                 **({} if s.get("official", True) else {"r": 1})})
        out.append(d)
    return "window.GULF=" + json.dumps({"meta": meta, "records": out}, ensure_ascii=False, separators=(",", ":")) + ";\n"


def main():
    meta, records = load()
    errors = validate(meta, records)
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    for r in records:
        r.pop("_file", None)
    files = {
        "rules.csv": build_csv(meta, records),
        "TABLE.md": build_table(meta, records, "en"),
        "TABLE.ar.md": build_table(meta, records, "ar"),
        "GAPS.md": build_gaps(meta, records),
        "SOURCES.md": build_sources(meta, records),
        "FACTS.md": build_facts(meta, records),
        "figures/gulf-property-rules.svg": build_figure(meta, records, False),
        "figures/gulf-property-rules-dark.svg": build_figure(meta, records, True),
        "docs/data.js": build_js(meta, records),
    }
    check = "--check" in sys.argv
    stale = []
    for rel, text in files.items():
        if not text.endswith("\n"):
            text += "\n"
        path = os.path.join(ROOT, rel)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if old != text:
            if check:
                stale.append(rel)
            else:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                open(path, "w", encoding="utf-8").write(text)
    if stale:
        print("out of date, run tools/build.py: " + ", ".join(stale))
        sys.exit(1)
    print("ok: %d records, %d files" % (len(records), len(files)))


if __name__ == "__main__":
    main()
