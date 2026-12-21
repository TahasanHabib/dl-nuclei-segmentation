# Risk Register

Likelihood and impact use L / M / H. The **Outcome** column is updated at each milestone review.

| # | Risk | Likelihood | Impact | Mitigation | Owner | Outcome |
|---|---|---|---|---|---|---|
| R1 | **Small team (2 members)**: too much work per person, and leadership rotation is limited | H | M | Instructor approval obtained. Roles merged. Scope kept to one dataset and a small U-Net. Weekly check of the issue board. | Sagar | Approved. Scope held. |
| R2 | **Compute limits**: no local GPU, so training could take too long | M | H | Fully convolutional U-Net trained on 128 px crops runs on a CPU. Finished runs are cached and re-used. Kaggle GPU as backup. | Maruf | Each run took about 5–20 min on CPU. Kaggle was not needed. |
| R3 | **Data quality**: annotation polygons may be missing or wrong, and the image modalities are very imbalanced (fluorescence about 80 %) | M | M | Visual check of masks on sample images. Split stratified by modality. Results reported per modality. | Sagar | Brightfield has only 3 test images, so its results are flagged as unreliable. |
| R4 | **Data leakage / overfitting to test**: tuning on test inflates results | M | H | Fixed 70/15/15 split with seed 42. All tuning (VAEG-MW settings, early stopping, LR) uses validation only. Test is run once per final configuration. | Maruf | No test-based choices were made. |
| R5 | **Unfair baseline**: VAEG-MW was designed for 256 px synthetic scenes, not nuclei | M | M | Allowed VAEG-MW a small validation-set search of its marker settings, and added Otsu as a second, simple baseline. | Sagar | Done. Both baselines reported. |
| R6 | **Member unavailability** (exams, illness) | M | M | Every task has an issue and an owner. Code is reviewed by pull request, so the other member knows it and can take over. | Both | `<record real events>` |
| R7 | **Reproducibility**: library versions or random seeds change the results | L | M | Pinned `requirements.txt`, seeds set, `run_all.sh` re-creates every table. | Maruf | |
| R8 | **Academic integrity**: re-used code or sources not credited properly | L | H | All sources cited. Individual essays written alone. Legacy code cited as our own earlier work. | Sagar | |
