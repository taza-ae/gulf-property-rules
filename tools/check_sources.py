#!/usr/bin/env python3
"""Re-read every official source and report the ones that moved or changed.

    python3 tools/check_sources.py            all sources
    python3 tools/check_sources.py sa. qa.fee   only the records whose id starts so
    python3 tools/check_sources.py --report out.md   also write the findings as Markdown (used by the monthly workflow)
    python3 tools/check_sources.py --record          also write the day and the outcome to data/last_check.json

For each source of data/records/*.json it fetches the page (or PDF) and looks for the phrases in its "check" list.
A missing phrase does not prove the rule changed, only that a person should read the source again.
Some government sites refuse scripts; they are reported as "could not fetch", never worked around.
PDF, Word and script-drawn pages are only checked for an answer: a person has to read them.
Standard library only. It always exits 0 (a site that refuses scripts is not a failure); the monthly workflow turns the
report into a GitHub issue for a person to read.
"""
import datetime
import glob
import html
import json
import time
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "gulf-property-rules source check (+https://github.com/taza-ae/gulf-property-rules)"


def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("\u2019", "'")  # one apostrophe
    s = re.sub(r"[ً-ْـ]", "", s)  # Arabic short vowels and tatweel
    return re.sub(r"\s+", " ", s).strip().lower()


def text_of(raw, ctype):
    if "pdf" in ctype or raw[:4] == b"PK\x03\x04":  # PDF, or a Word file
        return None
    t = raw.decode("utf-8", "replace")
    t = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", " ", t)
    return html.unescape(re.sub(r"<[^>]+>", " ", t))


def main():
    args = sys.argv[1:]
    record = "--record" in args
    args = [a for a in args if a != "--record"]
    report = None
    if "--report" in args:
        i = args.index("--report")
        report = args[i + 1]
        del args[i:i + 2]
    sources = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "data", "records", "*.json"))):
        for r in json.load(open(path, encoding="utf-8"))["records"]:
            for s in r["sources"]:
                e = sources.setdefault(s["url"], {"url": s["url"].replace(" ", "%20"), "check": [], "ids": []})
                e["check"] += [c for c in s.get("check", []) if c not in e["check"]]
                e["ids"].append(r["id"])
    want = [u for u in sorted(sources) if not args or any(i.startswith(a) for a in args for i in sources[u]["ids"])]
    gone, unreachable, pdfs = [], [], []
    for sid in want:
        s = sources[sid]
        time.sleep(1)
        try:
            req = urllib.request.Request(s["url"], headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                raw, ctype = r.read(), r.headers.get("Content-Type", "")
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as e:
            print(f"? {sid}: could not fetch ({e})")
            unreachable.append((sid, s["url"], str(e)[:120]))
            continue
        text = text_of(raw, ctype)
        if text is None:
            print(f"~ {sid}: document answered ({len(raw)} bytes); read it by hand")
            pdfs.append(sid)
            continue
        if not s["check"]:
            print(f"~ {sid}: answered; no phrase noted for it")
            continue
        page = norm(text)
        if len(page) < 1500:
            print(f"~ {sid}: the page is drawn by a script ({len(page)} characters of text); open it by hand")
            pdfs.append(sid)
            continue
        page += " " + norm(html.unescape(raw.decode("utf-8", "replace")))  # links and attributes too
        missing = [p for p in s.get("check", []) if norm(p) not in page]
        if missing:
            print(f"! {sid}: phrase(s) gone: {missing}")
            gone.append((sid, s["url"], missing))
        else:
            print(f"ok {sid}")
    print(f"{len(want) - len(gone) - len(unreachable)} of {len(want)} sources answered as before; "
          f"{len(gone)} changed, {len(unreachable)} could not be fetched")
    last = os.path.join(ROOT, "data", "last_check.json")
    before = json.load(open(last, encoding="utf-8"))["could_not_be_fetched"] if os.path.exists(last) else []
    refused = [u for u in unreachable if u[0] in before]  # the same sites refuse scripts every month: said once
    unreachable_now = [u for u in unreachable if u[0] not in before]
    if record:
        out = {"date": datetime.date.today().isoformat(), "sources": len(want),
               "answered": len(want) - len(gone) - len(unreachable), "phrase_gone": [u for u, _, _ in gone],
               "could_not_be_fetched": [u for u, _, _ in unreachable]}
        with open(last, "w", encoding="utf-8") as f:
            f.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    if report:
        lines = []
        if gone:
            lines += ["### Pages where a phrase we read is gone", "",
                      *[f"- [ ] `{sid}` {url}: {', '.join(repr(m) for m in miss)}" for sid, url, miss in gone], ""]
        if unreachable_now:
            lines += ["### Could not fetch (often a site that refuses scripts; open it in a browser)", "",
                      *[f"- [ ] `{sid}` {url} ({err})" for sid, url, err in unreachable_now], ""]
        if lines and refused:
            lines += ["%d more sources refuse scripts, as the month before; they are in data/last_check.json." % len(refused), ""]
        if lines:
            lines += ["A missing phrase does not prove the rule changed: read the source, update the record and "
                      "`checked`, then close this issue."]
        open(report, "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    main()
