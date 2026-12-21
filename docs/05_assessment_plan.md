# Team Assessment Plan (Week 2)

Success criteria are fixed **before** any model is trained. Each one is mapped
to the course marking scheme and to the evidence that proves it. "Who assesses"
names the member who collects the evidence and rates it at the milestone review.
The other member checks the rating.

## Technical objectives (set in Week 2)

| ID | Objective | Measurable target | Evidence |
|---|---|---|---|
| O1 | Beat last year's VAEG-MW on real nuclei images | U-Net test AJI ≥ VAEG-MW AJI + 0.15 | `baseline_test.csv`, `main_metrics_unet.csv` |
| O2 | Good pixel-level segmentation | test pixel F1 (Dice) ≥ 0.85 | `main_metrics_unet.csv` |
| O3 | Choose capacity by evidence | three capacities compared on **validation** | `capacity.csv`, `fig_capacity_val_loss.png` |
| O4 | Know what each technique contributes | ablation of 5 techniques + plain baseline | `ablation.csv` |
| O5 | Keep last year's noise robustness | after improvement, AJI drop at Gaussian σ=25 ≤ 0.10 vs clean | `noise_robustness.csv` |
| O6 | Reproducible | one command re-creates all tables, seeds fixed | `run_all.sh`, README |
| O7 | Fair across image types | report AJI per modality; no modality worse than the classical baseline | `subgroup_modality_aji.csv` |

## Assessment criteria, weights and assessors

| Criterion (marking-scheme part) | Indicator / evidence | Weight | Who assesses |
|---|---|---|---|
| Technical development (A, 25) | Data pipeline documented; U-Net justified; 3 capacities; reproducible repo | 25 % | Maruf rates data pipeline and capacity runs; Sagar rates training loop and ablation |
| Project evaluation (B, 15) | Metrics, confusion matrix, curves, 2 baselines, ablation, improvement before/after, objectives O1–O7 reviewed | 15 % | Sagar rates the capacity and scaling evidence; Maruf rates the ablation and improvement evidence |
| Team management (C, 15) | Charter, plan, weekly meeting log, risk register updated each review, PRs and issues for every task, leadership rotation record | 15 % | Sagar (Team Leader M1/M3) |
| Assessment leadership (D, 15) | 3 milestone reviews with forms and follow-up, cross-team review given and answered, 2 rounds of peer forms, reflection | 15 % | Lead of each review; reflection by both |
| Team ethics essay (E, 10) | ≥ 4 themes, risk table, mitigations actually applied, ≥ 5 credible sources | 10 % | Both write; Sagar coordinates, Maruf checks |
| Individual essays (E, 10) | Written alone; clear position; counter-argument; linked to project | 10 % | Each member self-checks against the rubric (not peer-rated) |
| Clarity & viva (10) | Report follows template; every number traceable to a CSV; both can explain all code | 10 % | Both (mock viva in week 8) |

## Rating scale used in milestone reviews
4 = meets criterion with evidence · 3 = mostly met, minor gaps · 2 = partly met, action needed · 1 = not met.
A rating needs a link to the evidence (commit, PR, file or table). Opinions alone are not accepted.
