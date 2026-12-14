# FA3: role-specialized small models against one model

This folder is the shared copy of the FA3 track of our CS 682 project: the code, the training data, every evaluated checkpoint, every generated app and grade of record, the pre-registered plan and the poster. With it any team member can check a number, rerun an evaluation at a small or the full scale, or train a checkpoint again, on Unity, without access to anyone's laptop or Drive.

Questions go to Payu (FA3 track).

## The result in short

- Question: at a comparable parameter budget, does a planner, coder, debugger pipeline of role-specialized small models build better static web apps than one model, when all are fine-tuned on the same data?
- Decision by the rule fixed before training: specialization is not shown at this sample size. The primary contrast is positive in one family (Gemma 4), shows no difference in one (Qwen3.5) and cannot be evaluated in one (Llama 3.2, at the floor).
- One larger model beats three small specialists in the same scaffold, and after fine-tuning a single call beats the scaffold.
- The fine-tuned scaffolds are weak because of two defects of dataset v1 (looping planners, debuggers that approve almost everything). Details and every number: `docs/RESULTS.md`.

## Start here

1. `docs/RESULTS.md`
   - The findings, with every table of record and its limits.
2. `docs/REPRODUCE.md`
   - How to check the files, rerun an evaluation at any scale, grade it, compare it with the record, and train a checkpoint.
3. `poster/poster.pdf`
   - The poster. `poster/CHECKLIST.md` lists what is still open before submission.

## Layout

| Path | What it holds | Change it? |
| --- | --- | --- |
| `README.md`, `docs/` | this documentation | ask first |
| `record/` | results of record: grade and comparison files (`results/`), every generated app and call log (`runs/`), Design2Code score files (`d2c_scores/`), the plan (`PLAN.md`), hash lists | no, read only |
| `src/` | the code that produced the record, as one verified snapshot: `train/`, `data/`, `eval/`, `colab/`, `frozen/` (pipeline, grader and the 35 dev specs) | no, except new tier files in `src/eval/tiers/` |
| `unity/` | the Unity route for evaluation and grading: `eval.sbatch`, `grade.sbatch`, `lib.sh` | no |
| `ckpt/` | LoRA adapters, one folder per checkpoint. `docs/CHECKPOINTS.md` lists them | add new names only |
| `data/` | dataset v1 and its variant without the W12 supplement. `docs/DATA.md` | no |
| `configs/`, `code/` | training configs and the training job files used on Unity | add new configs only |
| `runs/`, `logs/` | training logs of the recorded checkpoints | no |
| `repro/` | everything a rerun writes: `runs/`, `results/`, `logs/`. `repro/ckpt/` links each checkpoint name to its folder | yes, this is your workspace |
| `d2c/`, `wb/` | work folders of the Design2Code scoring and the Web-Bench probe | no |
| `poster/` | poster PDF, LaTeX source, figure script | ask first |

Large files that can be created again are not in this folder but on the scratch workspace `/scratch3/workspace/jdcoombs_umass_edu-cs682-fa3`: the base models, merged checkpoints, caches. That workspace expires on 2026-12-23 (`docs/REPRODUCE.md` section 8).

## Rules

1. Nothing in `record/` is ever changed. A rerun gets its own name and lands in `repro/`. The job scripts refuse to write over an existing result.
2. The sealed final test set (`~/682_project/d2/eval/specs/final`) is not opened, listed, run or graded. Every FA3 number is from the 35 dev specs.
3. `~/682_project/d2` belongs to the earlier study (W12). FA3 reads a few files there and writes nothing.
4. No tokens, passwords or keys in this folder, in a config or on a command line. The jobs here need none: models and data are local.
5. The team's own limit on this account is 4 GPU jobs and 2 CPU jobs, counting pending ones, shared with the W12 study. Look at `squeue -u $USER` before you submit.
6. The home quota is small. Keep large outputs on scratch. The job scripts already do.

## What the names mean

- Families: `qwen35` (Qwen3.5 4B, 2B, 0.8B), `llama32` (Llama 3.2 3B, 1B), `gemma4` (Gemma 4 E4B, E2B).
- Cells: `G-single` (larger model, one call), `G-scaffold` (larger model in all three roles), `S-scaffold` (three small specialists), `Gs-scaffold` (one small model in all roles), `S-single` (small model, one call).
- Tiers: `base` (untrained), `fa3` (fine-tuned on dataset v1), `fa3s2` (second training seed), `fa3ns` (v1 without the W12 supplement, Qwen3.5 only), `w12` (checkpoints of the earlier study, Qwen3.5 only).
- Primary contrast: `S-scaffold` minus `Gs-scaffold` in the `fa3` tier.
- W12: our earlier study, whose teacher-generated apps also supply part of dataset v1.
