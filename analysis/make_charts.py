"""Rebuild every chart in analysis/charts/ from data/.

Run from the repo root:  python3 analysis/normalize.py && python3 analysis/make_charts.py
Needs pandas and matplotlib. Small samples: read each chart as a hint, not proof.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "charts"
OUT.mkdir(parents=True, exist_ok=True)

# house palette: one accent for the thing that matters
PAPER, INK, CORAL, SAND, TAUPE = "#F4EDE1", "#1D1B18", "#FF5B3A", "#E4D9C8", "#8F8474"
plt.rcParams.update({
    "figure.facecolor": PAPER, "axes.facecolor": PAPER, "savefig.facecolor": PAPER,
    "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "text.color": INK, "font.size": 12, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titleweight": "bold", "axes.titlesize": 15, "axes.titlelocation": "left",
})

videos = pd.read_csv(ROOT / "data" / "videos.csv")
long = pd.read_csv(ROOT / "data" / "snapshots" / "metrics_long.csv")
long = long[long.video_id != "channel"].copy()
long["video_id"] = long.video_id.astype(int)


def latest(platform, metric):
    """Most recent value of one metric per video on one platform."""
    d = long[(long.platform == platform) & (long.metric == metric)]
    d = d.sort_values("snapshot").groupby("video_id").tail(1)
    return d.set_index("video_id")["value"]


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=150)
    plt.close(fig)
    print("wrote analysis/charts/" + name)


def strip(ax, groups, highlight=None):
    """Dots per video, a bar at each group's median, video numbers as labels."""
    for i, (label, s) in enumerate(groups):
        color = CORAL if label == highlight else TAUPE
        ax.hlines(s.median(), i - 0.3, i + 0.3, color=INK, lw=3)
        for j, (v, y) in enumerate(s.sort_values().items()):
            x = i + (j % 3 - 1) * 0.12
            ax.scatter(x, y, s=70, color=color, edgecolor=INK, lw=1.2, zorder=3)
            ax.annotate(f"#{v}", (x, y), xytext=(6, -3), textcoords="offset points", fontsize=8, color=INK)
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels([f"{g}\n(n={len(s)}, median {s.median():.1f})" for g, s in groups], fontsize=10)


# 1. TikTok average watch time by hook pattern
w = latest("TikTok", "avg_watch_s").rename("avg_watch_s").to_frame().join(videos.set_index("id"))
counts = w.groupby("hook_pattern").avg_watch_s.count()
w1 = w[w.hook_pattern.isin(counts[counts >= 3].index)]  # patterns with 3+ videos only
order = w1.groupby("hook_pattern").avg_watch_s.median().sort_values(ascending=False).index
groups = [(g, w1[w1.hook_pattern == g].avg_watch_s) for g in order]
fig, ax = plt.subplots(figsize=(10, 5.5))
strip(ax, groups, highlight=order[0])
ax.set_ylabel("TikTok average watch time (s)")
ax.set_title("A number that sounds wrong holds TikTok viewers longest")
save(fig, "tiktok_watch_by_hook.png")

# 2. YouTube: viewers stay, but reach is the limit
y = pd.concat([latest("YouTube", "stayed_to_watch_pct").rename("stayed"),
               latest("YouTube", "views").rename("views")], axis=1).dropna()
y = y[y.views >= 10]
search = latest("YouTube", "search_share_pct")
fig, ax = plt.subplots(figsize=(10, 5.5))
for v, r in y.iterrows():
    hot = search.get(v, 0) >= 50
    ax.scatter(r.stayed, r.views, s=90, color=CORAL if hot else SAND, edgecolor=INK, lw=1.2, zorder=3)
    ax.annotate(f"#{v}" + (f" ({search[v]:.0f}% from search)" if hot and r.views >= 100 else ""), (r.stayed, r.views),
                xytext=(7, -3), textcoords="offset points", fontsize=9)
ax.set_yscale("log")
ax.set_xlabel("YouTube 'stayed to watch' (%)")
ax.set_ylabel("YouTube views (log scale)")
ax.set_title("YouTube: viewers stay, but most videos are never shown")
save(fig, "youtube_stay_vs_views.png")

# 3. Corgi mascots vs the flat generic look (ML-concept videos, TikTok)
ml = w[w.topic_type == "ML concept"]
groups = [("generic look", ml[ml.corgi == "no"].avg_watch_s), ("corgi mascots", ml[ml.corgi == "yes"].avg_watch_s)]
fig, ax = plt.subplots(figsize=(7, 5.5))
strip(ax, groups, highlight="generic look")
ax.set_ylabel("TikTok average watch time (s)")
ax.set_title("Mascots didn't help: ML videos, TikTok")
save(fig, "corgi_vs_generic.png")

# 4. Frame 1 test: half-written headline (#1-#9) vs settled frame 1 (#12+), TikTok 3 s hold
h = latest("TikTok", "hold_3s_pct").rename("hold").to_frame().join(videos.set_index("id"))
groups = [("frame 1 half-drawn", h[h.frame1_settled == "no"].hold),
          ("frame 1 settled", h[h.frame1_settled == "yes"].hold)]
fig, ax = plt.subplots(figsize=(7, 5.5))
strip(ax, groups, highlight="frame 1 settled")
ax.set_ylabel("TikTok viewers left at 3 s (%)")
ax.set_title("A settled first frame keeps more viewers at 3 s")
save(fig, "frame1_hold_3s.png")

# 5. Instagram: reels vs carousels, accounts reached (Dec 2 insights)
ig = long[(long.snapshot == "2026-12-02") & (long.metric == "reach")]
reels = ig[ig.platform == "Instagram"].sort_values("value")
cars = ig[ig.platform == "Instagram carousel"].sort_values("value")
fig, ax = plt.subplots(figsize=(10, 5.5))
labels = [f"#{v} reel" for v in reels.video_id] + [f"#{v} carousel" for v in cars.video_id]
vals = list(reels.value) + list(cars.value)
colors = [SAND] * len(reels) + [CORAL] * len(cars)
ax.barh(range(len(vals)), vals, color=colors, edgecolor=INK, lw=1)
ax.set_yticks(range(len(vals)))
ax.set_yticklabels(labels, fontsize=8)
ax.set_xscale("log")
ax.set_xlabel("Accounts reached (log scale)")
ax.set_title("Instagram: carousels reached 1-3 accounts, reels 50-1,346")
save(fig, "instagram_reels_vs_carousels.png")

# 6. Topic type: TikTok watch time and YouTube stay, side by side
t = w.join(latest("YouTube", "stayed_to_watch_pct").rename("yt_stayed"))
fig, axes = plt.subplots(1, 2, figsize=(11, 5))
for ax, col, lab in [(axes[0], "avg_watch_s", "TikTok avg watch (s)"), (axes[1], "yt_stayed", "YouTube stayed (%)")]:
    g = t.groupby("topic_type")[col]
    med = g.median().dropna().sort_values()
    n = g.count()
    ax.barh([f"{k} (n={n[k]})" for k in med.index], med.values, color=[CORAL if i == len(med) - 1 else SAND for i in range(len(med))],
            edgecolor=INK, lw=1)
    ax.set_xlabel(lab + ", median")
axes[0].set_title("Topic type, median per platform")
save(fig, "topic_type_medians.png")

# 7. TikTok retention curves (Dec 15 snapshot): hooks about the viewer's own gear vs price-led hooks
ret = pd.read_csv(ROOT / "data" / "snapshots" / "retention_long.csv")
ret = ret[(ret.platform == "TikTok") & (ret.snapshot == "2026-12-15")]
yours, price = [47, 43, 44, 45, 42], [46, 5, 37]  # grouped by what the spoken hook opens on
fig, ax = plt.subplots(figsize=(10, 5.5))
for v, g in ret.groupby("video_id"):
    g = g[g.second <= 20]
    mine = v in yours
    ax.plot(g.second, g.pct_remaining, color=CORAL if mine else TAUPE, lw=2.5 if mine else 2, zorder=3 if mine else 2)
    end = g.iloc[-1]
    ax.annotate(f"#{v}", (end.second, end.pct_remaining), xytext=(5, -3), textcoords="offset points", fontsize=9)
ax.set_xlabel("Seconds into the TikTok cut")
ax.set_ylabel("Viewers left (%)")
ax.set_title("TikTok, first 20 s: your-gear hooks (coral) vs price-led (taupe)")
save(fig, "tiktok_retention_by_hook.png")
