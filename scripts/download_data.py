"""Download the DSB2018 (BBBC038v1) training set and build the cache.

Owner: Sagar.

Source: Hugging Face mirror DataTorchio/nuclei-segmentation-dsb2018
(CC0 1.0; original: https://bbbc.broadinstitute.org/BBBC038).
Usage:  python scripts/download_data.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from huggingface_hub import snapshot_download
from src import config as C
from src.data import build_cache

if __name__ == "__main__":
    if not (C.DATA_DIR / "annotations.json").exists():
        snapshot_download("DataTorchio/nuclei-segmentation-dsb2018",
                          repo_type="dataset", local_dir=str(C.DATA_DIR))
    print("Building cache ...")
    print("Saved", build_cache())
