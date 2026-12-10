# yt-agent tools (vendored)

From https://github.com/Jakeschincariol/youtube-agent-skill (MIT, see LICENSE; commit in SOURCE_COMMIT.txt).
Pure Python 3, no dependencies, no network. Run with `python3 -I <tool>.py ...`.

| tool | pipeline step | what for |
|---|---|---|
| yt-script/hookscore.py (+ hooks.json) | script | score 5 hook options, keep the top 2 |
| yt-package/title.py | post | lint the Shorts title and cover text as one pairing |
| yt-retention/retention.py (uses yt-edit/deadair.py for --transcript) | review | find the hook leak, cliffs and slide in a retention CSV, with the video's SRT |
| yt-viral/swipe.py | review (optional) | rank niche videos by their multiple over each channel's own median |

Not vendored (long-form only): the rest of yt-edit, yt-chapters, yt-seo, yt-plan.
The author's caveat: hookscore is a heuristic. It flags bad hooks well but barely separates a creator's hits from misses.
