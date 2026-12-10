# How one Short gets made

One creator records the voice. An AI coding assistant writes the script drafts, builds the animation in code, cuts the platform versions and reads the numbers back. Every step ends at a human checkpoint.

| Step | In | Out | Checkpoint |
|---|---|---|---|
| 1. Topic | a phrase people search plus the viewer's stakes | one topic, one searched noun | the creator picks |
| 2. Script | the topic | 5 hook options scored with `hookscore.py`, a voiceover table at about 1.9 words per second, a shot list, SRT captions | approval before any build |
| 3. Build | the shot list | a silent 60 s, 1080x1920, 60 fps animation, drawn in code as a pure function of time | contact sheet review: text 48 px or more, nothing overlapping |
| 4. Voice | the silent video | the creator's take, synced scene by scene at the pauses | the creator listens to flagged words |
| 5. Cut | the voiced video | a 60 s version and a 44 to 54 s TikTok version from the same take | loop check: first frame vs last frame |
| 6. Post | the final video | title linted with `title.py`, captions, 5 TikTok hashtags (broad first), 3 YouTube hashtags, a pinned comment | the creator uploads and schedules |
| 7. Review | platform numbers after 48 h | a snapshot CSV, the single biggest leak, one change for the next script | rules change only with 3+ videos of evidence |

## Rules every video follows

- **Frame 1 is settled:** the full headline and the key number show at t = 0. That frame is the thumbnail and the loop's last frame, so the video loops without a visible cut.
- **Problem first:** the script runs problem, cause (its parts, with numbers the viewer can check), fix (acting on that cause), proof, cost.
- **Honest numbers:** real-company numbers come from primary sources, made-up numbers carry a label on screen, and derived numbers say "rough math".
- **Paced for a slow talker:** about 1.9 words per second, no segment over 2.0, a half-second pause marked after every sentence.
- **House look:** one accent color for the thing that matters, flat fills, hard shadows. The bottom 22% of the frame stays clear for captions.
- **Silent build:** no music or sound effects. The voice is the only audio.

## Animation

Scenes are JavaScript functions of time drawn on a canvas, rendered frame by frame to video. No randomness at render time (a seeded hash stands in), so every frame can be re-rendered on its own. A narration track cut at the speaker's pauses sets each scene's length.
