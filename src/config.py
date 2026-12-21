"""Shared paths and constants for the project.

Owner: Sagar. Every script imports from here so the whole
pipeline uses one image size, one split and one random seed.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "dsb2018"          # filled by scripts/download_data.py
CACHE_FILE = ROOT / "data" / "dsb2018_256.npz"  # preprocessed arrays
RESULTS = ROOT / "results"
TABLES = RESULTS / "tables"
FIGURES = RESULTS / "figures"
HISTORIES = RESULTS / "histories"
MODELS = ROOT / "models"

SEED = 42
IMG_SIZE = 256        # every image is resized to 256 x 256 for evaluation
CROP_SIZE = 128       # the U-Net trains on random 128 x 128 crops (CPU friendly)
SPLIT = (0.70, 0.15, 0.15)   # train / validation / test

for d in (TABLES, FIGURES, HISTORIES, MODELS):
    d.mkdir(parents=True, exist_ok=True)
