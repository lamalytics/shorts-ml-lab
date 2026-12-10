# GPU price scenarios, bootstrap Monte Carlo (#46)

![poster](../../media/posters/46.png)

**The video's claim:** the RTX 5090 launched at $1,999; the US average listed price reached about $6,500 by Nov 2026. The posted video tells the price history. This script is the first version of the idea, which we didn't post.

**What the code does:** it reads the monthly average listed price (`rtx5090_price_history.csv`, sources in the file), turns it into monthly log returns, and builds 10,000 12-month paths by drawing those returns at random with replacement. It runs two scenarios: "history repeats" (the real moves, upward drift included) and "the climb stops" (same swings, drift removed). It writes the percentile bands, a stats file and a 1080x1920 fan chart.

```bash
pip install numpy pandas matplotlib
python3 rtx5090_monte_carlo.py
```

**What it teaches:** a bootstrap carries the past's swings into the future, and its drift too. With 21 monthly returns from a shortage, the drift dominates: scenario A ends at a median near $10,500 and B near $6,400. The gap between them is the assumption, so the honest output is a range of scenarios.

**Why we didn't post it:** a price path that climbed for 22 months is thin data, and the channel doesn't make predictions about real prices. This is a scenario tool, not a forecast. Educational, not financial advice.
