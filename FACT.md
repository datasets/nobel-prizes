# Fact check: nobel-prizes

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks in `archive/laureates.json`: 1,028 laureates (28 with orgName); for each laureate's nobelPrizes, count awards: 1,036 in all, 1,005 to people, 70 to people with gender "female" (69 distinct, Marie Curie twice); by category for women: Peace 21, Literature 19, Physiology or Medicine 14, Chemistry 8, Physics 5, Economic Sciences 3; by decade for women: 1950s 0, 2010s 13 of 117, 2020s 16 of 82. `archive/nobelPrizes.json`: 688 prizes, 49 with no laureates. Youngest: Malala Yousafzai (2014, born 1997); oldest: John B. Goodenough (2019, born 1922).

Claims not in the data: the licence (archived API terms).
