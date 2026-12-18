"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
CATS = ["Chemistry", "Economic Sciences", "Literature", "Peace", "Physics", "Physiology or Medicine"]
CAT = F("category", "string", "Prize category (Economic Sciences is the Sveriges Riksbank Prize in Economic Sciences in Memory of Alfred Nobel, from 1969).", constraints={"enum": CATS})
pkg = {
    "name": "nobel-prizes",
    "title": "Nobel Prizes and Laureates since 1901",
    "description": "Women have received 70 of the 1,005 Nobel Prize awards to people since 1901, 7%, but one in five in the 2020s. Every Nobel Prize and laureate from 1901 to 2026: year, category, laureates, shares, motivations, birth dates and places, ages and affiliations, from the Nobel Prize API. Updated monthly.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "Nobel Prize winners list", "Nobel laureates dataset", "Nobel Prize by year and category", "women Nobel Prize winners",
        "Nobel Prize physics chemistry medicine", "Nobel Peace Prize laureates", "Nobel Prize literature winners",
        "Nobel economics laureates", "age of Nobel laureates", "Nobel Prize by country", "Nobel Prize CSV", "Nobel Prize 2026",
    ],
    "licenses": [{"name": "CC0-1.0", "title": "Nobel Prize Outreach terms of use for api.nobelprize.org: \"The Services are free to use according to the Creative Commons Zero (CC0) license\"",
                  "path": "https://www.nobelprize.org/about/terms-of-use-for-api-nobelprize-org-and-data-nobelprize-org/"}],
    "sources": [
        {"title": "Nobel Prize Outreach, Nobel Prize API v2.1: laureates", "path": "https://api.nobelprize.org/2.1/laureates?limit=5000"},
        {"title": "Nobel Prize Outreach, Nobel Prize API v2.1: Nobel Prizes", "path": "https://api.nobelprize.org/2.1/nobelPrizes?limit=5000"},
        {"title": "Terms of use for api.nobelprize.org", "path": "https://www.nobelprize.org/about/terms-of-use-for-api-nobelprize-org-and-data-nobelprize-org/"},
    ],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 400,
               "gate": {"resources": {"nobel-awards": {"minRows": 1000, "key": ["year", "category", "laureate_id"], "maxKeyLoss": 0}}}},
    "resources": [
        {"path": "data/nobel-awards.csv", "name": "nobel-awards", "title": "Every Nobel Prize award to a laureate, 1901 to 2026",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("year", "integer", "Award year."), CAT,
             F("laureate_id", "integer", "Nobel Prize API laureate id (links to nobel-laureates)."),
             F("name", "string", "Laureate's known name, or the organisation's name."),
             F("type", "string", "person or organization.", constraints={"enum": ["person", "organization"]}),
             F("gender", "string", "female or male for people, as the Nobel Prize API gives it; blank for organisations."),
             F("share", "string", "The laureate's share of the prize: 1, 1/2, 1/3 or 1/4."),
             F("motivation", "string", "The prize motivation (citation), in English."),
             F("prize_status", "string", "received, declined (Sartre 1964, Le Duc Tho 1973) or restricted (Pasternak 1958, forced to decline), as the Nobel Prize API marks it."),
             F("age_at_award", "integer", "Age in the award year (award year minus birth year); blank for organisations."),
             F("affiliation", "string", "First affiliation at the time of the award, where given (mostly the sciences and economics)."),
             F("affiliation_country_now", "string", "Country of that affiliation, in today's borders."),
             F("birth_country_now", "string", "Laureate's country of birth in today's borders (for organisations, where founded)."),
         ], "primaryKey": ["year", "category", "laureate_id"]}},
        {"path": "data/nobel-laureates.csv", "name": "nobel-laureates", "title": "Every Nobel laureate (person or organisation)",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("laureate_id", "integer", "Nobel Prize API laureate id."),
             F("name", "string", "Known name, or the organisation's name."),
             F("full_name", "string", "Full name (people only)."),
             F("type", "string", "person or organization.", constraints={"enum": ["person", "organization"]}),
             F("gender", "string", "female or male for people; blank for organisations."),
             F("birth_date", "string", "Birth date (YYYY-MM-DD; month and day 00 where unknown), or founding date for organisations."),
             F("birth_city", "string", "Place of birth (or founding) as it was named then."),
             F("birth_country", "string", "Country of birth as it was then."),
             F("birth_country_now", "string", "Country of birth in today's borders."),
             F("death_date", "string", "Date of death, where applicable."),
             F("prizes", "integer", "Number of Nobel Prizes (Marie Curie, Linus Pauling, John Bardeen, Frederick Sanger and Barry Sharpless have two; the Red Cross three; UNHCR two)."),
             F("wikidata_id", "string", "Wikidata identifier."),
         ], "primaryKey": ["laureate_id"]}},
        {"path": "data/nobel-prizes.csv", "name": "prizes-by-year-and-category", "title": "Every Nobel Prize (year and category), including years not awarded",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("year", "integer", "Award year."), CAT,
             F("awarded", "boolean", "False in years when the prize was not awarded."),
             F("laureates", "integer", "Number of laureates sharing the prize."),
             F("prize_amount_sek", "integer", "Prize money in Swedish kronor in that year."),
             F("prize_amount_sek_adjusted", "integer", "Prize money adjusted to today's kronor, as the Nobel Prize API gives it."),
             F("top_motivation", "string", "The Nobel Prize API's top motivation: a citation shared by the laureates, or the note for prizes not awarded."),
         ], "primaryKey": ["year", "category"]}},
        {"path": "data/nobel-women-by-decade.csv", "name": "nobel-women-by-decade", "title": "Nobel Prizes awarded to people and to women, by decade",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("decade", "string", "Decade (1900s = 1901-1909; 2020s = 2020-2026 so far)."),
             F("awards_to_people", "integer", "Awards to people (not organisations) in the decade."),
             F("awards_to_women", "integer", "Of which to women."),
             F("women_pct", "number", "Women's share of awards to people, percent, 1 decimal."),
         ], "primaryKey": ["decade"]}},
    ],
    "views": [{
        "name": "women-share-by-decade",
        "title": "Women have received 7% of Nobel Prize awards since 1901, but one in five in the 2020s",
        "description": "Share of Nobel Prize awards to people that went to women, by decade, all six categories. None in the 1950s; 16 of 82 in 2020-2026.",
        "resourceName": "nobel-women-by-decade",
        "specType": "plot",
        "spec": {
            "height": 320, "marginLeft": 50,
            "x": {"label": None},
            "y": {"grid": True, "label": "Awards to women (% of awards to people)"},
            "marks": [{"type": "barY", "x": "decade", "y": "women_pct", "fill": "#111827"}],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
