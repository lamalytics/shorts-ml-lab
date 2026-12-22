# How one Short gets made

One creator records the voice. AI agents, one per step, write the script drafts, build the animation in code, cut the platform versions, draft comment replies and read the numbers back. Every step ends at a human checkpoint, and nothing goes live without the creator's approval.

| Step | Agent | In | Out | Checkpoint |
|---|---|---|---|---|
| 1. Topic | researcher | a phrase people search plus the viewer's stakes | one topic, one searched noun | the creator picks |
| 2. Script | scriptwriter | the topic | 5 hook options scored with `hookscore.py`, a voiceover table at about 1.9 words per second, a shot list, SRT captions | approval before any build |
| 3. Build | animator | the shot list | a silent 60 s, 1080x1920, 60 fps animation, drawn in code as a pure function of time | contact sheet review: text 48 px or more, nothing overlapping |
| 4. Voice | vo-editor | the silent video | the creator's take, synced scene by scene at the pauses | the creator listens to flagged words |
| 5. Cut | vo-editor | the voiced video | a 60 s version and a 44 to 54 s TikTok version from the same take | loop check: first frame vs last frame |
| 6. Post | post-writer | the final video | title linted with `title.py`, captions, 5 TikTok hashtags (broad first), 3 YouTube hashtags, a pinned comment | the creator uploads and schedules |
| 7. Review | reviewer | platform numbers after 48 h | a snapshot CSV, the single biggest leak, one change for the next script | rules change only with 3+ videos of evidence |
| 7b. Analysis | analyst | the reviewer's new rows | checked tables, the format scoreboard, retention checkpoints, prediction accuracy, test readouts, refreshed charts | no test gets called under 3 videos a group |
| 8. Comments | engager | new comments on every platform | a reply queue with fact-checked drafts, hearts, the pin, spam to delete | the creator replies |
| 9. Publish (drafted, not yet tested) | publisher | the post copy, the final video, approved replies | filled upload forms, stopped before the live button | the creator approves each item before it goes live |

## The feedback loop

- The reviewer labels every video by format (can your GPU run X, gear price, ranking per dollar, X vs Y, AI cost, money outcome, concept) and reruns a scoreboard of median views by format.
- It writes entries to a learnings file: a hint (1-2 videos), a pattern (3+ videos on different topics), or retired when new data breaks it. The creator alone turns a pattern into a rule.
- The engager logs viewer questions there too.
- The researcher reads the learnings first and cites an entry in every pitch.
- The reviewer also keeps script notes: where viewers left, the line playing there, which hooks, re-hooks and calls to action held. The scriptwriter reads them before every script and lists the notes it applied.
- The analyst writes a readout after every run: format trends, search share and prediction bias for the researcher; retention checkpoints by hook type, re-hook and call-to-action drops and test results for the scriptwriter. Each number carries its sample size.
- The creator approves every script in person. The script file carries an approval line, and the animation, voice and posting agents stop until it reads approved. Each video gets a predicted rank before posting, and the reviewer checks it.

## Rules every video follows

- **Frame 1 is settled:** the full headline and the key number show at t = 0. That frame is the thumbnail and the loop's last frame, so the video loops without a visible cut.
- **Problem first:** the script runs problem, cause (its parts, with numbers the viewer can check), fix (acting on that cause), proof, cost.
- **Honest numbers:** real-company numbers come from primary sources, made-up numbers carry a label on screen, and derived numbers say "rough math".
- **Paced for a slow talker:** about 1.9 words per second, no segment over 2.0, a half-second pause marked after every sentence.
- **House look:** one accent color for the thing that matters, flat fills, hard shadows. The bottom 22% of the frame stays clear for captions.
- **Silent build:** no music or sound effects. The voice is the only audio.

## Animation

Scenes are JavaScript functions of time drawn on a canvas, rendered frame by frame to video. No randomness at render time (a seeded hash stands in), so every frame can be re-rendered on its own. A narration track cut at the speaker's pauses sets each scene's length.
