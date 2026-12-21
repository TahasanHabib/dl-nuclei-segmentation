# Deep Learning Nuclei Segmentation: from last year's VAEG-MW to a U-Net

Team project for the Deep Learning course (Team Assignment: Team Project, Assessment Leadership & Ethics).

**Team:** Sagar (`<ROLL_SAGAR>`) · Maruf (`<ROLL_MARUF>`)

## The story in one paragraph

Last year, in the Digital Image Processing lab, we built **VAEG-MW**, a
variance-aware, edge-guided morphological watershed for segmentation.
It handled synthetic images and noise well, but on real microscopy its
results were not satisfactory. It merged touching nuclei, missed faint
ones and needed hand-tuned settings. This project asks one question: **does
adding a deep learning step fix that?** We train a U-Net on the 2018 Data
Science Bowl nuclei images. We keep last year's marker-controlled watershed
only to split touching nuclei, and compare against VAEG-MW on the same
test images.

## Results (test split, 101 images)

The tables in `results/tables/` are produced by the scripts below. See the
report for the full discussion.

| Method | Pixel F1 (Dice) | AJI | Object F1 @ IoU 0.5 |
|---|---|---|---|
| Otsu + connected components | see `baseline_test.csv` | | |
| VAEG-MW (last year) | see `baseline_test.csv` | | |
| U-Net (this project) | see `main_metrics_unet.csv` | | |

## Repository layout

```
src/
  config.py              paths, seed, image size, split            (Sagar)
  data.py                loading, preprocessing, split, noise, aug  (Sagar)
  classical_baseline.py  Otsu+CC and VAEG-MW baselines              (Sagar)
  legacy/vaeg_mw.py      last year's VAEG-MW code, unchanged         (both, 2025 DIP lab)
  model.py               U-Net, BCE+Dice loss                       (Sagar)
  train.py               training loop, callbacks, evaluation       (Maruf)
  postprocess.py         probability map -> nuclei via watershed    (Maruf)
  metrics.py             pixel + object metrics, AJI                (Maruf)
  figures.py             every figure in the report                 (Maruf)
scripts/download_data.py dataset download + cache                   (Sagar)
experiments/
  run_baseline.py        classical baselines (+ --tune on val)      (Sagar)
  run_capacity.py        low / medium / high capacity               (Sagar)
  run_ablation.py        remove one technique at a time             (Maruf)
  run_scaling.py         none / min-max / standard scaling          (Sagar)
  run_noise.py           noise robustness, before/after improvement (Maruf)
  run_all.sh             everything, in order
results/                 tables (CSV), figures (PNG), training histories (JSON)
docs/                    team charter, plan, meeting log, risk register,
                         assessment plan, review forms, peer-assessment forms
```

## How to reproduce

```bash
python -m venv .venv && source .venv/bin/activate      # Python 3.10+
pip install -r requirements.txt
python scripts/download_data.py                         # ~75 MB, builds data/dsb2018_256.npz
bash experiments/run_all.sh                             # ~2 h on 4 CPU cores, ~20 min on a Kaggle T4
```

Each experiment script can also be run on its own. A finished training run is
saved to `models/<tag>.keras` and re-used rather than retrained.

**Reproducibility:** seed 42 for Python, NumPy and TensorFlow, a fixed
stratified 70/15/15 split (469 / 100 / 101 images), and pinned versions in
`requirements.txt`. Small run-to-run differences of about ±0.01 can remain
on GPU because cuDNN kernels are non-deterministic.

**Kaggle:** add the repo as a notebook (or `git clone` it), turn on the GPU,
then run the same three commands. No code changes are needed.

## Dataset

2018 Data Science Bowl stage 1 training set (BBBC038v1): 670 images and
29,430 annotated nuclei across fluorescence, brightfield and histology
images. Licence: CC0 1.0. Caicedo et al., *Nature Methods* 16, 1247–1253
(2019). We download the COCO-polygon mirror
`DataTorchio/nuclei-segmentation-dsb2018` from Hugging Face.

## Credits

- `src/legacy/vaeg_mw.py` is our own code from last year's DIP lab project,
  re-used as the baseline.
- Libraries: TensorFlow/Keras, scikit-image, scikit-learn, NumPy, pandas,
  Matplotlib.
- An AI coding assistant was used to help write parts of the code and to find
  and fix bugs during development. All design decisions, experiments and
  analysis are the team's own.
