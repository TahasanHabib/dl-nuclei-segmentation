"""Dataset loading, preprocessing, splitting, augmentation and noise.

Owner: Sagar.

Dataset: 2018 Data Science Bowl, stage1_train (BBBC038v1), 670 microscopy
images with 29,430 hand-annotated nuclei, CC0 1.0. We read the COCO-polygon
mirror that scripts/download_data.py fetches.

Pipeline
--------
1. Read each RGBA image, drop alpha -> RGB uint8.
2. Rasterise every nucleus polygon into an instance-label mask.
3. Resize image (bilinear) and mask (nearest) to IMG_SIZE x IMG_SIZE.
4. Tag the imaging modality (fluorescence / brightfield / histology) so we
   can stratify the split and check subgroup performance (ethics section).
5. Stratified 70/15/15 split with a fixed seed.
"""
from __future__ import annotations

import json
import numpy as np
from PIL import Image
from skimage.draw import polygon as draw_polygon
from sklearn.model_selection import train_test_split

from . import config as C


# ----------------------------------------------------------------------------
# Loading
# ----------------------------------------------------------------------------
def _instance_mask(anns, h, w):
    """Rasterise COCO polygons into one int32 mask (0 = background)."""
    mask = np.zeros((h, w), np.int32)
    for k, a in enumerate(anns, start=1):
        for poly in a["segmentation"]:
            xs, ys = np.asarray(poly[0::2]), np.asarray(poly[1::2])
            rr, cc = draw_polygon(ys, xs, shape=(h, w))
            mask[rr, cc] = k
    return mask


def modality(rgb: np.ndarray) -> str:
    """Rough imaging-modality tag from colour and background brightness.

    fluorescence: grey image, dark background (bright nuclei)
    brightfield : grey image, bright background (dark nuclei)
    histology   : coloured stain (H&E etc.)
    """
    f = rgb.astype(np.float32)
    colourfulness = np.mean(np.std(f, axis=2))
    if colourfulness > 8:
        return "histology"
    return "fluorescence" if np.median(f) < 100 else "brightfield"


def build_cache(size: int = C.IMG_SIZE):
    """Read the raw download once and save resized arrays to an .npz cache."""
    ann = json.load(open(C.DATA_DIR / "annotations.json"))
    by_img = {}
    for a in ann["annotations"]:
        by_img.setdefault(a["image_id"], []).append(a)

    images, masks, mods, names, n_nuclei = [], [], [], [], []
    for info in sorted(ann["images"], key=lambda d: d["file_name"]):
        rgb = np.array(Image.open(C.DATA_DIR / "images" / info["file_name"]).convert("RGB"))
        h, w = rgb.shape[:2]
        inst = _instance_mask(by_img.get(info["id"], []), h, w)
        mods.append(modality(rgb))
        rgb_r = np.array(Image.fromarray(rgb).resize((size, size), Image.BILINEAR))
        inst_r = np.array(Image.fromarray(inst).resize((size, size), Image.NEAREST))
        images.append(rgb_r)
        masks.append(inst_r.astype(np.int32))
        names.append(info["file_name"][:-4])
        n_nuclei.append(len(by_img.get(info["id"], [])))

    np.savez_compressed(C.CACHE_FILE, images=np.stack(images), masks=np.stack(masks),
                        modality=np.array(mods), names=np.array(names),
                        n_nuclei=np.array(n_nuclei))
    return C.CACHE_FILE


def load_dataset():
    """Return a dict with images (N,256,256,3 uint8), instance masks,
    modality tags, names, and the train/val/test index arrays."""
    if not C.CACHE_FILE.exists():
        build_cache()
    z = np.load(C.CACHE_FILE)
    d = {k: z[k] for k in z.files}
    idx = np.arange(len(d["images"]))
    tr, rest = train_test_split(idx, test_size=C.SPLIT[1] + C.SPLIT[2],
                                stratify=d["modality"], random_state=C.SEED)
    va, te = train_test_split(rest, test_size=C.SPLIT[2] / (C.SPLIT[1] + C.SPLIT[2]),
                              stratify=d["modality"][rest], random_state=C.SEED)
    d.update(train=tr, val=va, test=te)
    return d


# ----------------------------------------------------------------------------
# Preprocessing
# ----------------------------------------------------------------------------
def scale(x: np.ndarray, mode: str = "minmax") -> np.ndarray:
    """Input scaling studied in the report.

    none    : raw 0..255 floats (no scaling)
    minmax  : x / 255  -> [0, 1]           (MinMaxScaler equivalent)
    standard: per-image zero mean, unit std (StandardScaler equivalent)
    """
    x = x.astype(np.float32)
    if mode == "none":
        return x
    if mode == "minmax":
        return x / 255.0
    if mode == "standard":
        m = x.mean(axis=(-3, -2, -1), keepdims=True)
        s = x.std(axis=(-3, -2, -1), keepdims=True) + 1e-6
        return (x - m) / s
    raise ValueError(mode)


def to_gray_u8(rgb: np.ndarray) -> np.ndarray:
    """Grey uint8 with nuclei bright (brightfield/histology get inverted).
    Used by the classical baseline, which assumes bright objects."""
    g = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2])
    if np.median(g) > 100:  # bright background -> dark nuclei -> invert
        g = 255 - g
    return np.clip(g, 0, 255).astype(np.uint8)


# ----------------------------------------------------------------------------
# Noise (robustness experiments) -- carried over from last year's DIP project
# ----------------------------------------------------------------------------
def add_gaussian(rgb: np.ndarray, sigma: float, rng=None) -> np.ndarray:
    rng = rng or np.random.default_rng(C.SEED)
    n = rng.normal(0, sigma, rgb.shape)
    return np.clip(rgb.astype(np.float32) + n, 0, 255).astype(np.uint8)


def add_salt_pepper(rgb: np.ndarray, amount: float, rng=None) -> np.ndarray:
    rng = rng or np.random.default_rng(C.SEED)
    out = rgb.copy()
    u = rng.random(rgb.shape[:2])
    out[u < amount / 2] = 0
    out[u > 1 - amount / 2] = 255
    return out


def corrupt(rgb: np.ndarray, kind: str, level: float, seed: int = C.SEED) -> np.ndarray:
    rng = np.random.default_rng(seed)
    if kind == "clean" or level == 0:
        return rgb
    if kind == "gaussian":
        return add_gaussian(rgb, level, rng)
    if kind == "saltpepper":
        return add_salt_pepper(rgb, level, rng)
    raise ValueError(kind)


# ----------------------------------------------------------------------------
# Augmentation / batching for training
# ----------------------------------------------------------------------------
def batch_generator(images, masks, batch_size=16, crop=C.CROP_SIZE, scaling="minmax",
                    augment=True, noise_aug=False, seed=C.SEED):
    """Infinite generator of (x, y) batches of random crops.

    augment   : random 128x128 crop + flips + 90-degree rotations
    noise_aug : with p=0.5 add Gaussian (sigma 5-30) or salt-and-pepper
                (1-6 %) noise -- the 'improvement' tested in Part B.
    """
    rng = np.random.default_rng(seed)
    n, H, W = masks.shape
    fg = (masks > 0).astype(np.float32)
    while True:
        idx = rng.integers(0, n, batch_size)
        xb = np.empty((batch_size, crop, crop, 3), np.float32)
        yb = np.empty((batch_size, crop, crop, 1), np.float32)
        for j, i in enumerate(idx):
            r, c = (rng.integers(0, H - crop + 1), rng.integers(0, W - crop + 1)) if augment else (0, 0)
            x = images[i, r:r + crop, c:c + crop]
            y = fg[i, r:r + crop, c:c + crop]
            if augment:
                k = rng.integers(4)
                x, y = np.rot90(x, k), np.rot90(y, k)
                if rng.random() < 0.5:
                    x, y = x[:, ::-1], y[:, ::-1]
            if noise_aug and rng.random() < 0.5:
                if rng.random() < 0.5:
                    x = add_gaussian(x, rng.uniform(5, 30), rng)
                else:
                    x = add_salt_pepper(x, rng.uniform(0.01, 0.06), rng)
            xb[j] = scale(x, scaling)
            yb[j, ..., 0] = y
        yield xb, yb
