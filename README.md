# mochi-kindle

Mochi's growth, published nightly for a Kindle e-ink display.

`mochi.txt` is one line: `xp|form|last_checkin_unix|evolved_day|stage|seen_ms`

- **xp**: one level per check-in in the Mochi app
- **stage**: 1 Seed, 2 Sprout, 3 Leafling, 4 Bud, 5 Bloom, 6 Grove (never goes down)
- **form**: chosen at Bud from the most-logged pillars: hearth, sprint, artist or scholar

Only these numbers are published. No check-in text ever goes in this repository.

`grow.py` works out the next line from the Mochi app's saved data and the previous line.
