"""Download every Nobel Prize and laureate from the Nobel Prize API (v2.1) into archive/.

archive/laureates.json and archive/nobelPrizes.json, saved with sorted keys so unchanged data gives unchanged files.
Fails loudly on an HTTP error or if the API returns fewer records than it says exist.

    python3 scripts/fetch.py
"""
import json, pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
URLS = {
    "laureates.json": ("https://api.nobelprize.org/2.1/laureates?limit=5000", "laureates"),
    "nobelPrizes.json": ("https://api.nobelprize.org/2.1/nobelPrizes?limit=5000", "nobelPrizes"),
}


def main():
    for name, (url, key) in URLS.items():
        req = urllib.request.Request(url, headers={"User-Agent": "datahub.io data bot"})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = json.loads(r.read())
        n, total = len(data[key]), data["meta"]["count"]
        if n != total or n < 600:
            raise SystemExit(f"{name}: got {n} of {total}")
        data.pop("links", None)
        (ROOT / "archive" / name).write_text(json.dumps(data, indent=1, sort_keys=True, ensure_ascii=False) + "\n")
        print("fetched", name, n)


if __name__ == "__main__":
    main()
