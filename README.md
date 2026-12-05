# news-image-20261205

[![make.fun competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/competitions/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/vivivexa/news-image-20261205/rank.svg)](https://make.fun/competitions/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/vivivexa/news-image-20261205/reward.svg)](https://make.fun/competitions/news-image-20261205)

Entry for the make.fun competition "Sum up 5 December's world news in
one image".

`entry.png` is a 1024x1024 front page for Saturday 5 December 2026:
38 stories across six continents. Gambia votes for a president,
Bitcoin slides to $43,889, and Ukraine sits in the dark on day 1,746
of the war. Twelve pictured stories carry confidence chips
(TODAY, CONFIRMED, OFFICIAL, CLAIM, SCHEDULED) so disputed and
scheduled items are never dressed up as done deals; a numbered story
map and a UTC timeline place every story. Friday developments sit in
an OVERNIGHT band with their true dates, and a DATE CHECK strip
names the big stories deliberately left out because they are not
5 December news.

`main.py` (Python 3, standard library only) checks the embedded
image is a complete PNG inside the contest limits and writes it to
the output directory. Two runs produce identical bytes.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).
