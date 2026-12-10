"""#44: run the trained model on one test 7, its 1-square shift and a drawn smiley; write export.json (the numbers the video animates).
Run after train.py: python3 -I export.py [test index]
"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import train as T

HERE = Path(__file__).resolve().parent
P = dict(np.load(HERE / 'weights.npz'))
xte, yte = T.load('t10k-images-idx3-ubyte.gz', 'img'), T.load('t10k-labels-idx1-ubyte.gz', 'lab')


def run(img):
    logits, c = T.forward(P, img[None], keep=True)
    return T.softmax(logits)[0], c['p1'][0], c['p2'][0]


def pick_seven(forced=None):
    """A clear, confident, upright test 7 with room to move one square right."""
    if forced is not None:
        return forced
    best, score = None, -1
    for i in np.where(yte == 7)[0][:400]:
        img = xte[i]
        if img[:, -2:].max() > 0 or img.sum() < 80:      # needs empty right columns, enough ink
            continue
        pr, _, _ = run(img)
        if pr.argmax() != 7:
            continue
        s = pr[7] * 0.5 + min(img.sum(), 140) / 280      # confident and bold
        if s > score and pr[7] < 0.9999:
            best, score = i, s
    return int(best)


def smiley():
    """A smiley drawn as pen strokes on a 28 x 28 canvas, MNIST style (bold, centred, soft edges).
    Returns the image and, per pixel, the stroke time (0-1) the pen first covers it."""
    yy, xx = np.mgrid[0:28, 0:28] + 0.5
    pts = []
    for a in np.linspace(0, 2 * np.pi, 90):                          # face
        pts.append((14 + 9.5 * np.cos(a - np.pi / 2), 14 + 9.5 * np.sin(a - np.pi / 2)))
    pts.append(None)
    for cx in (10.5, 17.5):                                          # eyes
        for a in np.linspace(0, 2 * np.pi, 14):
            pts.append((cx + 0.9 * np.cos(a), 11 + 1.1 * np.sin(a)))
        pts.append(None)
    for a in np.linspace(0.25 * np.pi, 0.75 * np.pi, 30):            # smile
        pts.append((14 + 5.5 * np.cos(a), 13.5 + 5 * np.sin(a)))
    seq = [p for p in pts if p is not None]
    img = np.zeros((28, 28)); when = np.full((28, 28), 2.0)
    for k, (px, py) in enumerate(seq):
        d = np.hypot(xx - px, yy - py)
        v = np.clip(1.6 - d, 0, 1)                                   # about 2.5 px wide pen with soft edges
        img = np.maximum(img, v)
        when = np.where((v > 0.15) & (when > 1.5), k / (len(seq) - 1), when)
    return img.astype(np.float32), np.where(when > 1.5, -1, when)


def r(a, n=2):
    return np.round(np.asarray(a, float), n).tolist()


def main():
    i = pick_seven(int(sys.argv[1]) if len(sys.argv) > 1 else None)
    seven = xte[i]
    shifted = np.zeros_like(seven); shifted[:, 1:] = seven[:, :-1]
    changed = (np.abs(shifted - seven) > 1e-6)
    pr7, p1, p2 = run(seven)
    prs, p1s, p2s = run(shifted)
    sm, when = smiley()
    prm, p1m, p2m = run(sm)
    acc = T.accuracy(P, xte, yte)
    # which first-layer maps light up most on the top bar (rows 4-9) and on the slant (lower half)
    rows = np.where(seven.max(1) > 0.3)[0]; top0 = rows[0]
    bar = p1[top0 // 2: top0 // 2 + 3].sum((0, 1)); slant = p1[(top0 // 2) + 4:].sum((0, 1))
    k_bar = int(np.argmax(bar / (p1.sum((0, 1)) + 1e-6))); k_slant = int(np.argmax(slant / (p1.sum((0, 1)) + 1e-6)))
    if k_slant == k_bar:
        k_slant = int(np.argsort(slant / (p1.sum((0, 1)) + 1e-6))[-2])
    # second layer: a "corner" map peaks at the top-right of the 7, a "slant" map is spread over the lower half
    tr = p2[:3, 3:].sum((0, 1)) / (p2.sum((0, 1)) + 1e-6); lo = p2[3:, :5].sum((0, 1)) / (p2.sum((0, 1)) + 1e-6)
    alive = p2.sum((0, 1)) > 0.5
    k_corner = int(np.argmax(np.where(alive, tr, -1))); lo[k_corner] = -1; k_long = int(np.argmax(np.where(alive, lo, -1)))
    nparams = int(sum(v.size for v in P.values()))
    data = dict(index=i, label=int(yte[i]), seven=r(seven), shifted=r(shifted), changed=int(changed.sum()),
                changedMask=changed.astype(int).tolist(),
                p1=r(p1.transpose(2, 0, 1)), p1s=r(p1s.transpose(2, 0, 1)), p2=r(p2.transpose(2, 0, 1)),
                prob=r(pr7, 4), probShifted=r(prs, 4), smiley=r(sm), smileyWhen=r(when, 3), smileyProb=r(prm, 4),
                p1m=r(p1m.transpose(2, 0, 1)), p2m=r(p2m.transpose(2, 0, 1)),
                acc=round(float(acc) * 100, 2), params=nparams, bytes=nparams * 4,
                kBar=k_bar, kSlant=k_slant, kCorner=k_corner, kLong=k_long)
    (HERE / 'export.json').write_text(json.dumps(data, separators=(',', ':')))
    print(json.dumps({k: data[k] for k in ['index', 'label', 'changed', 'acc', 'params', 'bytes', 'kBar', 'kSlant', 'kCorner', 'kLong']}))
    print('seven prob', r(pr7, 4)); print('shifted prob', r(prs, 4)); print('smiley prob', r(prm, 4), 'argmax', int(prm.argmax()))


if __name__ == '__main__':
    main()
