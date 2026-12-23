"""Turn the raw snapshot CSVs (each with its own columns) into one long table.

Run from the repo root:  python3 analysis/normalize.py
Writes data/snapshots/metrics_long.csv with columns:
  snapshot, platform, video_id, metric, value
video_id is the video number (int) or "channel" for channel totals.
Also writes data/snapshots/retention_long.csv (snapshot, platform, video_id,
second, pct_remaining) from data/raw/retention_*.csv.
"""
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"


def vid(s):
    m = re.match(r"#(\d+)", str(s))
    if m:
        return int(m.group(1))
    return "channel" if "CHANNEL" in str(s) else None


def pct(s):
    m = re.search(r"(-?\d+(?:\.\d+)?)\s*%", str(s))
    return float(m.group(1)) if m else None


def num(s):
    s = str(s).replace(",", "").strip()
    if not s or s == "nan":
        return None
    m = re.match(r"^(\d+):(\d+)$", s)  # 0:24 -> 24 seconds
    if m:
        return int(m.group(1)) * 60 + int(m.group(2))
    try:
        return float(s)
    except ValueError:
        return None


def share(text, label):
    m = re.search(label + r"\s*(\d+(?:\.\d+)?)%", str(text))
    return float(m.group(1)) if m else None


rows = []


def add(snap, plat, v, metric, value):
    if v is not None and value is not None:
        rows.append((snap, plat, v, metric, value))


# Nov 20: one schema for all 3 platforms
d = pd.read_csv(RAW / "platforms_2026-11-20.csv", dtype=str).fillna("")
for r in d.itertuples():
    v = vid(r.video)
    if r.status != "public":
        continue
    add(r.snapshot, r.platform, v, "views", num(r.views))
    add(r.snapshot, r.platform, v, "likes", num(r.likes))
    add(r.snapshot, r.platform, v, "comments", num(r.comments))
    if r.platform == "TikTok":
        add(r.snapshot, r.platform, v, "avg_watch_s", num(r.avg_watch_s))
        add(r.snapshot, r.platform, v, "hold_3s_pct", pct(r.stayed_or_3s))
        add(r.snapshot, r.platform, v, "watched_full_pct", pct(r.watched_full))
    elif r.platform == "YouTube":
        add(r.snapshot, r.platform, v, "stayed_to_watch_pct", pct(r.stayed_or_3s))
        add(r.snapshot, r.platform, v, "avg_view_s", num(r.avg_watch_s))
    else:
        add(r.snapshot, r.platform, v, "avg_play_s", num(r.avg_watch_s))

# Nov 27
d = pd.read_csv(RAW / "platforms_2026-11-27.csv", dtype=str).fillna("")
for r in d.itertuples():
    v = vid(r.video)
    add(r.snapshot, r.platform, v, "views", num(r.views))
    add(r.snapshot, r.platform, v, "likes", num(r.likes))
    add(r.snapshot, r.platform, v, "comments", num(r.comments))
    add(r.snapshot, r.platform, v, "avg_watch_s", num(r.avg_watch_s))
    add(r.snapshot, r.platform, v, "watched_full_pct", pct(r.watched_full))
    if "shown" not in r.yt_stayed:
        add(r.snapshot, r.platform, v, "stayed_to_watch_pct", pct(r.yt_stayed))
    add(r.snapshot, r.platform, v, "views_first_48h", num(r.yt_48h_views))

# Dec 2
d = pd.read_csv(RAW / "platforms_2026-12-02.csv", dtype=str).fillna("")
for r in d.itertuples():
    v = vid(r.video)
    add(r.snapshot, r.platform, v, "views", num(r.views))
    add(r.snapshot, r.platform, v, "unique_viewers", num(r.unique_viewers))
    add(r.snapshot, r.platform, v, "stayed_to_watch_pct", pct(r.stayed_to_watch))
    add(r.snapshot, r.platform, v, "avg_watch_s", num(r.avg_watch_s))
    add(r.snapshot, r.platform, v, "watched_full_pct", pct(r.watched_full))
    add(r.snapshot, r.platform, v, "search_share_pct", share(r.top_source, "search"))

# Dec 2, Instagram insights (reels and carousels)
d = pd.read_csv(RAW / "instagram_insights_2026-12-02.csv", dtype=str).fillna("")
for r in d.itertuples():
    v = vid(r.video)
    plat = "Instagram" if r.type == "reel" else "Instagram carousel"
    for m in ["views", "reach", "interactions", "comments", "shares", "saves", "follows"]:
        add(r.snapshot, plat, v, m, num(getattr(r, m)))
    add(r.snapshot, plat, v, "avg_play_s", num(r.avg_play_s))

# Dec 10 and Dec 15: already one long schema (snapshot, platform, video, metric, value)
PLATFORM = {"youtube": "YouTube", "tiktok": "TikTok", "instagram": "Instagram"}
for f in sorted(RAW.glob("metrics_*.csv")):
    d = pd.read_csv(f)
    for r in d.itertuples():
        add(r.snapshot, PLATFORM[r.platform], int(r.video), r.metric, float(r.value))

out = pd.DataFrame(rows, columns=["snapshot", "platform", "video_id", "metric", "value"])
# "48 hour views" reads that counted the last 48 hours instead of the first 48: drop them.
# The raw files keep the numbers as recorded. Nov 27 is suspect for the same reason.
bad_48h = (out.metric == "views_first_48h") & (
    (out.snapshot == "2026-11-27") | ((out.snapshot == "2026-12-20") & (out.video_id == 49)))
out = out[~bad_48h]
# a carousel and a reel can share a video number; keep the max for repeated carousel rows
out = out.groupby(["snapshot", "platform", "video_id", "metric"], as_index=False)["value"].max()
(ROOT / "data" / "snapshots").mkdir(parents=True, exist_ok=True)
out.to_csv(ROOT / "data" / "snapshots" / "metrics_long.csv", index=False)
print(len(out), "rows ->", ROOT.name + "/data/snapshots/metrics_long.csv")

# Retention curves (Dec 15 onward): percent of viewers left at each second
curves = []
for f in sorted(RAW.glob("retention_*.csv")):
    d = pd.read_csv(f)
    d["platform"] = d.platform.map(PLATFORM)
    curves.append(d.rename(columns={"video": "video_id"}))
if curves:
    ret = pd.concat(curves).sort_values(["snapshot", "platform", "video_id", "second"])
    ret.to_csv(ROOT / "data" / "snapshots" / "retention_long.csv", index=False)
    print(len(ret), "rows ->", ROOT.name + "/data/snapshots/retention_long.csv")
