# A CNN reads your handwriting, in plain numpy (#44)

![poster](../../media/posters/44.png)

**The video's claim:** a handwritten 7 is 784 numbers (28 x 28 pixels). A small convolutional network with 9,098 weights (36 KB) reads it, and gets 98.8% of the MNIST test set right.

**What the code does:** `train.py` builds the network with no deep-learning library: two 3x3 conv layers (8 and 16 filters) with ReLU and max pooling, then one dense layer to 10 classes. Forward and backward passes use `im2col`, and Adam updates the weights. `export.py` runs the trained model on one test 7, the same 7 shifted one pixel right, and a smiley drawn in code.

```bash
python3 get_mnist.py      # downloads the 4 MNIST files (about 11 MB) into ./data
python3 export.py         # uses the committed weights.npz
python3 train.py 8        # retrains from scratch, about 70 s on a laptop CPU
```

```
{"index": 79, "label": 7, "changed": 124, "acc": 98.8, "params": 9098, "bytes": 36392, ...}
seven prob    7 at 0.9971
shifted prob  7 at 0.9991
smiley prob   0 at 0.6594
```

**What it teaches:** a 1-pixel shift changes 124 of the 784 numbers, yet the model still reads 7. Convolution looks for the same small shapes anywhere in the image, and pooling forgets their exact position. The smiley shows the limit: the model has only seen digits, so it calls a face a 0.

`train_log.txt` shows test accuracy per epoch for the committed weights.
