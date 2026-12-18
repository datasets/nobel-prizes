"""Build data/*.csv from the Nobel Prize API files in archive/.

- nobel-prizes.csv: one row per prize (year and category), including years with no award, with the API's top
  motivation (the shared citation, or the note for prizes not awarded).
- nobel-laureates.csv: one row per laureate (person or organisation).
- nobel-awards.csv: one row per award to a laureate (a laureate with two prizes has two rows), with the
  laureate's share, motivation, age at award and first affiliation.
- nobel-women-by-decade.csv: awards to people and to women per decade.

    python3 scripts/build.py
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
en = lambda d, *path: _get(d, path)


def _get(d, path):
    for p in path:
        if not isinstance(d, dict) or p not in d:
            return ""
        d = d[p]
    return d.strip() if isinstance(d, str) else (d if isinstance(d, (int, float)) else "")


def main():
    L = json.loads((ROOT / "archive" / "laureates.json").read_text())["laureates"]
    P = json.loads((ROOT / "archive" / "nobelPrizes.json").read_text())["nobelPrizes"]
    prizes = []
    for p in P:
        prizes.append({
            "year": int(p["awardYear"]), "category": p["category"]["en"],
            "awarded": "true" if p.get("laureates") else "false",
            "laureates": len(p.get("laureates", [])),
            "prize_amount_sek": p.get("prizeAmount", ""), "prize_amount_sek_adjusted": p.get("prizeAmountAdjusted", ""),
            "top_motivation": en(p, "topMotivation", "en"),
        })
    prizes.sort(key=lambda r: (r["year"], r["category"]))

    laureates, awards = [], []
    for l in L:
        org = "orgName" in l
        name = en(l, "orgName", "en") if org else en(l, "knownName", "en")
        birth = l.get("founded" if org else "birth", {})
        laureates.append({
            "laureate_id": int(l["id"]), "name": name, "full_name": "" if org else en(l, "fullName", "en"),
            "type": "organization" if org else "person", "gender": l.get("gender", ""),
            "birth_date": en(birth, "date"), "birth_city": en(birth, "place", "city", "en"),
            "birth_country": en(birth, "place", "country", "en"), "birth_country_now": en(birth, "place", "countryNow", "en"),
            "death_date": en(l, "death", "date"), "prizes": len(l["nobelPrizes"]),
            "wikidata_id": en(l, "wikidata", "id"),
        })
        for p in l["nobelPrizes"]:
            aff = (p.get("affiliations") or [{}])[0]
            year = int(p["awardYear"])
            bdate = en(birth, "date")
            age = year - int(bdate[:4]) if (not org and bdate[:4].isdigit() and bdate[:4] != "0000") else ""
            awards.append({
                "year": year, "category": p["category"]["en"], "laureate_id": int(l["id"]), "name": name,
                "type": "organization" if org else "person", "gender": l.get("gender", ""),
                "share": p.get("portion", ""), "motivation": en(p, "motivation", "en"),
                "prize_status": p.get("prizeStatus", ""), "age_at_award": age,
                "affiliation": en(aff, "name", "en"), "affiliation_country_now": en(aff, "countryNow", "en"),
                "birth_country_now": en(birth, "place", "countryNow", "en"),
            })
    laureates.sort(key=lambda r: r["laureate_id"])
    awards.sort(key=lambda r: (r["year"], r["category"], r["laureate_id"]))
    decades = {}
    for a in awards:
        if a["type"] != "person":
            continue
        d = decades.setdefault(a["year"] // 10 * 10, {"decade": f"{a['year'] // 10 * 10}s", "awards_to_people": 0, "awards_to_women": 0})
        d["awards_to_people"] += 1
        d["awards_to_women"] += a["gender"] == "female"
    by_decade = [dict(v, women_pct=round(100 * v["awards_to_women"] / v["awards_to_people"], 1)) for k, v in sorted(decades.items())]
    (ROOT / "data").mkdir(exist_ok=True)
    for fname, rows in (("nobel-prizes.csv", prizes), ("nobel-laureates.csv", laureates), ("nobel-awards.csv", awards),
                        ("nobel-women-by-decade.csv", by_decade)):
        with open(ROOT / "data" / fname, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(fname, len(rows))


if __name__ == "__main__":
    main()
