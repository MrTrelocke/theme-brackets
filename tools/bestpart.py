"""Find the "best part" of each song for Quick listen.

1. Apple Music 30-second preview (iTunes Search API), only when title and context clearly match.
2. Otherwise YouTube's "most replayed" heatmap peak (start second of the best 30s window).
Results are cached in the shared cache dict:
  "apple:<kind>|<term>" -> {"u","t","a","c"} or False
  "hm:<videoId>"        -> start seconds (int) or -1
"""
import json, re, threading, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

COVER = re.compile(r"(?i)\b(piano|cover|covers|lullab\w*|karaoke|tribute|music box|8[- ]?bit|chiptune|acoustic|guitar|ukulele|metal|rock version|remix|lofi|lo-fi|instrumental version|cello|violin|harp|kalimba|made famous|in the style|originally performed|re-?recorded|workout|dance version|sped up|slowed|orchestrated|resynthesized|reimagined|arrange[ds]?|arrangement|cinematic|epic version|inspired|collection|anthology|ringtone|marimba|jazz|synthwave|vgm|medley|parody|hit crew|starlite|theme players|tv themes|symphonic|outatime|movie magic|london music works|vitamin string|performs?|restrung|century of|kidzone|geek music|voiceplay|dominik hauser|twenty cent crush|theme from the)\b")
THEME_COVER = re.compile(r"(?i)\b(orchestra|kids|baby|singers|players|band|ensemble|all[- ]stars|tv theme|crew)\b")
LANG = re.compile(r"(?i)\b(portuguese|spanish|espa\u00f1ol|latino|english ver|english version|french|german|italian|russian|acapella|a cappella|tv tunes|saturday morning)\b")
COMP = re.compile(r"(?i)\bvol\.?\s*\d|greatest|best of|nostalgia|hits\b|anime songs|essentials|ultimate|beats\b|sleep|chill|relax")
OFFICIAL = re.compile(r"(?i)original|soundtrack|\bo\.?s\.?t\b|\bscore\b|tv anime|motion picture|television|tv series|animated series")
XMAS = re.compile(r"(?i)christmas|grinch|rudolph|polar express|nightmare before|frosty|santa|snowman|home alone|\belf\b")
NOT_TV = re.compile(r"(?i)motion picture|movie|film|musical|cast|christmas|live in|halloween")


def coll_start(c):
    c = re.sub(r"\([^)]*\)|\[[^\]]*\]|\s-\s(single|ep)\s*$", " ", c or "", flags=re.I)
    return norm(re.sub(r"(?i)^\s*the\s+", "", c))


def coll_core(c):
    c = re.sub(r"\([^)]*\)|\[[^\]]*\]", " ", c or "")
    c = re.split(r"\s[-\u2013\u2014]\s|[:,]", c)[0]
    return norm(re.sub(r"(?i)^\s*the\s+", "", c))


GENERIC = {"theme", "title", "maintheme", "titletheme", "titlescreen", "opening", "intro", "overworld", "maintitle", "themesong"}


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def core(s):
    s = re.sub(r"\([^)]*\)|\[[^\]]*\]", " ", s or "")
    s = re.split(r"[:\-–—]", s)[0] if len(s) > 25 else s
    return norm(s)


def strip_track(t):
    return norm(re.sub(r"\([^)]*\)|\[[^\]]*\]|\s-\s.*$", " ", t or ""))


def title_match(want, track):
    w, t = norm(re.sub(r"\([^)]*\)", " ", want)), strip_track(track)
    if len(w) < 3 or not t:
        return False
    return w == t or (len(w) >= 5 and (w in t or t in w) and min(len(w), len(t)) / max(len(w), len(t)) > 0.8)


class Apple:
    def __init__(self, cache, report, budget_s):
        self.cache, self.report = cache, report
        self.deadline = time.time() + budget_s
        self.last = 0.0
        self.fails = 0
        self.calls = 0

    def search(self, term, country="US"):
        if self.fails >= 6 or time.time() > self.deadline:
            return None
        wait = 3.2 - (time.time() - self.last)
        if wait > 0:
            time.sleep(wait)
        self.last = time.time()
        url = "https://itunes.apple.com/search?" + urllib.parse.urlencode(
            {"term": term[:120], "media": "music", "entity": "song", "limit": 15, "country": country})
        self.calls += 1
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "theme-brackets/1.0 (personal project)"})
            with urllib.request.urlopen(req, timeout=20) as r:
                data = json.load(r)
            self.fails = 0
            return data.get("results") or []
        except Exception as e:
            self.fails += 1
            if self.fails == 6:
                self.report.append(f"APPLE: stopped after repeated errors ({str(e)[:80]})")
            time.sleep(5)
            return None

    def find(self, kind, title, context, hint=""):
        """kind: song (title + movie/game), theme (show theme song), anime (song from YT title + show)."""
        key = f"apple:{kind}|{title}|{context}"
        if key in self.cache:
            return self.cache[key]
        if kind == "theme":
            terms = [f"{context} theme", f"{context} theme song"]
        elif kind == "anime":
            terms = [f"{title} {context}", title]
        else:
            terms = [f"{title} {context}", title]
        result = None
        tried_all = True
        for term in terms:
            rk = f"applesr:{term}"
            if rk in self.cache:
                res = self.cache[rk]
            else:
                res = self.search(term)
                if res is not None:
                    self.cache[rk] = [{k: r.get(k) for k in ("wrapperType", "previewUrl", "trackName", "collectionName", "artistName")} for r in res if r.get("previewUrl")]
            if res is None:
                tried_all = False
                break
            result = self.pick(kind, title, context, res, hint)
            if result:
                break
        if result or tried_all:
            self.cache[key] = result or False
        return result

    def pick(self, kind, title, context, results, hint=""):
        """Strict: only official releases. A cover is worse than no preview."""
        media = re.sub(r"(?i)^the\s+", "", re.sub(r"\([^)]*\)", " ", context or "")).strip()
        mn = norm(media)
        has_year = bool(re.search(r"\((19|20)\d\ds?\)", context or ""))
        best = None
        for r in results:
            if r.get("wrapperType") != "track" or not r.get("previewUrl"):
                continue
            track, coll, artist = r.get("trackName", ""), r.get("collectionName", ""), r.get("artistName", "")
            if COVER.search(track + " " + coll + " " + artist) or LANG.search(track + " " + coll) or (COMP.search(coll) and not OFFICIAL.search(coll)):
                continue
            official = bool(OFFICIAL.search(coll))
            ccore = coll_core(coll)
            if kind == "theme":
                if has_year or len(mn) < 4:
                    continue
                ok = (ccore == mn and not NOT_TV.search(coll) and (official or norm(artist) == mn)) and (
                    re.search(r"(?i)theme|intro|opening|main title", track) or strip_track(track) == mn)
            elif kind == "anime":
                ok = "netflix" not in coll.lower() and title_match(title, track) and mn not in norm(track) and norm(title) not in mn and norm(title) not in ("shippuden", "opening", "ending") and (
                    (len(mn) >= 4 and mn in norm(coll) and official)
                    or (len(norm(artist)) >= 3 and norm(artist) in norm(hint)))
            else:
                generic = norm(title) in GENERIC
                if mn:
                    ok = title_match(title, track) and len(mn) >= 3 and coll_start(coll).startswith(mn) and official and (not generic or "original" in coll.lower())
                else:
                    tn = norm(re.sub(r"(?i)^the\s+", "", title or ""))
                    ok = not generic and strip_track(track) == norm(title) and official and (coll_start(coll).startswith(tn) or XMAS.search(coll))
            if not ok:
                continue
            if "reprise" in track.lower() and "reprise" not in (title or "").lower():
                continue
            score = ("original" in coll.lower()) + ("soundtrack" in coll.lower()) + 2 * (strip_track(track) == norm(re.sub(r"\([^)]*\)", " ", title or "")))
            if best is None or score > best[0]:
                best = (score, r)
        if not best:
            return None
        r = best[1]
        return {"u": r["previewUrl"], "t": r.get("trackName", ""), "a": r.get("artistName", ""), "c": r.get("collectionName", "")}


def best_window(heat, dur):
    if not heat:
        return -1
    starts = sorted({int(h["start_time"]) for h in heat})
    best, best_s = -1.0, 0
    for s in starts:
        if dur and s > dur - 25:
            break
        tot = 0.0
        for h in heat:
            ov = min(h["end_time"], s + 30) - max(h["start_time"], s)
            if ov > 0:
                tot += h["value"] * ov
        if tot > best:
            best, best_s = tot, s
    return int(best_s)


def heatmaps(vids, cache, report, budget_s, workers=4):
    todo = [v for v in dict.fromkeys(vids) if f"hm:{v}" not in cache]
    if not todo:
        return
    deadline = time.time() + budget_s
    lock = threading.Lock()
    tl = threading.local()
    fails = [0]

    def one(v):
        if time.time() > deadline or fails[0] >= 15:
            return
        if not hasattr(tl, "ydl"):
            import yt_dlp
            tl.ydl = yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "skip_download": True, "socket_timeout": 20})
        try:
            info = tl.ydl.extract_info("https://www.youtube.com/watch?v=" + v, download=False, process=False)
            s = best_window(info.get("heatmap"), info.get("duration") or 0)
            with lock:
                cache[f"hm:{v}"] = s
                fails[0] = 0
        except Exception as e:
            msg = str(e)
            with lock:
                if "unavailable" in msg.lower() or "private" in msg.lower():
                    cache[f"hm:{v}"] = -1
                else:
                    fails[0] += 1
                    if fails[0] == 15:
                        report.append(f"HEATMAP: stopped after repeated errors ({msg[:100]})")

    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(one, todo))


SONG_CATS = {"gamesmore", "pixar", "moviesongs", "musicals", "disneysongs", "villains", "renaissance", "vgthemes", "finalboss", "nintendo", "pokebattle", "movies", "xmas"}
THEME_CATS = {"tvthemes", "cartoon80s", "cartoon90s", "cartoon00s", "nick", "cn", "disney", "saturday", "superhero", "toonami", "adult", "pbs", "sitcom", "dub"}


def enrich(groups, cache, report, clean_song, budget_min=45, save=None):
    """groups: list of (kind, items). kind in anime|song|theme|None. Adds item['pv'] and item['hm']."""
    import os
    use_hm = os.environ.get("HEATMAP") == "1"
    apple = Apple(cache, report, budget_min * 60 * (0.55 if use_hm else 0.97))
    pending_hm = []
    for kind, items in groups:
        for it in items:
            pv = None
            if kind == "song" and it.get("title"):
                if it["title"] in ("Theme", "Theme song"):
                    pv = apple.find("song", it.get("media", ""), "")
                else:
                    pv = apple.find("song", it["title"], it.get("media", ""))
            elif kind == "theme":
                pv = apple.find("theme", "", it.get("media", ""))
            elif kind == "anime":
                song = clean_song(it.get("ytTitle", ""), it.get("media", ""))
                if song and len(song) >= 3:
                    pv = apple.find("anime", song, it.get("media", ""), it.get("ytTitle", ""))
            if pv:
                it["pv"] = pv
            if it.get("yt"):
                pending_hm.append(it["yt"][0])
            if save and apple.calls and apple.calls % 25 == 0:
                save()
    if save:
        save()
    if use_hm:
        heatmaps(pending_hm, cache, report, budget_min * 60 * 0.45)
    for kind, items in groups:
        for it in items:
            hm = {}
            for v in it.get("yt", [])[:1]:
                s = cache.get(f"hm:{v}")
                if isinstance(s, int) and s > 0:
                    hm[v] = s
            if hm:
                it["hm"] = hm
    left = sum(1 for k, items in groups for it in items if k and not it.get("pv") and not any(
        isinstance(cache.get(x), bool) or cache.get(x) for x in [f"apple:{k}|{it.get('title','')}|{it.get('media','')}"]))
    return {"apple_calls": apple.calls, "heatmap_missing": left}
