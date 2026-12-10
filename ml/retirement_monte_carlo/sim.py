"""#13 retirement Monte Carlo: $1M, $40,000/yr (4%) in today's dollars, 30 years, random yearly real returns.
Run: python3 -I sim.py   (numpy only). Made-up assumptions, not a prediction."""
import numpy as np

START, WITHDRAW, YEARS, SD = 1_000_000, 40_000, 30, 0.12

def run(mean, n=1000, seed=7):
    z = np.random.default_rng(seed).standard_normal((n, YEARS))   # same z for every scenario
    bal = np.full(n, float(START)); out = np.zeros(n, bool)
    for t in range(YEARS):
        bal = (bal - WITHDRAW) * (1 + mean + SD * z[:, t])         # withdraw, then the year's return
        out |= bal <= 0
        bal = np.maximum(bal, 0)
    return out.sum(), z

if __name__ == "__main__":
    for m in (0.05, 0.04):
        k, _ = run(m)
        kb, _ = run(m, n=100_000, seed=3)
        print(f"mean {m:.0%}: {k} of 1,000 ran out (seed 7); {kb/100_000:.1%} in 100,000 runs")
