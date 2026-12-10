# Experiments

One card per test. Each card names the hypothesis, what changed, the metric, the result with its sample size, and what we decided. Samples are small (often 3 to 10 videos), so a "keep" means "keep until the data says otherwise".

Metric names follow each platform: TikTok average watch time and the share of viewers left at 3 s; YouTube "stayed to watch" (the share of viewers who didn't swipe away) and views; Instagram accounts reached.

---

## 1. Settle frame 1

- **Date:** Nov 5, 2026 (from #12 on)
- **Hypothesis:** viewers decide in the first second. A first frame with a half-written headline and an empty screen gives them nothing to stay for.
- **Change:** videos #1 to #9 animate the headline in letter by letter from t = 0. From #12, frame 1 already shows the full headline and the key number, settled. The same frame is the thumbnail and the loop's last frame.
- **Metric:** TikTok share of viewers still watching at 3 s.
- **Result:** median 28% (n=9) before, 43% (n=4) after. Video 1 kept 10.9% of YouTube viewers past the swipe.
- **Decision:** keep. Every video since #12 opens settled. Chart: `analysis/charts/frame1_hold_3s.png`.

## 2. A number in the hook

- **Date:** Nov 5 to Nov 20, 2026
- **Hypothesis:** a specific number that sounds wrong ("136 of 1,000 ran out") holds better than a "how does X work?" question.
- **Change:** hooks moved from questions (#1 to #8) to number-plus-tension lines.
- **Metric:** TikTok average watch time.
- **Result:** surprising-number hooks median 7.6 s (n=11); how/why questions 5.2 s (n=7); price or cost reveals 3.7 s (n=5).
- **Decision:** keep the number in the spoken hook. Price lists and "you lose $X" lines go in the title, not the spoken hook. Chart: `analysis/charts/tiktok_watch_by_hook.png`.

## 3. The line after the hook

- **Date:** Nov 20, 2026
- **Hypothesis:** viewers leave when a new scene starts too early.
- **Observation:** on TikTok, #12 to #15 lost 32% to 48% of their remaining viewers between 5 and 8 s, the moment each one started an analogy ("Picture a river...").
- **Change:** the sentence after the hook now continues the hook's own number or object. No "Picture a..." opener before about 8 s.
- **Decision:** keep, as a rule in the script template. Not yet measured with a before and after.

## 4. Mascots (two cartoon dogs)

- **Date:** Nov 17 to Nov 27, 2026
- **Hypothesis:** recurring characters raise retention ("come for the dog, stay for the concept").
- **Change:** 7 videos (#19, #21, #23, #30, #34, #37, #42) starred a corgi who guesses wrong and a Pomeranian who explains.
- **Metric:** TikTok average watch time, ML-concept videos only, so the topic type matches.
- **Result:** with dogs median 6.0 s (n=3); without dogs 7.6 s (n=5). All 5 dog videos with TikTok data: median 4.7 s. No lift on YouTube or Instagram either.
- **Confound:** every dog video was also the first built with a new animation tool.
- **Decision:** paused Nov 27. New videos use the plain look. Chart: `analysis/charts/corgi_vs_generic.png`.

## 5. Search titles

- **Date:** Nov 23, 2026
- **Hypothesis:** YouTube Shorts get found through search as well as the feed. A title that matches a phrase people type earns views after the first 48 hours.
- **Change:** #37 (GPUs ranked by price per GB) got a title built on a phrase people search.
- **Metric:** YouTube views and share of views from search.
- **Result:** 494 views, 53.4% from search. A Short with a feed-first title (#5, 716 views) got 4.6% from search. Most other recent Shorts got 13 to 81 views.
- **Decision:** keep. Every topic now names a product, model or price people search. Exact titles and search phrases stay out of this repo. Chart: `analysis/charts/youtube_stay_vs_views.png`.

## 6. Stakes in every script

- **Date:** Dec 2, 2026
- **Hypothesis:** a video holds when the viewer has something to lose: money, data, time or the value of their gear.
- **Evidence so far:** the best video on each platform was a personal-stakes topic. #13 (retirement) led Instagram and TikTok, #5 (GPU and RAM prices) led YouTube. Concept-first ML topics with no product or bill got 14 to 21 YouTube views.
- **Change:** each script opens with a stakes block: what the viewer loses, a dollar stake by about 30 s when an honest one exists, and a payoff near the end.
- **Decision:** in progress. Judge on the videos posted from Dec 3.

## 7. Share CTA vs comment CTA

- **Date:** Dec 2, 2026
- **Hypothesis:** no Instagram reel has a single share. Asking for a share ("Know someone with a giant chat? Send them this.") may earn more shares than asking for a comment.
- **Change:** #45 is the first of 3 videos with a spoken share CTA.
- **Metric:** shares and comments per 1,000 views.
- **Result:** pending (#45 posted Dec 6).

## 8. Instagram carousels

- **Date:** Nov 21 to Dec 2, 2026
- **Hypothesis:** a 9-slide recap of an ML reel earns saves and shares that a reel doesn't.
- **Change:** 6 carousels built from frames of posted reels, posted 2 to 14 days after each reel.
- **Metric:** accounts reached, saves and shares per 1,000 reached.
- **Result:** the carousels reached 1 to 3 accounts each (one save in total). Reels reached 50 to 1,346 (median 112).
- **Decision:** stopped Dec 2. Chart: `analysis/charts/instagram_reels_vs_carousels.png`.

## 9. One take, two lengths

- **Date:** Nov 20, 2026
- **Hypothesis:** TikTok viewers leave sooner, so a shorter cut holds a larger share to the end.
- **Change:** each script has 2 to 3 whole scenes that can be cut. One voice take becomes a 60 s version (YouTube, Instagram) and a 44 to 54 s version (TikTok). Cuts land in pauses in the voice.
- **Metric:** TikTok watched-to-the-end share.
- **Result:** not judged yet. No video has run both lengths on the same platform.
- **Decision:** keep making both. It costs about 10 minutes a video.

## 10. Post time

- **Date:** Nov 10 to Nov 12, 2026
- **Change:** #6 and #7 went out at 12 PM and 8 PM instead of 6 PM.
- **Result:** not judged. Two videos with different topics can't separate time from topic.
- **Decision:** keep test videos at one time so only one thing changes. The time stays a guess.

## 11. Hook templates

- **Date:** Nov 21, 2026
- **Source:** 810 Shorts from 21 ML and money channels. Six title patterns appeared in 3 or more outliers across 2 or more channels: your group and your stakes, then vs now, the smart thing fails, I tried it, the named trap, guess the answer.
- **Change:** 2 of every 5 hook options come from a template; the hook pattern column in `data/videos.csv` records which one shipped.
- **Result:** too few uses per template to compare yet (then vs now: 1, guess the answer: 1).
- **Decision:** rotate templates until each has about 5 uses.

## Tools

- `hookscore.py` scores each hook on specificity, address, stakes, curiosity and brevity. Our hooks land 44 to 77. Its author says it separates bad hooks from good ones but barely separates a creator's hits from misses, so it breaks ties and never decides.
- `title.py` lints titles for the 40-character mobile cut.
