# Theme Brackets

Head-to-head bracket game for theme songs: anime openings and endings, cartoon intros, game music, Disney, sitcoms and more.

Play it at https://mrtrelocke.github.io/theme-brackets/

- Song lists live in `tools/spec.py`.
- On every push, GitHub Actions runs `tools/build.py`, which finds each song (AnimeThemes for anime, YouTube for the rest), caches the results in `data/cache.json`, writes `data/report.txt`, and deploys the site.
