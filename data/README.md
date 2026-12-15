# Data

- `videos.csv`: one row per video. `status_dec2` says whether it was live at the Dec 2 snapshot (`after` means posted later). `hook_pattern` is the hook template that shipped. `hookscore` comes from `pipeline/tools/yt-agent/yt-script/hookscore.py` (blank for videos made before we scored hooks). `frame1_settled` and `corgi` flag the two biggest look tests. `cta` is the spoken call to action.
- `snapshots/metrics_long.csv`: every metric from every snapshot, one row each: `snapshot, platform, video_id, metric, value`. `video_id` is the video number or `channel`. Rebuild it with `python3 analysis/normalize.py`.
- `snapshots/retention_long.csv`: percent of viewers left at each second, `snapshot, platform, video_id, second, pct_remaining` (TikTok curves follow the TikTok cut's timeline; YouTube values can top 100 because replays count).
- `raw/`: each snapshot as recorded. From Dec 10 the files are already long (`metrics_*.csv`, `retention_*.csv`) with titles, search terms and IDs removed. The columns changed between snapshots as we learned which numbers mattered, so `normalize.py` maps each one.

Percentages are stored as numbers (42.6 means 42.6%). Time is in seconds. Each platform defines its metrics in its own way, so compare videos within one platform.
