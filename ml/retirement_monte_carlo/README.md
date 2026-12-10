# Retirement Monte Carlo (#13)

![poster](../../media/posters/13.png)

**The video's claim:** you retire with $1 million and take out $40,000 a year. Run 1,000 random 30-year market paths and 136 of them run out of money.

**What the code does:** each year it takes out $40,000, then applies a random real return (mean 5%, standard deviation 12%). A path "runs out" if its balance hits zero in any year. The same random draws run again at a 4% mean to show how much the assumption moves the answer.

```bash
python3 sim.py
```

```
mean 5%: 136 of 1,000 ran out (seed 7); 14.1% in 100,000 runs
mean 4%: 228 of 1,000 ran out (seed 7); 24.2% in 100,000 runs
```

**What it teaches:** an average return says little about one person's outcome. The order of good and bad years matters once you withdraw money. A 1-point drop in the assumed return raises the failure rate from 14% to 24%.

Made-up assumptions, not a prediction. Educational, not financial advice.
