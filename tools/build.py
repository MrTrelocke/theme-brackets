"""Resolve the song lists in spec.py into playable data files.

Anime -> AnimeThemes API (TV-size audio). Everything else -> YouTube search via yt-dlp.
Results are cached in data/cache.json so later runs only look up new songs.
Writes site/data/index.json, site/data/<category>.json and data/report.txt.
"""
import json, os, re, sys, time, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(__file__))
import spec
import years_yt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE_PATH = os.path.join(ROOT, "data", "cache.json")
OUT = os.path.join(ROOT, "site", "data")
AT = "https://api.animethemes.moe"
os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.dirname(CACHE_PATH), exist_ok=True)

try:
    cache = json.load(open(CACHE_PATH))
except Exception:
    cache = {}
report = []
_last = [0.0]


def save_cache():
    json.dump(cache, open(CACHE_PATH, "w"), indent=0, ensure_ascii=False, sort_keys=True)


def at_get(path):
    wait = 0.75 - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()
    req = urllib.request.Request(AT + path, headers={"User-Agent": "theme-brackets/1.0 (personal project)", "Accept": "application/json"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(20)
                continue
            if e.code == 404:
                return None
            time.sleep(3)
        except Exception:
            time.sleep(3)
    return None


INCLUDE = "animethemes.song.artists,animethemes.animethemeentries.videos.audio,images"


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def find_anime(query):
    """Return full anime object for a search query (cached)."""
    key = "anime:" + query
    if key in cache:
        slug = cache[key]
        if not slug:
            return None
    else:
        slug = None
        # exact name match first
        res = at_get("/anime?filter[name]=" + urllib.parse.quote(query) + "&fields[anime]=slug,name")
        if res and res.get("anime"):
            slug = res["anime"][0]["slug"]
        if not slug:
            res = at_get("/search?q=" + urllib.parse.quote(query) + "&fields[search]=anime&fields[anime]=slug,name")
            hits = ((res or {}).get("search") or {}).get("anime") or []
            if hits:
                exact = [h for h in hits if norm(h["name"]) == norm(query)]
                slug = (exact or hits)[0]["slug"]
        cache[key] = slug
        if not slug:
            return None
    fkey = "animefull:" + slug
    if fkey not in cache:
        res = at_get("/anime/" + slug + "?include=" + INCLUDE)
        cache[fkey] = slim_anime(res["anime"]) if res and res.get("anime") else None
    return cache[fkey]


def slim_anime(a):
    img = None
    for im in a.get("images") or []:
        if im.get("facet") in ("Large Cover", "Small Cover"):
            img = im.get("link")
            if im.get("facet") == "Large Cover":
                break
    themes = []
    for t in a.get("animethemes") or []:
        audio = None
        for ent in t.get("animethemeentries") or []:
            vids = ent.get("videos") or []
            # prefer creditless, no lyrics, highest version 1
            vids = sorted(vids, key=lambda v: (not v.get("nc"), bool(v.get("lyrics")), bool(v.get("subbed"))))
            for v in vids:
                au = v.get("audio")
                if au and au.get("link"):
                    audio = au["link"]
                    break
            if audio:
                break
        song = t.get("song") or {}
        artists = ", ".join(x.get("name", "") for x in song.get("artists") or [])
        themes.append({"slug": t.get("slug"), "type": t.get("type"), "seq": t.get("sequence"),
                       "title": song.get("title") or "", "artist": artists, "audio": audio})
    return {"slug": a["slug"], "name": a["name"], "year": a.get("year"), "img": img, "themes": themes}


NOISE = re.compile(r"(?i)^(creditless|clean|textless|nc ?op|nc ?ed|non ?credit|4k|uhd|hd|1080p|60 ?fps|full|tv ?size|official|opening|ending|op|ed|\d+|\W+|\s+)+$")


def _similar(a, b):
    import difflib
    a, b = norm(a), norm(b)
    return bool(a) and (a in b or b in a or difflib.SequenceMatcher(None, a, b[:len(a) + 3]).ratio() > 0.75)


def clean_song(yt_title, display):
    t = yt_title or ""
    for m in re.finditer(r'["\u201c\u300c\u300e]([^"\u201d\u300d\u300f]{2,60})["\u201d\u300d\u300f]', t):
        seg = m.group(1).strip()
        if not NOISE.match(seg) and norm(seg) != norm(display) and not re.search(r"[\u3040-\u30ff\u4e00-\u9fff]{6,}", seg):
            return seg
    t = re.sub(r'["\u201c\u300c\u300e][^"\u201d\u300d\u300f]*["\u201d\u300d\u300f]', " ", t)
    for pat in [r"\[[^\]]*\]", r"\([^)]*\)", r"(?i)\b(creditless|clean|textless|non ?credit|nc ?op|nc ?ed|4k|uhd|1080p|2160p|60 ?fps|24 ?fps|hd|full|tv ?size|official|ver\.?|version|blu-?ray|remastered)\b",
                r"(?i)\b(opening|ending|op|ed)\s*[#.\u2116]?\s*\d*\b", r"(?i)season\s*\d+", r"(?i)\bv\d\b", r"(?i)" + re.escape(display)]:
        t = re.sub(pat, " ", t)
    parts = [p.strip(" -|:\u30fb/,.") for p in re.split(r"[|/\u2013\u2014-]", t)]
    parts = [p for p in parts if len(p) > 1 and not NOISE.match(p) and not _similar(p, display)]
    return (parts[0] if parts else "")[:60]


def anime_item(display, query, slug, tags="", strict=False):
    kind, num = slug[:2], slug[2:] or "1"
    word = "Opening" if kind == "OP" else "Ending"
    q = query or f"{display} {word} {num} creditless"
    cands = yt_search(q, 45, 150, want=num if strict else None)
    if not cands:
        report.append(f"ANIME NO RESULTS: {display} {slug}")
        return None
    year = spec.YEARS.get(f"{display}|{slug}") or spec.YEARS.get(display)
    return {"id": "a-" + norm(display)[:40] + "-" + slug.lower(), "src": "yt", "yt": [c["id"] for c in cands],
            "ytTitle": cands[0]["t"], "_c": [[c["id"], c["t"]] for c in cands], "media": display, "title": "",
            "artist": "", "tag": f"{word} {num}", "year": year, "tags": tags}


def parse_anime(block, has_tags=True):
    out = []
    for line in block.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 3:
            continue
        out.append((parts[0], parts[4] if len(parts) > 4 and parts[4] else "", parts[2], parts[3] if len(parts) > 3 else ""))
    return out


# ---------- YouTube ----------
import threading
from concurrent.futures import ThreadPoolExecutor
_tl = threading.local()
START = time.time()
BUDGET = float(os.environ.get("BUDGET_MIN", "70")) * 60
_lock = threading.Lock()


def yt_search(query, lo, hi, want=None):
    key = f"yt:{query}" + (f"#n{want}" if want else "")
    if key in cache and cache[key] is not None:
        return cache[key]
    if time.time() - START > BUDGET:
        return None
    if not hasattr(_tl, "ydl"):
        import yt_dlp
        _tl.ydl = yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "extract_flat": True, "skip_download": True, "noplaylist": True, "socket_timeout": 20})
    try:
        info = _tl.ydl.extract_info("ytsearch8:" + query, download=False)
    except Exception as e:
        with _lock:
            report.append(f"YT ERROR: {query}: {str(e)[:120]}")
        return None
    cands = []
    for e in info.get("entries") or []:
        d = e.get("duration") or 0
        if e.get("id") and (d == 0 or lo <= d <= hi):
            cands.append({"id": e["id"], "t": (e.get("title") or "")[:90], "d": int(d)})
    # if nothing in range, fall back to the top results
    if not cands:
        cands = [{"id": e["id"], "t": (e.get("title") or "")[:90], "d": int(e.get("duration") or 0)} for e in (info.get("entries") or [])[:3] if e.get("id")]
    if want:
        def num_ok(c):
            nums = re.findall(r"(?i)(?:op|opening)\s*[#.]?\s*0*(\d+)", c["t"])
            return 0 if want in nums else (2 if nums else 1)
        cands.sort(key=num_ok)
        cands = [c for c in cands if num_ok(c) < 2]
    cands = cands[:4]
    with _lock:
        cache[key] = cands
    return cands


RANGES = {"theme song intro": (15, 200), "English opening theme": (20, 200), "intro": (15, 200),
          "intro theme": (15, 200), "commercial jingle": (8, 120)}


def yt_items(cid, suffix, block):
    lo, hi = RANGES.get(suffix, (30, 480))
    items, todo = [], []
    for line in block.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if "|" in line:
            label, query = [p.strip() for p in line.split("|", 1)]
        else:
            label, query = line, f"{line} {suffix}".strip()
        media, title = label, ""
        if " - " in label:
            media, title = [p.strip() for p in label.split(" - ", 1)]
        if cid in ("disneysongs", "villains", "renaissance") and " - " in label:
            if "|" not in line:
                query = f"{title} {media} song"
        elif cid in ("disneysongs", "villains", "renaissance"):
            movie = DISNEY.get(label)
            media, title = (movie or "Disney"), label
            if "|" not in line:
                query = f"{label} {movie or 'Disney'} song"
        if cid == "wrestling":
            title = title or "Entrance theme"
        if cid == "sports":
            title = title or "Theme"
        if cid in ("cartoon80s", "cartoon90s", "cartoon00s", "cartoon10s", "kidslive", "nick", "cn", "disney", "saturday", "superhero", "pbs", "adult", "sitcom", "toonami", "tvthemes"):
            title = title or "Theme song"
        if cid == "dub":
            title = title or "English opening"
        if cid == "jingles":
            title = title or "Jingle"
        todo.append((label, query, media, title))
    with ThreadPoolExecutor(6) as ex:
        results = list(ex.map(lambda t: yt_search(t[1], lo, hi), todo))
    for (label, query, media, title), cands in zip(todo, results):
        if not cands:
            report.append(f"YT NO RESULTS: [{cid}] {label}")
            continue
        items.append({"id": "yt-" + norm(label)[:40], "src": "yt", "yt": [c["id"] for c in cands],
                      "ytTitle": cands[0]["t"], "_c": [[c["id"], c["t"]] for c in cands], "media": media, "title": title or "Theme", "artist": "", "year": years_yt.YEARS.get(media)})
    return items


DISNEY = {
 "Let It Go": "Frozen", "Circle of Life": "The Lion King", "Hakuna Matata": "The Lion King",
 "Under the Sea": "The Little Mermaid", "Part of Your World": "The Little Mermaid", "A Whole New World": "Aladdin",
 "Friend Like Me": "Aladdin", "Prince Ali": "Aladdin", "Be Our Guest": "Beauty and the Beast",
 "Beauty and the Beast": "Beauty and the Beast", "Colors of the Wind": "Pocahontas", "Reflection": "Mulan",
 "I'll Make a Man Out of You": "Mulan", "Go the Distance": "Hercules", "Zero to Hero": "Hercules",
 "You'll Be in My Heart": "Tarzan", "Two Worlds": "Tarzan", "Can You Feel the Love Tonight": "The Lion King",
 "I Just Can't Wait to Be King": "The Lion King", "Be Prepared": "The Lion King", "You've Got a Friend in Me": "Toy Story",
 "When Will My Life Begin": "Tangled", "I See the Light": "Tangled", "How Far I'll Go": "Moana", "You're Welcome": "Moana",
 "Shiny": "Moana", "We Don't Talk About Bruno": "Encanto", "Surface Pressure": "Encanto", "Into the Unknown": "Frozen II",
 "Show Yourself": "Frozen II", "Do You Want to Build a Snowman?": "Frozen", "For the First Time in Forever": "Frozen",
 "Remember Me (Coco)": "Coco", "Un Poco Loco": "Coco", "Try Everything": "Zootopia", "Almost There": "The Princess and the Frog",
 "Dig a Little Deeper": "The Princess and the Frog", "Friends on the Other Side": "The Princess and the Frog",
 "The Bare Necessities": "The Jungle Book", "I Wan'na Be Like You": "The Jungle Book", "Chim Chim Cher-ee": "Mary Poppins",
 "Supercalifragilisticexpialidocious": "Mary Poppins", "A Spoonful of Sugar": "Mary Poppins", "Bibbidi-Bobbidi-Boo": "Cinderella",
 "When You Wish Upon a Star": "Pinocchio", "Heigh-Ho": "Snow White and the Seven Dwarfs", "Once Upon a Dream": "Sleeping Beauty",
 "Kiss the Girl": "The Little Mermaid", "Poor Unfortunate Souls": "The Little Mermaid", "Gaston": "Beauty and the Beast",
 "Belle": "Beauty and the Beast", "Mother Knows Best": "Tangled", "I've Got a Dream": "Tangled",
 "Hellfire": "The Hunchback of Notre Dame", "Out There": "The Hunchback of Notre Dame", "Arabian Nights": "Aladdin",
 "Strangers Like Me": "Tarzan", "Son of Man": "Tarzan", "A Girl Worth Fighting For": "Mulan", "Honor to Us All": "Mulan",
 "I Won't Say (I'm in Love)": "Hercules", "Hawaiian Roller Coaster Ride": "Lilo & Stitch", "This Wish": "Wish",
 "Waiting on a Miracle": "Encanto", "Mine, Mine, Mine": "Pocahontas", "Savages": "Pocahontas",
 "Prince Ali (Reprise)": "Aladdin", "Cruella De Vil": "101 Dalmatians", "Trust in Me": "The Jungle Book",
 "The Mob Song": "Beauty and the Beast", "Oogie Boogie's Song": "The Nightmare Before Christmas",
 "My Lullaby (The Lion King II)": "The Lion King II", "You're Only Second Rate": "The Return of Jafar",
 "Rotten to the Core": "Descendants", "What's My Name (Descendants 2)": "Descendants 2", "Evil Like Me": "Descendants",
 "This Is the Thanks I Get?!": "Wish", "Gaston (Reprise)": "Beauty and the Beast", "Mother Knows Best (Reprise)": "Tangled",
 "Perfect World (Emperor's New Groove)": "The Emperor's New Groove", "Heffalumps and Woozles": "Winnie the Pooh",
 "Something There": "Beauty and the Beast", "Just Around the Riverbend": "Pocahontas",
 "The Bells of Notre Dame": "The Hunchback of Notre Dame", "God Help the Outcasts": "The Hunchback of Notre Dame",
}


def resolve_collisions(lists):
    """Two different songs must not share a video. The one whose name fits the video title keeps it;
    the other moves to its next candidate whose title names it, or is dropped."""
    by_id = {}
    for lst in lists:
        for it in lst:
            by_id.setdefault(it["id"], []).append(it)
    def fit(it, title):
        t, m = norm(title), norm(it["media"])
        sc = len(m) if m and m in t else 0
        num = re.search(r"\d+", it.get("tag") or "")
        if num and re.search(r"(?i)\b(op|opening|ed|ending)\s*0*" + num.group() + r"\b", title):
            sc += 5
        return sc
    medias = {norm(o[0]["media"]) for o in by_id.values()}
    def ok_cand(it, title):
        m, t = norm(it["media"]), norm(title)
        if not m or m not in t or any(x in t for x in medias if x != m and m in x):
            return False
        num = re.search(r"\d+", it.get("tag") or "")
        other = re.search(r"(?i)\b(?:op|opening|ed|ending)\s*0*(\d+)\b", title)
        return not (num and other and other.group(1) != num.group())
    dropped = set()
    for _ in range(6):
        owner, changed = {}, False
        for iid, objs in by_id.items():
            if iid in dropped or not objs[0].get("yt"):
                continue
            v = objs[0]["yt"][0]
            if v in owner:
                a, b = by_id[owner[v]][0], objs[0]
                title = a["ytTitle"]
                loser = b if fit(a, title) >= fit(b, title) else a
                if loser is a:
                    owner[v] = iid
                lid = loser["id"]
                rest = [c for c in loser.get("_c", []) if c[0] != v and ok_cand(loser, c[1])]
                if rest:
                    for o in by_id[lid]:
                        o["yt"] = [c[0] for c in rest]; o["ytTitle"] = rest[0][1]; o["_c"] = rest
                    report.append(f"VIDEO CLASH: {lid} moved to {rest[0][0]} ({rest[0][1][:70]})")
                else:
                    dropped.add(lid)
                    report.append(f"VIDEO CLASH: dropped {lid} (shared {v} with {owner[v]}: {title[:60]})")
                changed = True
            else:
                owner[v] = iid
        if not changed:
            break
    for lst in lists:
        lst[:] = [i for i in lst if i["id"] not in dropped]


def main():
    # anime pools
    pools = {"ops": [], "eds": []}
    for d, q, s, t in parse_anime(spec.ANIME_OPS):
        it = anime_item(d, q, s, t)
        if it:
            pools["ops"].append(it)
    save_cache()
    for d, q, s, t in parse_anime(spec.ANIME_EDS):
        it = anime_item(d, q, s, t)
        if it:
            pools["eds"].append(it)
    save_cache()

    series_items = {}
    for key, shows in spec.SERIES_OPS.items():
        series_items[key] = [it for show, n in shows for k in range(1, n + 1)
                             if (it := anime_item(show, f"{show} Opening {k} creditless", f"OP{k}", strict=True))]
        save_cache()

    yt_cats = {}
    for cid, (name, suffix, block) in spec.YT.items():
        yt_cats[cid] = yt_items(cid, suffix, block)
        save_cache()

    resolve_collisions([pools["ops"], pools["eds"], *series_items.values()])
    for lst in yt_cats.values():
        resolve_collisions([lst])

    # best part for Quick listen (Apple previews, then YouTube most-replayed).
    # Paused for now: set APPLE_PREVIEWS = True in spec.py to bring it back (cache is kept).
    if not getattr(spec, "APPLE_PREVIEWS", False):
        bp = "BEST PART: Apple previews switched off (spec.APPLE_PREVIEWS = False)"
    else:
        import bestpart
        kind_of = lambda c: "song" if c in bestpart.SONG_CATS else "theme" if c in bestpart.THEME_CATS else None
        groups = [(kind_of(c), v) for c, v in yt_cats.items() if kind_of(c) == "song"]
        groups += [("anime", pools["ops"]), ("anime", pools["eds"])] + [("anime", v) for v in series_items.values()]
        groups += [(kind_of(c), v) for c, v in yt_cats.items() if kind_of(c) != "song"]
        info = bestpart.enrich(groups, cache, report, clean_song, budget_min=float(os.environ.get("BEST_MIN", "95")), save=save_cache)
        allit = {i["id"]: i for _, v in groups for i in v}
        n_pv = sum(1 for i in allit.values() if i.get("pv"))
        n_hm = sum(1 for i in allit.values() if not i.get("pv") and i.get("hm"))
        bp = (f"BEST PART: {n_pv} Apple previews, {n_hm} most-replayed starts, {len(allit) - n_pv - n_hm} from 0:00 "
              f"(of {len(allit)}); {info['heatmap_missing']} songs still to check; {info['apple_calls']} Apple calls this run")
    save_cache()

    index = []
    for cid, name, group, kind, p in spec.CATEGORIES:
        if kind == "anime":
            items = [i for i in (pools["ops"] + pools["eds"] if p["pool"] == "all" else pools[p["pool"]])
                     if ("tag" not in p or p["tag"] in (i.get("tags") or ""))
                     and ("years" not in p or (i.get("year") and p["years"][0] <= i["year"] <= p["years"][1]))]
        elif kind == "series":
            items = [i for k in p["series"] for i in series_items.get(k, [])]
        elif kind == "union":
            seen, items = set(), []
            for k in p.get("anime", []):
                for i in pools[k]:
                    if i["id"] not in seen:
                        seen.add(i["id"]); items.append(i)
            for k in (list(yt_cats) if p["of"] == "*" else p["of"]):
                for i in yt_cats.get(k, []):
                    if i["id"] not in seen:
                        seen.add(i["id"]); items.append(i)
        else:
            items = list(yt_cats.get(cid, []))
            name = spec.YT[cid][0]
            for other, only in p.get("plus", []):
                items += [i for i in yt_cats.get(other, []) if only is None or i["media"] in only]
        # de-dupe by id, by video, and by show + song name; optional per-movie cap
        seen, seenv, uniq, per = set(), set(), [], {}
        for i in items:
            v = (i.get("yt") or [None])[0]
            sk = None
            if i["id"].startswith("yt-"):
                sk = "k:" + norm(i["media"]) + "|" + norm(re.sub(r"\s*\(.*?\)", "", i.get("title") or ""))
            if i["id"] in seen or (v and v in seenv) or (sk and sk in seen):
                continue
            if p.get("cap") and i["id"].startswith("yt-"):
                m = norm(i["media"])
                if per.get(m, 0) >= p["cap"]:
                    continue
                per[m] = per.get(m, 0) + 1
            seen.add(i["id"]); uniq.append(i)
            if sk:
                seen.add(sk)
            if v:
                seenv.add(v)
        if len(uniq) < 4:
            report.append(f"CATEGORY TOO SMALL, skipped: {cid} ({len(uniq)})")
            continue
        uniq = [{k: v for k, v in i.items() if k != "_c"} for i in uniq]
        json.dump({"id": cid, "name": name, "group": group, "items": uniq},
                  open(os.path.join(OUT, cid + ".json"), "w"), ensure_ascii=False)
        index.append({"id": cid, "name": name, "group": group, "count": len(uniq),
                      "src": "yt"})
    json.dump({"built": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "categories": index},
              open(os.path.join(OUT, "index.json"), "w"), ensure_ascii=False)
    save_cache()
    summary = [f"{c['id']}: {c['count']}" for c in index]
    open(os.path.join(ROOT, "data", "report.txt"), "w").write(
        bp + "\n\nCATEGORIES\n" + "\n".join(summary) + "\n\nPROBLEMS (" + str(len(report)) + ")\n" + "\n".join(report) + "\n")
    print("\n".join(summary))
    print(bp)
    print(f"{len(report)} problems")


if __name__ == "__main__":
    main()
