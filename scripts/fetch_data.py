#!/usr/bin/env python3
"""Build data/publications.json (ORCID ∪ Crossref) and data/stats.json (Scholar). Stdlib only."""
import json, re, sys, urllib.request
from pathlib import Path

ORCID = "0000-0002-6073-0908"
MAILTO = "mincherl.jung@sjtu.edu.cn"  # Crossref polite pool
DATA = Path(__file__).resolve().parent.parent / "data"
HDR = {"Accept": "application/json", "User-Agent": f"mincherlai.github.io (mailto:{MAILTO})"}
# Mis-linked DOIs on ORCID that belong to other authors (e.g. Bittner et al., EPJB 2008)
SKIP_DOIS = {"10.1140/epjb/e2008-00396-1"}

JOURNAL_FIXES = {
    "Ieee Transactions on Magnetics": "IEEE Transactions on Magnetics",
    "Journal of Physics-Condensed Matter": "Journal of Physics: Condensed Matter",
    "Japanese Journal of Applied Physics, Part 1: Regular Papers and Short Notes and Review Papers": "Japanese Journal of Applied Physics",
}


def get(url, raw=False):
    with urllib.request.urlopen(urllib.request.Request(url, headers=HDR), timeout=60) as r:
        return r.read() if raw else json.load(r)


def iso_date(parts):
    """date-parts [y, m?, d?] -> 'YYYY-MM-DD' ('00' for unknown parts)."""
    y = int(parts[0])
    mo = int(parts[1]) if len(parts) > 1 and parts[1] else 0
    d = int(parts[2]) if len(parts) > 2 and parts[2] else 0
    return f"{y:04d}-{mo:02d}-{d:02d}"


def date_rank(d):
    """Precision of an ISO date: 2 = full, 1 = year+month, 0 = year only, -1 = none."""
    if not d or len(d) < 10:
        return -1
    return sum(1 for x in d.split("-")[1:] if x != "00")


def crossref_date(m):
    """Best available publication date from a Crossref work."""
    for key in ("published", "published-online", "published-print", "issued", "created"):
        dp = (m.get(key) or {}).get("date-parts")
        if dp and dp[0]:
            return iso_date(dp[0])
    return ""


def orcid_date(s):
    pd = s.get("publication-date") or {}
    y = (pd.get("year") or {}).get("value")
    if not y:
        return ""
    mo = (pd.get("month") or {}).get("value") or 0
    d = (pd.get("day") or {}).get("value") or 0
    return f"{int(y):04d}-{int(mo):02d}-{int(d):02d}"


def clean_journal(j):
    j = " ".join((j or "").split())
    return JOURNAL_FIXES.get(j, j)


def orcid_works():
    for g in get(f"https://pub.orcid.org/v3.0/{ORCID}/works")["group"]:
        s = g["work-summary"][0]
        ids = {i["external-id-type"]: i["external-id-value"] for i in s["external-ids"]["external-id"]}
        if s["type"] != "journal-article" or "doi" not in ids:
            continue
        doi = ids["doi"].lower()
        if doi in SKIP_DOIS:
            continue
        od = orcid_date(s)
        yield {
            "doi": doi,
            "title": clean_title(s["title"]["title"]["value"]),
            "journal": clean_journal((s.get("journal-title") or {}).get("value", "")),
            "year": int(od[:4]) if od else 0,
            "date": od,
        }


SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def clean_title(t):
    t = " ".join(t.split())
    # Fix known Crossref/ORCID spacing and formula artifacts
    t = t.replace("CH3NH2neutral", "CH₃NH₂ neutral")
    t = t.replace("SiNxnano-scale", "SiNₓ nano-scale")
    t = t.replace("N2gas", "N₂ gas")
    t = t.replace("in 3 Sb1Te2", "In₃Sb₁Te₂").replace("in 3 Sb₁Te₂", "In₃Sb₁Te₂")
    t = t.replace("In₃Sb₁ Te-2", "In₃Sb₁Te₂").replace("In3Sb1 Te-2", "In₃Sb₁Te₂")
    t = re.sub(r"\broot 3 x root 3\b", "√3 × √3", t)
    t = re.sub(r"\bN-2\(\+\)", "N₂⁺", t)
    t = re.sub(r"\b([NO])-2\b", lambda m: m[1] + "₂", t)
    t = re.sub(r"\bN\(2\)", "N₂", t)
    t = re.sub(r"([A-Z][a-z]?)\((\d)\)", lambda m: m[1] + m[2].translate(SUB), t)
    t = re.sub(r"<sub>(\d+)</sub>", lambda m: m[1].translate(SUB), t)
    # Wiley's "CH 3 NH 3 PbI 3": digit after an element symbol (X or Xx) → subscript, swallow the spacer before the next symbol
    t = re.sub(r"(?:(?<=[A-Z])|(?<=\b[A-Z][a-z])) (\d)(?: (?=[A-Z][A-Za-z]{0,2} \d))?", lambda m: m[1].translate(SUB), t)
    # Chemical subscripts like "CsPbI3", "MA3Sb2I9" (preserve polymer names like "P3 polymer" and 4-digit years)
    t = re.sub(r"\bP3(?=\s+polymer\b)", "__P_THREE_POLYMER__", t)
    t = re.sub(r"\bP₃(?=\s+polymer\b)", "__P_THREE_POLYMER__", t)
    t = re.sub(r"(?<=[A-Za-z\)])(\d{1,2})(?![\d.])", lambda m: m[1].translate(SUB), t)
    t = t.replace("__P_THREE_POLYMER__", "P3")
    return re.sub(r"<[^>]+>", "", t)


def crossref_item(m):
    ct = m.get("container-title") or [""]
    date = crossref_date(m)
    return {
        "doi": m["DOI"].lower(),
        "title": clean_title(m["title"][0]),
        "journal": clean_journal(ct[0]),
        "year": int(date[:4]) if date else 0,
        "date": date,
        "authors": [f"{a.get('given', '')} {a.get('family', '')}".strip() for a in m.get("author", [])],
    }


def crossref_works():
    url = f"https://api.crossref.org/works?filter=orcid:{ORCID}&rows=200&mailto={MAILTO}"
    return [
        crossref_item(m)
        for m in get(url)["message"]["items"]
        if m.get("type") == "journal-article" and m.get("DOI", "").lower() not in SKIP_DOIS
    ]


def publications():
    old = {}
    f = DATA / "publications.json"
    if f.exists():
        old = {p["doi"]: p for p in json.loads(f.read_text()) if p.get("doi") not in SKIP_DOIS}
    pubs = {}
    for p in list(orcid_works()) + crossref_works():
        if p["doi"] in SKIP_DOIS:
            continue
        cur = pubs.setdefault(p["doi"], {})
        for k, v in p.items():  # prefer non-empty values
            if k == "date":  # prefer the most precise date (full > month > year)
                if date_rank(v) > date_rank(cur.get(k)):
                    cur[k] = v
            elif v and not cur.get(k):
                cur[k] = v
    for doi, p in pubs.items():
        if not (p.get("authors") and p.get("journal")):  # ORCID summaries lack authors → one Crossref lookup, cached via old json
            o = old.get(doi, {})
            if o.get("authors") and o.get("journal"):
                p.update({k: v for k, v in o.items() if v and not p.get(k)})
            else:
                try:
                    c = crossref_item(get(f"https://api.crossref.org/works/{doi}?mailto={MAILTO}")["message"])
                    p.update({k: v for k, v in c.items() if v and not p.get(k)})
                except Exception as e:  # ponytail: a missing author list is not worth failing the run
                    print("lookup skip", doi, e, file=sys.stderr)
            p.setdefault("authors", []); p.setdefault("journal", "")
        p["title"] = clean_title(p.get("title", ""))
        p["journal"] = clean_journal(p.get("journal", ""))
    def sort_key(p):
        d = p.get("date") or ""
        y = int(d[:4]) if len(d) >= 4 and d[:4].isdigit() else p.get("year", 0)
        mo = int(d[5:7]) if len(d) >= 7 and d[5:7].isdigit() else 0
        dd = int(d[8:10]) if len(d) >= 10 and d[8:10].isdigit() else 0
        return (-y, -mo, -dd, p["title"])

    return sorted(pubs.values(), key=sort_key)


SCHOLAR = "https://scholar.google.com/citations?user=v7GsEJ4AAAAJ&hl=en"
OPENALEX_AUTHOR = f"https://api.openalex.org/authors/https://orcid.org/{ORCID}"


def scholar_metrics():
    """Citations / h-index / i10 from the public Scholar profile (no API exists)."""
    req = urllib.request.Request(SCHOLAR, headers={"User-Agent": "Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/126.0 Safari/537.36", "Accept-Language": "en"})
    html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")
    nums = re.findall(r'<td class="gsc_rsb_std">(\d+)</td>', html)  # all, since2021, all, since2021, ...
    return {"citations": int(nums[0]), "h_index": int(nums[2]), "i10_index": int(nums[4])}


def openalex_metrics():
    """Public OpenAlex author metrics fallback (never blocks CI IPs)."""
    d = get(OPENALEX_AUTHOR)
    ss = d.get("summary_stats") or {}
    return {
        "citations": int(d.get("cited_by_count") or 0),
        "h_index": int(ss.get("h_index") or 0),
        "i10_index": int(ss.get("i10_index") or 0),
    }


def stats(n_pubs):
    """Scholar numbers, falling back monotonically to OpenAlex or previous values if Scholar blocks CI."""
    st = load("stats.json") or {}
    try:
        st.update(scholar_metrics())
        err = "ok"
    except Exception as e:
        err = f"{type(e).__name__}: {e}"
        print("stats.json (scholar):", err, "— trying OpenAlex fallback", file=sys.stderr)
        try:
            oa = openalex_metrics()
            for k in ("citations", "h_index", "i10_index"):
                st[k] = max(int(st.get(k) or 0), oa[k])
            err = f"openalex-fallback ({err})"
        except Exception as e2:
            print("stats.json (openalex):", e2, "— keeping previous", file=sys.stderr)
    st["publications"] = n_pubs
    return st, err


def load(name):
    p = DATA / name
    return json.loads(p.read_text()) if p.exists() else None


def refresh(name, fn):
    """Write data/<name> from fn(); if the source is unreachable keep the committed file.
    Upstream blocking one feed must not fail the whole run — but losing every copy does."""
    try:
        obj = fn()
    except Exception as e:
        err = f"{type(e).__name__}: {e}"
        old = load(name)
        if old is None:
            raise
        print(f"{name}: {err} — keeping previous", file=sys.stderr)
        return old, err
    write(name, obj)
    return obj, "ok"


def write(name, obj):
    p = DATA / name
    txt = json.dumps(obj, ensure_ascii=False, indent=1) + "\n"
    if p.exists() and p.read_text() == txt:
        return print(name, "unchanged")
    p.write_text(txt)
    print(name, "written", len(obj))


if __name__ == "__main__":
    assert clean_title("CH 3 NH 3 PbI 3 Cuboid") == "CH₃NH₃PbI₃ Cuboid"
    assert clean_title("a<sub>2</sub>b <i>x</i> Phase 2 Sb 2 I 9") == "a₂b x Phase 2 Sb₂I₉"
    assert clean_title("MA3Sb2I9 at ThinFilm2018, CsPbI3 v2.0") == "MA₃Sb₂I₉ at ThinFilm2018, CsPbI₃ v2.0"
    assert clean_title("ultra-thin P3 polymer and CH3NH3PbI3") == "ultra-thin P3 polymer and CH₃NH₃PbI₃"
    assert clean_title("Ge(2)Sb(2)Te(5) by N-2(+) gas") == "Ge₂Sb₂Te₅ by N₂⁺ gas"
    DATA.mkdir(exist_ok=True)
    pubs, pub_err = refresh("publications.json", publications)
    st, stat_err = stats(len(pubs))
    write("stats.json", st)
    write("_sources.json", {"publications": pub_err, "stats": stat_err})
