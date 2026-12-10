"""RTX 5090 price: history plus a Monte Carlo forecast (fan chart for a 9:16 Short).

Plain functions, no classes. Run:  python3 rtx5090_monte_carlo.py
Reads  rtx5090_price_history.csv  (same folder) and writes:
  - rtx5090_forecast_bands.csv   monthly percentiles for both scenarios
  - rtx5090_forecast_stats.txt   headline numbers for the script
  - rtx5090_fan_chart_9x16.png   1080x1920 chart

Method (bootstrap Monte Carlo):
  1. Take the monthly US price series: Pangoly's daily average listed price, month-end (Feb 2025 to Nov 2026).
  2. Turn it into monthly log returns (how much the price moved each month).
  3. For each of 10,000 paths, draw 12 of those monthly moves at random
     (with replacement) and chain them onto today's price.
  4. Read off percentiles month by month: median, 50% band, 90% band.
Two scenarios:
  A "history repeats": the real moves, including the upward drift.
  B "the climb stops": same size of swings, but the average drift removed.
This is a scenario tool, not a prediction. ~22 monthly points from mixed sources
is thin data, and a shortage-driven trend does not continue forever.
"""

from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
N_PATHS = 10_000
HORIZON = 12  # months
SEED = 42
MSRP = 1999.0

CORAL = "#FF6B5A"
BG = "#0F1115"
TEXT = "#F2F2F2"
MUTED = "#9AA0A6"


def load_history(path):
    df = pd.read_csv(path)
    df = df[(df["series"] == "avg_listed_us") & (df["use_in_model"] == "yes")].copy()
    df["month"] = pd.PeriodIndex(df["month"], freq="M")
    s = df.set_index("month")["price_usd"].astype(float).sort_index()
    # Fill any missing month geometrically so every step is one month (none missing in the Dec 1 data).
    full = pd.period_range(s.index.min(), s.index.max(), freq="M")
    s = s.reindex(full)
    s = np.exp(np.log(s).interpolate())
    return s


def monthly_log_returns(prices):
    return np.diff(np.log(prices.values))


def simulate(start_price, returns, n_paths, horizon, seed):
    rng = np.random.default_rng(seed)
    draws = rng.choice(returns, size=(n_paths, horizon), replace=True)
    paths = start_price * np.exp(np.cumsum(draws, axis=1))
    return paths


def bands(paths):
    q = np.percentile(paths, [5, 25, 50, 75, 95], axis=0)
    return pd.DataFrame(q.T, columns=["p05", "p25", "p50", "p75", "p95"])


def make_chart(history, months_fwd, band_a, band_b, out_path):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import matplotlib.ticker
    except ImportError:
        print("matplotlib not installed: skipped the chart (the video draws its own)")
        return
    fig = plt.figure(figsize=(10.8, 19.2), dpi=100, facecolor=BG)
    # Plot area sits in the middle; top for headline, bottom 22% left empty for captions/UI.
    ax = fig.add_axes([0.12, 0.34, 0.80, 0.44], facecolor=BG)

    x_hist = np.arange(len(history))
    x_fwd = np.arange(len(history) - 1, len(history) + len(months_fwd))
    now = history.values[-1]

    def with_now(col, band):
        return np.concatenate([[now], band[col].values])

    ax.fill_between(x_fwd, with_now("p05", band_a), with_now("p95", band_a),
                    color=CORAL, alpha=0.18, linewidth=0)
    ax.fill_between(x_fwd, with_now("p25", band_a), with_now("p75", band_a),
                    color=CORAL, alpha=0.38, linewidth=0)
    ax.plot(x_fwd, with_now("p50", band_a), color=CORAL, lw=5, solid_capstyle="round")
    ax.plot(x_fwd, with_now("p50", band_b), color=TEXT, lw=3, ls=(0, (4, 3)))
    ax.plot(x_hist, history.values, color=TEXT, lw=5, solid_capstyle="round")
    ax.axhline(MSRP, color=MUTED, lw=2, ls=(0, (2, 3)))

    ax.text(len(history) + 0.5, MSRP * 0.86, "MSRP \\$1,999", color=MUTED, fontsize=26)
    peak_i = int(np.argmax(history.values))
    ax.text(peak_i - 0.6, history.values[peak_i] * 1.06, f"Peak \\${history.values[peak_i]:,.0f}",
            color=TEXT, fontsize=26, ha="right")
    ax.scatter([x_hist[-1]], [now], s=260, color=TEXT, zorder=5)
    ax.text(x_hist[-1] + 0.6, now * 0.62, f"Now \\${now:,.0f}", color=TEXT,
            fontsize=30, ha="left", fontweight="bold")
    end_x = x_fwd[-1]
    ax.text(end_x + 0.3, band_a["p50"].iloc[-1], f"\\${band_a['p50'].iloc[-1]/1000:,.1f}K",
            color=CORAL, fontsize=30, fontweight="bold", va="center")
    ax.text(end_x + 0.3, band_b["p50"].iloc[-1], f"\\${band_b['p50'].iloc[-1]/1000:,.1f}K",
            color=TEXT, fontsize=28, va="center")

    ax.set_yscale("log")
    ticks = [2000, 4000, 8000, 16000, 32000]
    ax.set_yticks(ticks)
    ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_yticklabels([f"\\${t//1000}K" for t in ticks], color=MUTED, fontsize=24)
    ax.set_ylim(1500, max(34000, band_a["p95"].max() * 1.1))
    labels_at = {0: "Jan\n2025", 12: "Jan\n2026", len(history) - 1: "Nov\n2026",
                 x_fwd[-1]: "Nov\n2027"}
    ax.set_xticks(list(labels_at.keys()))
    ax.set_xticklabels(list(labels_at.values()), color=MUTED, fontsize=24)
    ax.set_xlim(-0.5, end_x + 3.2)
    ax.grid(axis="y", color="#2A2E35", lw=1)
    for side in ["top", "right", "left"]:
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#2A2E35")
    ax.tick_params(length=0)

    fig.text(0.07, 0.935, "RTX 5090 price", color=TEXT, fontsize=64, fontweight="bold")
    fig.text(0.07, 0.895, "\\$1,999 → \\$6,500. Where next?", color=CORAL, fontsize=44,
             fontweight="bold")
    fig.text(0.07, 0.858, "10,000 simulated futures (Monte Carlo)", color=MUTED, fontsize=30)
    fig.text(0.07, 0.792, "Coral = if the last 22 months repeat\nDashed = if the climb stops",
             color=TEXT, fontsize=26, linespacing=1.4)
    fig.text(0.07, 0.232, "Shaded: middle 50% and 90% of paths. Average listed price, US (Pangoly).\n"
             "Scenarios, not a prediction. Educational, not financial advice.",
             color=MUTED, fontsize=20, linespacing=1.4)
    fig.savefig(out_path, facecolor=BG)
    plt.close(fig)


def main():
    history = load_history(HERE / "rtx5090_price_history.csv")
    r = monthly_log_returns(history)
    r_flat = r - r.mean()  # scenario B: same swings, no drift
    now = history.values[-1]

    paths_a = simulate(now, r, N_PATHS, HORIZON, SEED)
    paths_b = simulate(now, r_flat, N_PATHS, HORIZON, SEED)
    band_a, band_b = bands(paths_a), bands(paths_b)

    last = history.index[-1]
    months_fwd = pd.period_range(last + 1, periods=HORIZON, freq="M")
    out = pd.concat([band_a.add_prefix("repeat_"), band_b.add_prefix("flat_")], axis=1)
    out.insert(0, "month", months_fwd.astype(str))
    out.round(0).to_csv(HERE / "rtx5090_forecast_bands.csv", index=False)

    end_a, end_b = paths_a[:, -1], paths_b[:, -1]
    lines = [
        f"Monthly points used: {len(history)} ({history.index[0]} to {last}), returns: {len(r)}",
        f"Start price (average listed, Nov 30 2026): ${now:,.2f}",
        f"Avg monthly move (log): {r.mean():+.3f}  (~{np.expm1(r.mean())*100:+.1f}%/month)",
        f"Monthly swing (std of log moves): {r.std(ddof=1):.3f}  (~{r.std(ddof=1)*100:.0f}%)",
        f"Biggest month up: {np.expm1(r.max())*100:+.0f}%  down: {np.expm1(r.min())*100:+.0f}%",
        "",
        "Scenario A, history repeats, Nov 2027:",
        f"  median ${np.median(end_a):,.0f}; 50% band ${np.percentile(end_a,25):,.0f}-${np.percentile(end_a,75):,.0f}; "
        f"90% band ${np.percentile(end_a,5):,.0f}-${np.percentile(end_a,95):,.0f}",
        f"  P(below $6,500) {np.mean(end_a < now)*100:.0f}%  P(below $2,000) {np.mean(end_a < 2000)*100:.1f}%  "
        f"P(above $10,000) {np.mean(end_a > 10000)*100:.0f}%  P(above $30,000) {np.mean(end_a > 30000)*100:.1f}%",
        "",
        "Scenario B, the climb stops (drift removed), Nov 2027:",
        f"  median ${np.median(end_b):,.0f}; 50% band ${np.percentile(end_b,25):,.0f}-${np.percentile(end_b,75):,.0f}; "
        f"90% band ${np.percentile(end_b,5):,.0f}-${np.percentile(end_b,95):,.0f}",
        f"  P(below $6,500) {np.mean(end_b < now)*100:.0f}%  P(below $2,000) {np.mean(end_b < 2000)*100:.1f}%  "
        f"P(above $10,000) {np.mean(end_b > 10000)*100:.0f}%",
    ]
    (HERE / "rtx5090_forecast_stats.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))

    make_chart(history, months_fwd, band_a, band_b, HERE / "rtx5090_fan_chart_9x16.png")


if __name__ == "__main__":
    main()
