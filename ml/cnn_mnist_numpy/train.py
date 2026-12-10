"""#44: train a small CNN on MNIST in plain numpy and save the weights.

Architecture (9,098 weights):
  conv1 3x3, 1 -> 8, pad 1, ReLU, maxpool 2  -> 14 x 14 x 8
  conv2 3x3, 8 -> 16, pad 1, ReLU, maxpool 2 -> 7 x 7 x 16 = 784
  dense 784 -> 10, softmax
Run: python3 get_mnist.py, then python3 -I train.py [epochs]   (writes weights.npz and train_log.txt;
the committed weights.npz and train_log.txt come from an 8-epoch run)
"""
import gzip, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
rng = np.random.default_rng(44)


def load(name, kind):
    with gzip.open(HERE / 'data' / name) as f:
        b = f.read()
    if kind == 'img':
        return np.frombuffer(b, np.uint8, offset=16).reshape(-1, 28, 28).astype(np.float32) / 255.0
    return np.frombuffer(b, np.uint8, offset=8).astype(np.int64)


def im2col(x, k=3):
    """x: (N, H, W, C) already padded -> (N, H-k+1, W-k+1, k*k*C)."""
    N, H, W, C = x.shape
    s = np.lib.stride_tricks.sliding_window_view(x, (k, k), axis=(1, 2))  # N,H',W',C,k,k
    return s.transpose(0, 1, 2, 4, 5, 3).reshape(N, H - k + 1, W - k + 1, k * k * C)


def conv(x, Wt, b):
    xp = np.pad(x, ((0, 0), (1, 1), (1, 1), (0, 0)))
    cols = im2col(xp)
    return cols @ Wt + b, cols


def pool(x):
    N, H, W, C = x.shape
    r = x.reshape(N, H // 2, 2, W // 2, 2, C)
    out = r.max(axis=(2, 4))
    mask = (r == out[:, :, None, :, None, :])
    return out, mask


def unpool(g, mask):
    N, h, w, C = g.shape
    return (g[:, :, None, :, None, :] * mask).reshape(N, h * 2, w * 2, C)


def col2im_grad(dcols, shape, k=3):
    """dcols: (N, H, W, k*k*C) for an input padded by 1 of shape (N,H,W,C)."""
    N, H, W, C = shape
    d = dcols.reshape(N, H, W, k, k, C)
    dx = np.zeros((N, H + 2, W + 2, C), np.float32)
    for i in range(k):
        for j in range(k):
            dx[:, i:i + H, j:j + W, :] += d[:, :, :, i, j, :]
    return dx[:, 1:-1, 1:-1, :]


def forward(P, x, keep=False):
    z1, c1 = conv(x[..., None], P['W1'], P['b1'])
    a1 = np.maximum(z1, 0)
    p1, m1 = pool(a1)
    z2, c2 = conv(p1, P['W2'], P['b2'])
    a2 = np.maximum(z2, 0)
    p2, m2 = pool(a2)
    f = p2.reshape(len(x), -1)
    logits = f @ P['W3'] + P['b3']
    if not keep:
        return logits
    return logits, dict(c1=c1, z1=z1, a1=a1, p1=p1, m1=m1, c2=c2, z2=z2, a2=a2, p2=p2, m2=m2, f=f)


def softmax(z):
    z = z - z.max(1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(1, keepdims=True)


def init():
    he = lambda fan, shape: (rng.standard_normal(shape) * np.sqrt(2 / fan)).astype(np.float32)
    return dict(W1=he(9, (9, 8)), b1=np.zeros(8, np.float32),
                W2=he(72, (72, 16)), b2=np.zeros(16, np.float32),
                W3=(rng.standard_normal((784, 10)) * np.sqrt(1 / 784)).astype(np.float32), b3=np.zeros(10, np.float32))


def step(P, x, y):
    logits, c = forward(P, x, keep=True)
    pr = softmax(logits)
    n = len(x)
    loss = -np.log(pr[np.arange(n), y] + 1e-9).mean()
    d = pr.copy(); d[np.arange(n), y] -= 1; d /= n
    g = {}
    g['W3'] = c['f'].T @ d; g['b3'] = d.sum(0)
    dp2 = (d @ P['W3'].T).reshape(c['p2'].shape)
    da2 = unpool(dp2, c['m2']) * (c['z2'] > 0)
    g['W2'] = c['c2'].reshape(-1, 72).T @ da2.reshape(-1, 16); g['b2'] = da2.sum((0, 1, 2))
    dcols = da2 @ P['W2'].T
    dp1 = col2im_grad(dcols, c['p1'].shape)
    da1 = unpool(dp1, c['m1']) * (c['z1'] > 0)
    g['W1'] = c['c1'].reshape(-1, 9).T @ da1.reshape(-1, 8); g['b1'] = da1.sum((0, 1, 2))
    return loss, g


def accuracy(P, x, y, bs=1000):
    hits = 0
    for i in range(0, len(x), bs):
        hits += (forward(P, x[i:i + bs]).argmax(1) == y[i:i + bs]).sum()
    return hits / len(x)


def main(epochs=3, bs=64, lr=2e-3):
    xtr, ytr = load('train-images-idx3-ubyte.gz', 'img'), load('train-labels-idx1-ubyte.gz', 'lab')
    xte, yte = load('t10k-images-idx3-ubyte.gz', 'img'), load('t10k-labels-idx1-ubyte.gz', 'lab')
    P = init()
    nparams = sum(v.size for v in P.values())
    log = [f'params {nparams}']
    print(log[-1], flush=True)
    m = {k: np.zeros_like(v) for k, v in P.items()}; v2 = {k: np.zeros_like(v) for k, v in P.items()}
    t = 0; t0 = time.time()
    for ep in range(epochs):
        idx = rng.permutation(len(xtr))
        for bi in range(0, len(idx), bs):
            b = idx[bi:bi + bs]
            loss, g = step(P, xtr[b], ytr[b])
            t += 1
            for k in P:
                m[k] = 0.9 * m[k] + 0.1 * g[k]; v2[k] = 0.999 * v2[k] + 0.001 * g[k] ** 2
                P[k] -= lr * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v2[k] / (1 - 0.999 ** t)) + 1e-8)
            if t % 300 == 0:
                print(f'ep {ep} step {t} loss {loss:.3f} {time.time() - t0:.0f}s', flush=True)
        acc = accuracy(P, xte, yte)
        log.append(f'epoch {ep + 1}: test accuracy {acc * 100:.2f}% ({time.time() - t0:.0f}s)')
        print(log[-1], flush=True)
    np.savez(HERE / 'weights.npz', **P)
    (HERE / 'train_log.txt').write_text('\n'.join(log) + '\n')


if __name__ == '__main__':
    main(epochs=int(sys.argv[1]) if len(sys.argv) > 1 else 3)
