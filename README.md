Women have received 70 of the 1,005 Nobel Prize awards to people since 1901, 7%. In the 2020s it has been one in five. This dataset has every Nobel Prize and laureate from 1901 to 2026: who won, in which year and category, their share of the prize and the motivation, the laureate's birth date and place, age at the award and affiliation, and the years each prize was not awarded.

## What stands out

- **One in five awards now goes to a woman.** Women won 3 of 56 awards in the 1900s, none in the 1950s, 13 of 117 in the 2010s and 16 of 82 so far in the 2020s. 69 women have won, Marie Curie twice.
- **Fewest in the sciences.** Of the 70 awards to women, 21 were for peace and 19 for literature, against 14 in medicine, 8 in chemistry, 5 in physics and 3 in economics.
- **1,036 awards to 1,028 laureates.** Five people have won twice (Marie Curie, Linus Pauling, John Bardeen, Frederick Sanger and Barry Sharpless), the Red Cross three times and the UN refugee agency twice. The youngest laureate was 17 and the oldest 97.

## Data

- `data/nobel-awards.csv`: one row per award to a laureate (1,036), with year, category, laureate, gender, share, motivation, status, age at the award, affiliation and country of birth.
- `data/nobel-laureates.csv`: one row per laureate (1,000 people and 28 organisations), with names, gender, birth and death dates, places of birth and number of prizes.
- `data/nobel-prizes.csv`: one row per prize, year and category (688), including the 49 not awarded, with the number of laureates, the prize money in kronor and the top motivation.
- `data/nobel-women-by-decade.csv`: awards to people and to women in each decade.

## Caveats

- **Economics is included.** The Sveriges Riksbank Prize in Economic Sciences in Memory of Alfred Nobel, awarded since 1969, is not one of the original Nobel Prizes but is awarded with them and counted here.
- **Gender is as the Nobel Prize API gives it** (female or male).
- **Countries are in today's borders** in the `_now` columns; the laureates table also has the country of birth as it was named then.
- **Affiliations** are the first listed at the time of the award and are given mainly for the sciences and economics.

## Source and licence

Nobel Prize Outreach, [Nobel Prize API](https://api.nobelprize.org/2.1/laureates) v2.1 (laureates and Nobel Prizes), retrieved 18 December 2026; the responses and the API terms are archived in `archive/`.

CC0 1.0. The [terms of use](https://www.nobelprize.org/about/terms-of-use-for-api-nobelprize-org-and-data-nobelprize-org/) for the API: "The Services are free to use according to the Creative Commons Zero (CC0) license." The terms prevail over CC0 where they conflict and may change: applications "should not deliberately alter or censor the data, or deliberately mislead the end users", and must not use Nobel Prize Outreach's name or trademarks in their titles or logos, or in any way that implies endorsement. The terms encourage citing the API as the source; a suggested credit is Nobel Prize Outreach, nobelprize.org.

Changes made here: the API's nested records flattened into four tables in English, stray spaces trimmed from a few names and places, ages computed from birth years, and the women-by-decade table counted.

## Upkeep

Living, updated monthly. The prizes are announced in October; a GitHub Action (`.github/workflows/update.yml`) runs on the 15th of each month, re-downloads both API lists, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the chart are updated.
