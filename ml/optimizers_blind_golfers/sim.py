"""#14 optimizers, toy valley: 3 hikers (SGD, momentum, Adam) on a tilted narrow valley, each with its best step size.
Run: python3 -I sim.py   (numpy only). Toy example, one run, not a benchmark.
Writes paths.json (paths for the film)."""
import json
import numpy as np

th = np.deg2rad(30)
R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
A = R @ np.diag([1.0, 50.0]) @ R.T          # one gentle direction, one steep direction, tilted
f = lambda x: 0.5 * x @ A @ x
grad = lambda x: A @ x
_, V = np.linalg.eigh(A)                     # columns: gentle direction, steep direction
X0, TOL, MAXS = np.array([8.0, 6.0]), 0.01, 5000

def sgd(lr):
    x, path = X0.copy(), [X0.copy()]
    for t in range(1, MAXS):
        x = x - lr * grad(x); path.append(x.copy())
        if f(x) < TOL: return t, path
    return None, path

def momentum(lr, b=0.9):
    x, v, path = X0.copy(), np.zeros(2), [X0.copy()]
    for t in range(1, MAXS):
        v = b * v + grad(x); x = x - lr * v; path.append(x.copy())
        if f(x) < TOL: return t, path
        if f(x) > 1e12: return None, path
    return None, path

def adam(lr, b1=0.9, b2=0.999, eps=1e-8):
    x, m, v, path = X0.copy(), np.zeros(2), np.zeros(2), [X0.copy()]
    for t in range(1, MAXS):
        g = grad(x); m = b1 * m + (1 - b1) * g; v = b2 * v + (1 - b2) * g * g
        x = x - lr * (m / (1 - b1**t)) / (np.sqrt(v / (1 - b2**t)) + eps); path.append(x.copy())
        if f(x) < TOL: return t, path
        if f(x) > 1e12: return None, path
    return None, path

def best(fn, grid):
    runs = [(fn(l)[0], l) for l in grid]
    runs = [r for r in runs if r[0]]
    return min(runs)

out = {"A": A.tolist(), "start": X0.tolist(), "tol": TOL}
for name, fn, grid in [("sgd", sgd, np.linspace(0.001, 0.04, 80)),
                       ("momentum", momentum, np.linspace(0.0005, 0.05, 100)),
                       ("adam", adam, np.linspace(0.05, 3, 60))]:
    steps, lr = best(fn, grid)
    _, path = fn(lr)
    P = np.array(path); steep = (P @ V)[:, 1]                 # position across the narrow part of the valley
    swings = int((np.sign(steep[1:]) != np.sign(steep[:-1])).sum())  # side-to-side crossings of the valley floor
    travel = float(np.linalg.norm(np.diff(P, axis=0), axis=1).sum())
    out[name] = {"steps": steps, "swings": swings, "travel": round(travel, 1), "lr": round(float(lr), 4),
                 "path": [[round(float(a), 3) for a in p] for p in path]}
    print(f"{name}: {steps} strokes, {swings} side-to-side swings, ball travel {travel:.1f} (best step size {lr:.4f})")
json.dump(out, open("paths.json", "w"))
for bytes_, label in [(0, "SGD"), (4, "momentum"), (8, "Adam")]:
    print(f"{label}: extra memory for 7 billion weights (32-bit) = {7e9 * bytes_ / 1e9:.0f} GB")
