"""Download the 4 MNIST files into ./data (about 11 MB). Run: python3 get_mnist.py"""
import urllib.request
from pathlib import Path

BASE = "https://storage.googleapis.com/cvdf-datasets/mnist/"
FILES = ["train-images-idx3-ubyte.gz", "train-labels-idx1-ubyte.gz",
         "t10k-images-idx3-ubyte.gz", "t10k-labels-idx1-ubyte.gz"]

out = Path(__file__).resolve().parent / "data"
out.mkdir(exist_ok=True)
for name in FILES:
    dest = out / name
    if not dest.exists():
        print("downloading", name)
        urllib.request.urlretrieve(BASE + name, dest)
print("MNIST ready in", out)
