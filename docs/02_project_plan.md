# Project Plan and Milestones

Dates are given as course weeks. Replace `<Wn>` with real dates once the
submission date is known. Every task maps to a GitHub issue (`#n`) and a branch.

## Gantt chart

```mermaid
gantt
  title DL nuclei segmentation – 8-week plan
  dateFormat  YYYY-MM-DD
  axisFormat  W%W
  section Management
  Charter, roles, repo (Sagar)            :done, m1, 2027-01-04, 7d
  Proposal + Assessment Plan (both)       :m2, after m1, 7d
  section Sagar
  Data pipeline, split, modality tags     :d1, after m1, 10d
  Review 1 – data (lead: Sagar)           :milestone, r1, 2027-01-22, 0d
  Classical baselines + U-Net design      :b1, after d1, 7d
  Capacity training runs (3 models)       :s2, after b1, 7d
  Scaling training runs                   :s3, after s2, 7d
  section Maruf
  Metrics + post-processing               :t1, after d1, 7d
  Training loop                           :t2, after t1, 7d
  Review 2 – model (lead: Maruf)          :milestone, r2, 2027-02-05, 0d
  Ablation training runs (6 models)       :t3, after r2, 7d
  Noise-augmentation improvement          :t4, after t3, 7d
  Figures + error analysis                :f1, after t3, 10d
  section Both
  Cross-team review exchange              :c1, after r2, 7d
  Review 3 – improvement (lead: Sagar)    :milestone, r3, 2027-02-19, 0d
  section Writing
  Ethics essays + report                  :w1, after r3, 7d
  Final submission                        :milestone, fin, 2027-02-26, 0d
```
*(The chart dates are an illustration of the 8-week layout. Swap in the real course dates.)*

## Milestone table

| Week | Milestone / task | Owner | Issue | Planned | Status / actual |
|---|---|---|---|---|---|
| 1 | Team charter, roles, repository set up | Sagar | #1 | `<W1>` | |
| 2 | Problem statement, objectives, Assessment Plan | Both | #2 | `<W2>` | |
| 3 | Data pipeline: download, polygons → masks, resize, split, modality tags (**Review 1**, lead Sagar) | Sagar | #3 | `<W3>` | |
| 4 | Classical baselines (Otsu + CC, VAEG-MW tuned on val) and U-Net architecture | Sagar | #4 | `<W4>` | |
| 4 | Metrics module (pixel + object, AJI) and watershed post-processing | Maruf | #5 | `<W4>` | |
| 5 | Training loop: loss, callbacks, evaluation (**Review 2**, lead Maruf) | Maruf | #6 | `<W5>` | |
| 5 | Capacity comparison: train low / medium / high U-Nets | Sagar | #7 | `<W5>` | |
| 5 | Peer and self-assessment, round 1 | Both | – | `<W5>` | |
| 6 | Ablation study: train 6 variants | Maruf | #8 | `<W6>` | |
| 6 | Scaling study: train none / min-max / standard | Sagar | #9 | `<W6>` | |
| 6 | Cross-team review given and received | Both | #10 | `<W6>` | |
| 7 | Improvement: train with noise augmentation, before/after (**Review 3**, lead Sagar) | Maruf | #11 | `<W7>` | |
| 7 | Figures, error and subgroup analysis | Maruf | #12 | `<W7>` | |
| 7 | Ethics essay drafts | Both | #13 | `<W7>` | |
| 8 | Report integration, evidence pack, peer forms round 2, presentation | Sagar (report), Maruf (slides) | #14 | `<W8>` | |
