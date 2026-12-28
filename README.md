# shorts-ml-lab

Learning ML by explaining it in 60-second Shorts, and testing the channel like an experiment.

This repo comes from a faceless explainer channel run by one creator, who records only the voiceover. Each Short explains one statistics or ML idea through money or the viewer's own gear: a retirement Monte Carlo, why a GPU costs $205 per GB of memory, how a CNN reads a handwritten 7. Every number in a video comes from code, and that code lives in [`ml/`](ml).

The channel also runs as a set of experiments. Each rule we follow now (settle frame 1, put a number in the hook, name a product people search) started as a hypothesis, got a change, and was judged on a metric. The data and the cards are in [`data/`](data) and [`experiments/`](experiments/EXPERIMENTS.md).

## At a glance

| | |
|---|---|
| Shorts | 36 in the catalog: 24 posted by Dec 2, 6 more scheduled Dec 3 to Dec 9, 6 posted Dec 13 to Dec 24, 2026 |
| Platforms | YouTube Shorts, TikTok, Instagram Reels (same video on all three) |
| Goal | YouTube first: grow toward the YouTube Partner Program |
| Views at the latest read | YouTube 12,081, Instagram 10,895 and TikTok 9,049 (Dec 27) |
| Snapshots | Nov 20, Nov 27, Dec 2, Dec 10, Dec 15, Dec 16, Dec 18, Dec 20, Dec 23, Dec 25, Dec 27 (per-second retention curves from Dec 15) |

Small channel, small samples. Read every chart as a hint.

## What we found

**1. A number that sounds wrong holds viewers.** Hooks that open on a surprising number held TikTok viewers for a median 7.1 s. Hooks that open on a price list held 3.7 s, and "how does X work?" questions held 5.2 s.

![TikTok watch time by hook pattern](analysis/charts/tiktok_watch_by_hook.png)

**2. A settled first frame keeps more people at 3 s.** Videos #1 to #9 opened on a headline still writing itself. From #12 on, frame 1 shows the full headline and the key number. The median share of TikTok viewers still watching at 3 s went from 28% (n=9) to 42% (n=11).

![3-second hold, frame 1 test](analysis/charts/frame1_hold_3s.png)

**3. On YouTube, people stay. They just aren't shown the video.** Recent Shorts keep 33% to 77% of viewers past the swipe, yet 23 of 36 videos have under 100 views. A GPU price ranking that matched what people type got 56% of its YouTube views from search. A 16 GB GPU video with 1,818 views got 22% from search. Its follow-up reached 2,507 views, and search brought half of its first 1,396. Another 16 GB GPU video had 42% from search at 924 views and reached 1,012. A Mac mini cluster vs GPU video reached 2,339 views in about 3 days with 4% from search.

![YouTube stayed-to-watch vs views](analysis/charts/youtube_stay_vs_views.png)

**4. Mascots didn't help.** Seven videos starred two cartoon dogs. On TikTok, the ML videos with the dogs held a median 4.8 s (n=4) against 8.2 s (n=6) for the same kind of video without them. Across all seven dog videos the median was 4.0 s. We paused the mascots.

![Corgi mascots vs the generic look](analysis/charts/corgi_vs_generic.png)

**5. Instagram carousels reached almost no one.** Six carousel recaps reached 1 to 3 accounts each. The reels they recapped reached 50 to 1,346. We stopped the carousel test.

**6. Views are mostly replays.** The older best YouTube Short has 717 views from 173 people, about 4 views per viewer. The Mac mini cluster video has 2,339 views from about 1,200 people, about 1.9 each. A 60-second loop counts every pass.

More charts and the full reasoning: [`analysis/analysis.ipynb`](analysis/analysis.ipynb).

## The agentic pipeline

Eight AI agents make and review each Short. A main session acts as the producer: it calls one agent per step, checks the files that agent wrote, and takes every decision to the creator. Nothing goes live without the creator's approval, and agents don't change account settings. A publisher agent, drafted and not yet tested, fills upload forms and waits for that approval. The creator records the voice, approves each gate and uploads (until the publisher agent passes its test). Every script needs the creator's own approval before animation or any later step starts; the downstream agents check for it and stop without it.

```mermaid
flowchart LR
  R[researcher] -->|pitches| P{creator picks}
  P --> S[scriptwriter]
  S -->|script| A{creator approves}
  A --> N[animator]
  N -->|silent video| V((creator records))
  V --> E[vo-editor]
  E -->|finals| W[post-writer]
  W -->|post copy| U((creator posts))
  U --> G[publisher]
  U --> X[reviewer]
  X --> Y[analyst]
  Y -->|scoreboard, test readouts| X
  Y -->|readout: for ideas| R
  Y -->|readout: for scripts| S
  X -->|learnings| R
  X -->|script notes| S
  G -->|viewer questions| R
```

| Agent | Step | Hands off |
|---|---|---|
| researcher | new releases, search demand, outlier Shorts | monthly idea sheet rows and one-line pitches, each citing a learning |
| scriptwriter | script and tests | 5 scored hooks, voiceover table, shot list with 3 frame-1 options, SRT captions, fact check |
| animator | animation in code | silent 60 s video, poster, contact sheet, TikTok cut |
| vo-editor | voice sync and edit | the creator's take cut at its pauses, the 60 s final, the TikTok cut, captions, words to listen to |
| post-writer | packaging | 10 linted titles, descriptions, hashtags, pinned comment, a predicted rank, a schedule |
| analyst | the numbers after each review | validated tables, the format scoreboard, retention checkpoints, prediction accuracy, test readouts with sample sizes, and this repo's charts and notebook |
| reviewer | numbers after 48 h | metrics tables, the single biggest leak, one change, updated learnings |
| publisher (drafted, not yet tested) | comments, upload and schedule | a reply queue and filled upload forms; goes live only after the creator approves |

**The feedback loop.** The reviewer keeps a learnings file. It holds a scoreboard of views by format and entries marked hint, pattern or retired. The publisher adds viewer questions to it. The researcher reads it before pitching. The reviewer also writes script notes (the second where viewers left, the line playing there, which hooks and calls to action held), and the scriptwriter reads them before every script and names the notes it applied. Only the creator can promote a pattern to a rule. Two jobs run on a timer: the 48-hour review 3 times a week and a release watch twice a week.

Step-by-step details: [`pipeline/PIPELINE.md`](pipeline/PIPELINE.md).

## What's in the repo

```
data/
  videos.csv              one row per posted video: topic, spoken hook, hook pattern, hookscore, test flags
  snapshots/metrics_long.csv   every metric from every snapshot in one long table
  snapshots/retention_long.csv per-second TikTok and YouTube retention curves (Dec 15)
  raw/                    the snapshot files as recorded, one schema each
experiments/EXPERIMENTS.md     one card per test: hypothesis, change, metric, result, decision
analysis/
  normalize.py            raw snapshots -> metrics_long.csv and retention_long.csv
  make_charts.py          rebuilds every chart in analysis/charts/
  analysis.ipynb          the same analysis with notes
ml/                       the code behind the videos' numbers (6 demos)
pipeline/PIPELINE.md      how one Short gets made, from topic to review, and which agent does each step
pipeline/tools/yt-agent/  vendored hook and title linters (MIT)
media/posters/            frame 1 of each posted video (the thumbnail)
media/contact_sheets/     a grid of frames from a few videos
```

## The ML demos

| Folder | Video | What the code shows |
|---|---|---|
| [`retirement_monte_carlo`](ml/retirement_monte_carlo) | #13 | 1,000 simulated 30-year retirements on $1M; 136 run out of money |
| [`optimizers_blind_golfers`](ml/optimizers_blind_golfers) | #14 | SGD, momentum and Adam on a narrow valley: 108, 36 and 34 steps |
| [`bpe_tokens`](ml/bpe_tokens) | #22 | "I love you" is 4 GPT-2 tokens in English and 40 in Hindi |
| [`cnn_mnist_numpy`](ml/cnn_mnist_numpy) | #44 | a 9,098-weight CNN in plain numpy, 98.8% on MNIST test |
| [`gpu_price_monte_carlo`](ml/gpu_price_monte_carlo) | #46 | bootstrap scenarios for a GPU's listed price (a scenario tool, not a forecast) |
| [`long_chat_cost`](ml/long_chat_cost) | #45 | why a 50-message chat costs about 5x five 10-message chats |

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install pandas matplotlib numpy jupyter tiktoken
python3 analysis/normalize.py
python3 analysis/make_charts.py
jupyter nbconvert --to notebook --execute analysis/analysis.ipynb --output analysis.ipynb
```

Each demo runs from its own folder; see its README.

## About the data

Each snapshot is a manual copy of the numbers each platform's analytics page showed on that date. Platforms define their metrics in different ways ("stayed to watch" on YouTube, "average watch time" on TikTok, "plays" on Instagram), so compare videos within a platform, never across. Blank cells mean the platform didn't show the number; nothing was estimated. One early video on a gambling topic was removed from the public data.

## License

Code: MIT (see [LICENSE](LICENSE)). Data, charts and images: CC BY 4.0. The vendored tools in `pipeline/tools/yt-agent/` keep their own MIT license.
