# Appendix A: Team Charter

**Project:** Deep learning nuclei segmentation: does a U-Net fix what last year's VAEG-MW could not?
**Course:** Deep Learning, Team Assignment · **Date registered:** `<WEEK1_DATE>`

> Team-size note: the brief asks for 3–5 members. Our instructor approved a
> two-member team. Every role below is therefore held by one of two people,
> and leadership rotates Sagar → Maruf → Sagar across the three milestones.

## Members and roles

| Member | Roll | Primary roles | Secondary roles |
|---|---|---|---|
| Sagar | `<ROLL_SAGAR>` | Team Leader (Milestones 1 & 3); data & model architecture | Data pipeline, classical baselines, U-Net design, capacity and scaling training runs; ethics and documentation coordination |
| Maruf | `<ROLL_MARUF>` | Team Leader (Milestone 2); training & evaluation | Metrics, training loop, ablation and noise-augmentation training runs, figures; assessment and review-form coordination |

**Both members write code, train models and run experiments.** Each owns
whole experiments end to end (code, training runs, results and the report
section about them), so the commit history shows both doing technical work.
The areas above say who coordinates what, not who does the deep learning.

## Purpose
Find out, with fair and reproducible evidence, whether adding a deep
learning step improves nuclei segmentation over our classical VAEG-MW
pipeline from last year's DIP lab. Report the answer honestly even if
the answer is "only partly".

## Communication
- **Day to day:** WhatsApp group (quick questions, reminders).
- **Work tracking:** GitHub Issues and the GitHub Project board on the team repository. Every task is an issue with an owner and a due date.
- **Code:** GitHub. Each change goes on its own branch and is merged by pull request after the other member reviews it.
- **Files:** the repository `docs/` folder (no loose files in chat).

## Meetings
- One meeting a week (in person after the lab or on Google Meet), about 30 minutes, plus a milestone review in weeks 3, 5 and 7.
- The current Team Leader sets the agenda the day before and writes the meeting log, including decisions and action items.

## Decision-making
- Technical choices are settled by evidence: the option that scores better on the **validation** split wins. The test split is never used for choices.
- Other decisions need both members to agree. If we cannot agree within one meeting, the current Team Leader decides and records the reason in the meeting log.

## Conflict resolution
1. Raise it early and privately, about the work and not the person.
2. If it is not solved, discuss it at the next weekly meeting with the evidence (issues, commits).
3. If it is still not solved, or one member's contribution becomes unequal, tell the instructor early, as the brief requires.

## Standards
- Seeds fixed and results produced only by the committed scripts. No hand-edited numbers.
- Every source, library, dataset and pre-trained model is cited.
- Missed deadlines are flagged in the issue at least 24 h in advance.

**Signatures:** Sagar ____________  Maruf ____________  Date ________
