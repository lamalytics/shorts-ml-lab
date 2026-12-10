# Optimizers as blind golfers (#14)

![poster](../../media/posters/14.png)

**The video's claim:** three blind golfers putt toward a hole on a tilted, narrow green. Plain SGD takes 108 strokes, momentum 36, Adam 34.

**What the code does:** it minimizes a 2-D quadratic valley that is 50 times steeper across than along, tilted 30 degrees. For each optimizer it searches a grid of step sizes, keeps the fastest one that converges, and counts steps, side-to-side swings and distance traveled. It writes `paths.json`, the paths the video animates.

```bash
python3 sim.py
```

```
sgd: 108 strokes, 108 side-to-side swings, ball travel 48.1 (best step size 0.0390)
momentum: 36 strokes, 22 side-to-side swings, ball travel 42.8 (best step size 0.0485)
adam: 34 strokes, 6 side-to-side swings, ball travel 13.2 (best step size 0.8500)
```

**What it teaches:** SGD zigzags across the steep direction. Momentum averages the zigzag out. Adam scales each direction by its own gradient size, so it heads down the valley with few swings. The cost: momentum keeps one extra number per weight and Adam two, which is 28 GB and 56 GB extra for a 7-billion-weight model at 32 bits.

One toy problem and one run, not a benchmark.
