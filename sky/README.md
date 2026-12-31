# The days at verse 48 of the Sphere, calculated

Nīlakaṇṭha gives the days on which Parameśvara and he saw eclipses and meetings of planets. Here is what the sky did on those days, over the mouth of the river Nilā (75.97° E, 10.85° N) and over Gokarṇa (74.32° E, 14.54° N). The table with the words of the text beside it is [observations.tsv](../observations.tsv).

- `fetch.py` asks [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) (ephemeris DE441), one request at a time, for the apparent places of the Sun, the Moon, and the planets, and keeps the answers in a folder `jpl/`. The answers are not here; the program fetches them again in about two minutes.
- `table.py` calculates the eclipses and the distances of the planets from them.
- `shadows.py` turns the shadows of the text into heights, for a man of 6½ and of 7 of his own feet, and says how many minutes they are away from the calculated beginning or end.
- `meetings.py` gives the risings and settings, the moments of equal longitude, the times behind the Moon, and the weekdays.
- `path1467.py` looks where the eclipse of 6 March 1467 was total.
- `results.txt` has what the four programs print, `results.json` the numbers of `table.py`.

Day 0 of the Kali count is Friday, 18 February 3102 BC. The hours are local mean time.

Three numbers are not those of the print: 1,652,000 (print 165,201), 1,652,783 (print 1,657,783), and 1,673,851 (print 1,678,851). The places of the planets on the last two days as they are printed are calculated as well.

Programs by Claude Opus 5.6 (Anthropic) at effort max, 31 December 2026.
