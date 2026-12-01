# FA3 poster review

Written 2026-11-24. Reviewed: `poster/poster.tex`, `poster/poster.pdf` (built 2026-11-23 21:02 Eastern), the six figures in `poster/figures/`, `poster/make_figures.py`, `poster/data/plan_split.json`, `poster/style/fa3poster.sty`, `poster/CHECKLIST.md`.

Update of 2026-11-25: the 13 required edits were applied and the poster was rebuilt. See section 8 at the end. Sections 0 to 7 describe the previous version, kept as `poster/prev/poster_2026-11-24.pdf`.

At the time of the review nothing in `poster/` was edited, and this file was the only file written there. No figure was rebuilt and no LaTeX was compiled, so every proposed edit below still needs a rebuild and a check that the three columns end above the footer.

Short names for the sources used in the tables:

SUM
- `research/fa3/v1_summary.md`

AUD
- `research/fa3/audit_v1.md`

PLAN
- `research/fa3/eval/PLAN.md`

ALL, QS, QP, QN, GS, GP, D2C
- `compare_all.md`, `compare_qwen35_seeds.md`, `compare_qwen35_pooled.md`, `compare_qwen35_ns.md`, `compare_gemma4_seeds.md`, `compare_gemma4_pooled.md`, `d2c_contrasts.md`, all in `research/fa3/eval/results/fa3-dev/`

PAR
- `research/fa3/eval/results/params-fa3/params.md`

STAT
- `research/fa3/status.md`, single sections only

README
- `research/fa3/README.md`

PROP
- `tex_files/proposal.tex`

GUIDE
- `personal_DONOTCOMMIT/project-guideline.md`

FIG, SPLIT
- `poster/make_figures.py`, `poster/data/plan_split.json`

## 0. Summary

Count
- 133 items checked (numbers, labels, claims). 126 match their source: 109 without remark and 17 with a note on wording or labeling. 5 are errors of fact. 2 could not be verified from the project files.
- Every number printed on the poster matches its source file. The five errors are in descriptions and scope statements, not in digits.

Errors of fact (details in section 1, fixes in section 4.1)
1. Section 10, third bullet. The 14 apps are described as apps "in which the specialists' planner failed and the default plan took over". That describes 57 apps. The 14 are the apps where the specialists ran on the default plan and the union model ran on its own plan (AUD C2).
2. Sections 1 and 6. "One small model of the same size" and "at fixed size" do not hold for the Qwen3.5 debugger role (0.8B in S-scaffold, 2B in Gs-scaffold). The audit asks for a footnote (AUD D4 and section 4). The poster has none.
3. Section 4, last bullet. "Every number here is from the development set" is false for section 9 (Design2Code, 100 pages).
4. Section 2, caption. "Each role is one model call" contradicts the diagram notes on the same panel (2 plan tries, one file per call, repair rounds) and the recorded 5.1 to 5.8 calls per app in the fine-tuned scaffold cells (ALL, cost table).
5. Reference line. "Full references and all result files are in the project report and repository" is not true today: no report draft exists (`personal_DONOTCOMMIT/2026-11-24/fa3_handoff4.md` line 109) and `research/` and `poster/` are untracked in git (`git status`, read on 2026-11-24).

Top five edits by importance
1. Correct the description of the 14 apps (4.1, edit 1).
2. Post-hoc bullet of section 6: add the second-seed interval and the sentence that the decision is not recomputed (4.2, edit 6).
3. Say "on dataset v1" where the scaffold loses to the single call, in sections 5 and 11 (4.2, edits 7 and 8).
4. Add the Qwen3.5 debugger size note (4.1, edit 2).
5. Replace "The data decides ... break the scaffold" with inference wording (4.2, edit 12).

Readiness
- Not ready to submit as it stands. Open: 5 errors of fact (edits 1 to 5), six edits required by the binding wording rules (edits 6 to 11), 2 inferences stated as fact (edits 12 and 13), and the nine checklist items. Order of work in section 6.

## 1. Check of every number, label and claim

Result values used: `match`, `match, see note` (the value or fact agrees with the source, a wording or labeling note follows in section 2 or 4), `MISMATCH` (error of fact), `unverifiable` (the project files do not contain the fact).

### Header

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| H1 | Title | identical title | PROP line 24 | match |
| H2 | Five author names and their order | same names, same order | PROP line 27 | match |
| H3 | "CS 682, University of Massachusetts Amherst, Fall 2026" | course "CS 682", stages dated October to December 2026 | GUIDE lines 1 and 19 to 25 | match |

### Section 1, research question

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| 1.1 | Prior work sentence (MetaGPT roles, FireAct step-level fine-tuning, Belcak et al. position) | the same three takeaways | PROP lines 54 to 63 | match |
| 1.2 | Question text | "under a comparable parameter budget, does a pipeline of role-specialized small models (planner, coder, debugger) build better static web apps than one generalist of the same family, when all of them are fine-tuned on the same real-code trajectories?" | PLAN line 7 | match |
| 1.3 | "One primary contrast, fixed before any training run" | addendum of 2026-11-22 22:00 UTC, "before any full training run", one primary contrast. A trainer smoke test is dated 21:26 UTC the same day | PLAN lines 128 to 140, STAT section 19 heading | match, see note |
| 1.4 | "against one small model of the same size trained on the union of the role data" | true for Gemma 4 (E2B) and Llama 3.2 (1B). In Qwen3.5 the S-scaffold debugger is 0.8B and the Gs-scaffold model is 2B | AUD D4, PAR lines 25 and 26 | MISMATCH |
| 1.5 | "It separates specialization from model size." | the plan names the contrast "specialization at fixed model size" | PLAN line 140 | match, see note |

### Section 2, scaffold diagram

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| 2.1 | Flow: spec, planner, coder, debugger, app, browser workflows, with a repair loop | planner, coder, debugger pipeline with repair rounds, graded by browser workflows | SUM sections 2 and 7, PLAN lines 39 to 47 | match |
| 2.2 | "files, contract, 2 tries, then a default plan" | the plan carries a contract field. When both plan calls are cut the pipeline uses its default plan | SUM section 7, AUD B1 and C2 | match |
| 2.3 | "one file per call" | 289 to 290 code calls for 105 apps in the fine-tuned Gemma 4 scaffold cells, which is consistent. The pipeline source was not opened | STAT section 77 table | unverifiable |
| 2.4 | "audit: PASS or FAIL, then fix" | debugger rows are audit rows (PASS or FAIL) and fix rows | STAT section 63 | match |
| 2.5 | Caption: "The pipeline is frozen and identical for every cell." | frozen runner and pipeline files, checked by hash before every run. The two single-call cells do not run the pipeline | PLAN line 21, AUD D2 | match, see note |
| 2.6 | Caption: "Each role is one model call with its own prompt." | 5.1 to 5.8 calls per app in the fine-tuned scaffold cells, 119 to 172 plan calls and 289 to 290 code calls for 105 apps in Gemma 4 | ALL cost table, STAT section 77 | MISMATCH |
| 2.7 | Caption: "The single-call baseline writes the whole app in one reply." | 1.0 calls per app in every single-call cell | ALL cost table | match |

### Section 3, cells and families

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| 3.1 | G-single: larger model, one call, trained on whole apps | served model `fa3-<family>-wholeapp` | PAR, SUM section 2 | match |
| 3.2 | G-scaffold: larger model in all three roles, all role rows | served model `fa3-<family>-rolefmt` | PAR, SUM section 2 | match |
| 3.3 | S-scaffold: three small specialists, one role each | `-planner`, `-coder`, `-debugger` | PAR, SUM section 2 | match |
| 3.4 | Gs-scaffold: one small model in all three roles, all role rows | `-rolefmt-small`, trained on the union of the role sets | PAR, PLAN line 135 | match |
| 3.5 | S-single: small model, one call, whole apps | `-wholeapp-small` | PAR, PLAN line 136 | match |
| 3.6 | Qwen3.5: 4B, specialists 2B, 2B, 0.8B, ratio 1.07 | 1.074 | PAR line 52 | match |
| 3.7 | Llama 3.2: 3B, three 1B, ratio 1.15 | 1.154 | PAR line 50 | match |
| 3.8 | Gemma 4: E4B, three E2B, 1.86 loaded, 1.47 effective | 1.855 and 1.467 (base), 1.861 and 1.473 (fine-tuned) | PAR lines 47 and 48 | match |
| 3.9 | "The shaded rows are the primary contrast: S-scaffold minus Gs-scaffold." | primary contrast of the addendum | PLAN line 140 | match |
| 3.10 | "G-scaffold minus Gs-scaffold measures size, scaffold minus single call measures the pipeline." | named secondary contrasts | PLAN lines 143 to 145 | match |

### Section 4, training and evaluation

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| 4.1 | Planner 385 rows | 385 | SUM section 2, AUD C1 | match |
| 4.2 | Coder 964 | 964 | SUM section 2, AUD C1 | match |
| 4.3 | Debugger 6,780 | 6,780 | SUM section 2, AUD C1 | match |
| 4.4 | Whole app 413 | 413 | SUM section 2 | match |
| 4.5 | "358 person-written web apps and pages from The Stack v2" | 358, person-written files with recorded edits to references | SUM section 2, README line 27 | match |
| 4.6 | "task texts written by a model, plans derived by rule" | same wording | README line 27 | match |
| 4.7 | "SWE-smith JavaScript and TypeScript bug fixes for the debugger" | SWE-smith JavaScript and TypeScript instances | SUM section 2, README line 26 | match |
| 4.8 | W12 supplement "12% to 33% of the tokens" | "12% to 33% of completion tokens per file" | SUM section 2 | match, see note |
| 4.9 | "LoRA rank 16, 2 epochs, one recipe for every checkpoint" | rank 16, 2 epochs, one recipe for all 21 checkpoints | SUM section 2 | match |
| 4.10 | "Tiers: untrained (base) and fine-tuned" | base and FA3 v1 (the Qwen3.5 extra tiers appear in section 7) | SUM section 2 | match |
| 4.11 | "35 app specifications with scripted browser workflows" | 35 dev specs with browser workflows | SUM section 2, PLAN line 41 | match |
| 4.12 | "3 inference seeds, 105 apps per cell" | 3 inference seeds, 105 apps per cell | SUM section 2 | match |
| 4.13 | "Metric: mean share of workflows passed per spec" | mean per-spec workflow pass rate | SUM section 2, PLAN line 43 | match |
| 4.14 | "95% bootstrap intervals over specs, paired differences" | 95% percentile bootstrap over specs, 10,000 resamples, paired per spec | SUM section 2, PLAN line 45 | match |
| 4.15 | Decision rule: above 0 with an interval excluding 0 in at least two evaluable families | "Supported" branch of the rule. The rule also has a "refuted" branch and "otherwise: not shown" | PLAN lines 151 to 153 | match |
| 4.16 | Floor: mean under 5% or over 80% of apps pass nothing | same | PLAN line 158 | match |
| 4.17 | "Two arms at the floor are not evaluable." | same | PLAN line 159 | match |
| 4.18 | "A sealed final test set was never opened." | never opened. The audit discloses three folder names seen in a listing, no file read | SUM line 3, AUD A5 | match |
| 4.19 | "Every number here is from the development set." | section 9 reports Design2Code, 100 pages, not the dev set | SUM section 9, D2C | MISMATCH |

### References line

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| R1 | MetaGPT (Hong et al.), FireAct (Chen et al.), Small Language Models are the Future of Agentic AI (Belcak et al.) | same first authors | PROP lines 103 to 105 | match |
| R2 | Design2Code (Si et al.), SWE-smith (Yang et al.), The Stack v2 (Lozhkov et al.) | these three author names occur in no other project file. The proposal lists SWE-smith without an author | PROP line 108 | unverifiable |
| R3 | "Full references and all result files are in the project report and repository." | no report draft exists. `research/` and `poster/` are untracked in git | `fa3_handoff4.md` lines 34 and 109, `git status` | MISMATCH |

### Section 5, functional accuracy

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| 5.F1 | Figure title, y axis label, legend, three panel titles with model sizes | 35 dev specs, base and FA3 v1 tiers, sizes as in section 3 | SUM sections 2 and 3 | match |
| 5.F2 | 30 bars and whiskers | script reads `mean_rate` and `ci95` of each cell from `compare_all.json`. All 30 bar heights compared by eye with the table | FIG lines 84 to 106, ALL cells table | match |
| 5.F3 | 10 floor marks (3 in Qwen3.5, 7 in Llama 3.2, none in Gemma 4) | same 10 cells carry "floor" | ALL cells table | match |
| 5.1 | Qwen3.5 4B single call +22.0 | +22.0 [+11.0, +33.8] | ALL line 74 | match, see note |
| 5.2 | Llama 3.2 3B single call +16.2 | +16.2 [+8.8, +24.7] | ALL line 94 | match |
| 5.3 | "lowers every Gemma 4 cell by 13 to 32 points" | -12.6, -18.3, -19.0, -32.3, -17.7 | ALL lines 110 to 114 | match |
| 5.4 | Scaffold against single call: -16.9 [-23.4, -10.7] over families | same, G-scaffold minus G-single, three families | ALL line 133 | match, see note |
| 5.5 | Larger model in all roles +16.4 [+10.3, +22.3] above the small one | same | ALL line 132 | match |
| 5.6 | Specialists -14.0 [-19.3, -8.9] under the larger model in the same scaffold | same | ALL line 131 | match |
| 5.7 | Caption: whiskers are 95% bootstrap intervals over the 35 specs, f marks the floor | same | ALL line 1 | match |

### Section 6, primary contrast

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| 6.F1 | Qwen3.5, seed 1234: -5.4 [-12.3, +0.9] | same | QS line 25 | match |
| 6.F2 | Qwen3.5, seed 4321: -1.9 [-10.1, +6.4] | same | QS line 49 | match |
| 6.F3 | Qwen3.5, pooled: -3.6 [-10.0, +2.3] | same | QP line 26 | match |
| 6.F4 | Llama 3.2, seed 1234: +2.1 [-0.1, +4.8] | same, not evaluable | ALL line 47 | match |
| 6.F5 | Gemma 4, seed 1234: +10.3 [+1.6, +18.8] | same | GS line 24 | match |
| 6.F6 | Gemma 4, seed 4321 (post-hoc): +6.5 [-2.3, +15.4] | same | GS line 48 | match |
| 6.F7 | Gemma 4, pooled (post-hoc): +8.4 [+1.0, +15.9] | same | GP line 22 | match |
| 6.F8 | Gemma 4 base, identical weights: -3.0 [-10.2, +5.0] | same | GS line 32, AUD C3 | match |
| 6.F9 | Row labels: seeds 1234 and 4321, "(post-hoc)" on both new Gemma 4 rows, "(both arms at the floor)" for Llama 3.2, "identical weights in both arms" | first seed 1234 for every checkpoint, second seed 4321, Gemma 4 second seed post-hoc | PLAN line 170, STAT section 88, AUD C3 | match |
| 6.F10 | Gray band from -10.2 to +5.0 | the interval of the Gemma 4 base contrast | FIG lines 125 and 126 | match |
| 6.F11 | Legend: "first training seed (decision rule)" | the decision uses first seeds only | SUM section 4 | match |
| 6.1 | "Decision by the rule fixed in advance: not shown at this sample size." | same | ALL line 50 | match |
| 6.2 | One evaluable family above 0 (Gemma 4), one no difference (Qwen3.5), Llama 3.2 at the floor | 1 above 0, 0 below, 2 evaluable of 3 | ALL line 50 | match |
| 6.3 | Post-hoc second seed "keeps the sign at two thirds of the size" | +6.5 against +10.3, the summary's own words | SUM section 1 | match |
| 6.4 | "Pooled: +8.4 [+1.0, +15.9]." | same | GP line 22 | match, see note |
| 6.5 | "Both Gemma 4 arms are 17 and 29 points under their untrained cells." | pooled over both seeds -17.3 [-26.5, -8.4] and -28.7 [-39.6, -18.2]. First seed alone -19.0 and -32.3 | GP lines 43 and 44, ALL lines 112 and 113 | match, see note |
| 6.6 | "The role split loses less than the union model. Neither improves." | the audit's wording | AUD section 4, SUM section 1 | match |
| 6.7 | Section title "specialization at fixed size" | the plan's name for the contrast. Not at fixed size in the Qwen3.5 debugger role | PLAN line 140, AUD D4 | match, see note |
| 6.8 | Caption: gray band is the same contrast between two cells with identical weights | Gemma 4 base tier, same E2B files in both cells | AUD C3 | match |

### Section 7, ablation and controls

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| 7.F1 | 16 bars (four Qwen3.5 cells, four training conditions) | script reads `compare_qwen35_ns.json`. All 16 bar heights compared by eye with the table | FIG lines 157 to 178, QN cells table | match |
| 7.F2 | 5 floor marks | S-scaffold base, FA3 and no-supplement, S-single base and no-supplement | QN cells table | match |
| 7.F3 | Caption: W12 is the earlier study, trained on teacher-generated apps only | "W12 is synthetic teacher-generated apps" | PLAN line 62 | match |
| 7.1 | Without the supplement "the 4B cells fall 40 points under W12" | -40.3 [-50.6, -29.4] and -39.9 [-50.1, -29.2] | QN lines 72 and 73 | match |
| 7.2 | "and below the untrained model" | -10.2 [-19.4, -1.3] and -27.2 [-38.1, -16.3] | QN lines 68 and 69 | match |
| 7.3 | "On this suite the value of v1 lies in its teacher-written rows." | the summary marks this as INFERENCE | SUM section 6 | match, see note |
| 7.4 | "A second training seed moves a cell by 1 to 7 points." | Qwen3.5 -3.0, +1.4, -2.1. Gemma 4 +3.5 and +7.3 | QS lines 55 to 57, GS lines 51 and 52 | match |
| 7.5 | "The Qwen3.5 contrast stays negative, the Gemma 4 contrast stays positive." | -5.4 and -1.9, +10.3 and +6.5. Both second-seed intervals include 0 | QS, GS | match, see note |

### Section 8, efficiency

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| 8.F1 | 15 points, x axis "Wall-clock seconds per app, 8 apps in flight on one A100" | script reads `wall_s` and `mean_rate` of the fine-tuned cells. All 15 positions compared by eye with the table | FIG lines 252 to 271, ALL cost table, SUM section 8 | match |
| 8.F2 | Caption: fine-tuned cells, 105 apps per cell | same | ALL cost table | match |
| 8.1 | Most accurate fine-tuned cell in every family is the single call of the larger model | 53.3, 16.8, 64.8 | ALL cells table | match |
| 8.2 | "No scaffold cell beats it at any cost." | same statement | SUM section 8 | match |
| 8.3 | "The specialists are the most expensive cell" | highest wall time per app and GPU time in each family | SUM section 8 table | match |
| 8.4 | "three servers hold the GPU 1.6 to 3.0 times as long as the larger model in the scaffold" | same range, from GPU seconds per cell | SUM section 8 | match, see note |

### Section 9, Design2Code

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| 9.F1 | Base G-scaffold 0.84 | 0.8378 | D2C line 5 | match |
| 9.F2 | Base single call 0.78 | 0.7792 | D2C line 6 | match |
| 9.F3 | Base S-scaffold 0.54 | 0.5383 | D2C line 7 | match |
| 9.F4 | W12 G-scaffold 0.85 | 0.8538 | D2C line 8 | match |
| 9.F5 | W12 single call 0.60 | 0.6036 | D2C line 9 | match |
| 9.F6 | W12 S-scaffold 0.76 | 0.7600 | D2C line 10 | match |
| 9.F7 | FA3 G-scaffold 0.38 | 0.3837 | D2C line 11 | match |
| 9.F8 | FA3 single call 0.33 | 0.3292 | D2C line 12 | match |
| 9.F9 | FA3 S-scaffold 0.46 | 0.4608 | D2C line 13 | match |
| 9.F10 | Zero pages, base G-scaffold 2 | 2 | D2C line 5 | match |
| 9.F11 | Zero pages, base single call 11 | 11 | D2C line 6 | match |
| 9.F12 | Zero pages, base S-scaffold 36 | 36 | D2C line 7 | match |
| 9.F13 | Zero pages, W12 G-scaffold 3 | 3 | D2C line 8 | match |
| 9.F14 | Zero pages, W12 single call 27 | 27 | D2C line 9 | match |
| 9.F15 | Zero pages, W12 S-scaffold 17 | 17 | D2C line 10 | match |
| 9.F16 | Zero pages, FA3 G-scaffold 56 | 56 | D2C line 11 | match |
| 9.F17 | Zero pages, FA3 single call 63 | 63 | D2C line 12 | match |
| 9.F18 | Zero pages, FA3 S-scaffold 48 | 48 | D2C line 13 | match |
| 9.F19 | Title: Qwen3.5, 100 pages, official scorer | official scoring, 100 pages, Qwen3.5 only | D2C line 1, SUM section 9 | match |
| 9.F20 | Caption: zero pages score zero on four of five metrics | column "Zero on four metrics" | D2C line 3 | match |
| 9.1 | "costs the 4B model 0.45 to 0.53 on four of five metrics" | -0.454, -0.534, -0.472, -0.512 (G-scaffold) and -0.450, -0.514, -0.466, -0.488 (single call) | D2C lines 26 and 27 | match |
| 9.2 | "More than half of its pages are cut at the token limit, mostly one line repeated." | 56 and 63 pages at zero, each with a call cut at the limit, most cut files one line repeated | SUM sections 1 and 9 | match |

### Section 10, failure analysis

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| 10.F1 | Left panel, 18 bars: share of apps on the default plan | `planner_fallback` over 105 runs. Base 3, 2, 1, then 0, 6, 6, then 0, 0, 0. Fine-tuned 18, 43, 29, then 30, 38, 41, then 8, 64, 57 | FIG lines 216 to 218, ALL counters table, SUM section 7 | match |
| 10.F2 | Right panel, 8 pairs: pass rate on a fine-tuned plan and on the default plan | for example Gemma 4 S-scaffold 20.4% and 38.6%, Gs-scaffold 5.2% and 29.3% | SPLIT, AUD C2, STAT sections 58 and 88 | match, see note |
| 10.F3 | Right panel group label "Gemma 4, seed 2" | run `dev-gemma4-fa3s2-colab`, training seed 4321, post-hoc | FIG line 225, STAT section 88 | match, see note |
| 10.F4 | Caption: "(not randomized)" | "The split is not randomized" | SUM section 7 | match |
| 10.1 | "190 of the 343 Stack v2 planner targets are id lists derived by rule" | 190 of 343 | AUD B1, SUM section 7 | match |
| 10.2 | "Fine-tuned planners copy the form and repeat ids until the token limit." | id-list contracts in 44 of 48, 34 of 41 and 86 of 97 completed fine-tuned Gemma 4 plans, 0 of 315 base plans, cut plans end in repeated ids | AUD B1 | match |
| 10.3 | "Apps that escape to the default plan score higher in every Qwen3.5 and Gemma 4 cell." | true in all 11 entries of the split file | SPLIT, SUM section 7 | match |
| 10.4 | "Fine-tuned debuggers approve 88% to 100% of first audits" | 88% to 100% | SUM section 7 | match |
| 10.5 | "(untrained: 0% to 42%)" | not written in SUM. Reproduced from the counters `first_audit_pass` over `audits` of the nine base scaffold cells, from 0 of 72 to 43 of 103 | ALL counters table | match |
| 10.6 | "26% to 84% of the approved small-model apps pass nothing" | not written in SUM as a range. Reproduced from `zero_among_pass` over `first_audit_pass` of the six fine-tuned small-model cells, from 20 of 76 to 47 of 56 | ALL counters table | match |
| 10.7 | "77% of the FAIL examples in v1 name one changed line." | 1,229 of 1,588 FAIL targets (77%) name exactly one line | AUD B2 | match |
| 10.8 | "So the primary contrast compares two damaged systems." | both arms use a planner and a debugger trained on these rows | SUM section 7 | match |
| 10.9 | "6.9 of the 10.3 points come from 14 apps" | 14 apps, share +6.9 of +10.3 | AUD C2 table | match |
| 10.10 | "in which the specialists' planner failed and the default plan took over" | the 14 apps are the row "default / own": specialists on the default plan (53.3%) and the union model on its own plan (1.2%). The specialists lost the plan in 57 apps | AUD C2 table, SUM section 4 | MISMATCH |

### Section 11, conclusions

| ID | Poster item | Source value | Source | Result |
| --- | --- | --- | --- | --- |
| 11.1 | "Role specialization at fixed model size is not shown." | decision line | ALL line 50 | match |
| 11.2 | "One family of two is positive, and that gap is a smaller loss, not a gain." | one of two evaluable families, both Gemma 4 arms under base | SUM sections 1 and 4 | match |
| 11.3 | "At a comparable budget one larger model beats three small specialists" | -14.0 [-19.3, -8.9]. The summary says "comparable or larger" budget | SUM section 1 | match |
| 11.4 | "after fine-tuning a single call beats the scaffold" | -16.9 and -10.1, "a result about dataset v1" | SUM sections 1 and 10, AUD B3 | match, see note |
| 11.5 | "The data decides. Rule-derived plans and one-line bug labels break the scaffold." | both defects are verified (AUD B1, B2). Their effect on the score is "strong circumstantial evidence, not a controlled result" and "not tested by an intervention" | SUM sections 7 and 10 | match, see note |
| 11.6 | "Teacher-written rows carry the gains." | INFERENCE, from the Qwen3.5 no-supplement control only | SUM section 6 | match, see note |
| 11.7 | "Limits: development set only, one training seed for most checkpoints, Llama 3.2 at the floor." | three of the ten limits listed | SUM section 10 | match |

### Notes on the "see note" items

1.3 and 1.5
- The plan says "before any full training run". A trainer smoke test already existed. "Fixed before any full training run" is the exact phrase. The Qwen3.5 size caveat of 1.4 applies to 1.5.

2.5
- The two single-call cells do not use the pipeline. "Identical for every scaffold cell" is exact.

4.8
- The source says "completion tokens per file". The poster drops both qualifiers.

5.1
- The +22.0 is the primary (strict parse) value and is correct. The same file reports a secondary lenient re-parse of single-call replies (PLAN line 64). Under it the Qwen3.5 4B base cell is 47.5 [38.5, 56.7] instead of 31.3, and fine-tuned minus base is +5.8 [-3.1, +14.7] (ALL lines 182 and 210). For Llama 3.2 and Gemma 4 the lenient values equal the strict ones. SUM does not mention this. A reader of `compare_all.md` can raise it.

5.4, 11.4
- Binding rule: this result is worded as a result about dataset v1. See section 2, rule 3.

6.4
- The text quotes only the pooled interval, which excludes 0. The second seed alone (+6.5 [-2.3, +15.4], interval includes 0) is in the figure but not in the text, and no sentence says that the decision is not recomputed. See section 2, rule 4.

6.5
- 17 and 29 are the pooled values and include post-hoc data. The label "pooled" is missing.

6.7
- Same Qwen3.5 debugger caveat as 1.4.

7.3, 11.5, 11.6
- Inference stated as fact. See section 2, last block.

7.5
- The Gemma 4 seed is not labeled post-hoc in this bullet. See section 2, rule 5.

8.4
- The 1.6 to 3.0 is a ratio of GPU seconds per cell (for Gemma 4: 1,673 against 551). The figure next to it shows wall-clock seconds per app (97.1 against 24.7), so the range cannot be read off the figure.

10.F2
- The figure splits each cell in two groups (own plan, default plan), as the audit does. SUM section 7 quotes 38.6% against 27.8% for Gemma 4 S-scaffold. That 27.8% comes from a three-way split (STAT section 77: 34 apps on a fine-tuned plan without a cut code call), while the figure's 20.4% covers all 48 own-plan apps. Both are of record. A presenter has to know which one the figure shows.

10.F3
- Not labeled post-hoc, and named "seed 2" while the forest plot says "seed 4321". See section 2, rule 5.

## 2. Wording check against the binding audit rules

Rule 1. Gemma 4 is worded only as "the role-split system lost less than the union system under v1 training", never "specialization helps".
- Met in substance. Section 6: "The role split loses less than the union model. Neither improves." Section 11: "that gap is a smaller loss, not a gain." No sentence on the poster says or implies that specialization helps.
- Gap: the words "under v1 training" are missing in section 6.
- Gap: the audit asks for the split by plan outcome "next to" the contrast (AUD section 4). The poster has one row of the split, in another column (section 10, third bullet), and describes that row incorrectly (item 10.10).

Rule 2. Both arms sit 17 to 29 points under base.
- Present in section 6. The values are pooled over both seeds and are not labeled as such (note 6.5).

Rule 3. The scaffold losing to the single call is a result about dataset v1.
- Not met as worded. Section 5, second bullet, and section 11, second bullet, say "after fine-tuning" without naming dataset v1. Only the following bullet in section 11 ("The data decides") points at the data.

Rule 4. The decision line is from first seeds only and is not recomputed with post-hoc data.
- Partly met. The forest legend says "first training seed (decision rule)" and the decision bullet comes first. No sentence states that the decision is not recomputed, and the bullet after it ends on the pooled interval that excludes 0.

Rule 5. The second Gemma 4 seed is labeled post-hoc.
- Met in the forest plot (two rows) and in the second bullet of section 6.
- Not met in section 7, second bullet ("the Gemma 4 contrast stays positive").
- Not met in the right panel of the failure figure ("Gemma 4, seed 2").

Rule 6. Dev set only, the sealed final set was never opened.
- Met: section 4 last bullet, section 11 limits, title of the scoreboard figure. The added sentence "Every number here is from the development set" goes too far (item 4.19).

Further audit instructions (AUD section 4)
- "Label the Gemma 4 and Llama 3.2 base contrasts as identical-weights comparisons": met for Gemma 4 (forest row and band). The Llama 3.2 base contrast is not on the poster.
- "Footnote the Qwen3.5 debugger size": not met (item 1.4).

Inference stated as fact (not one of the six rules, same risk in a harsh Q and A)
- Section 11: "The data decides. Rule-derived plans and one-line bug labels break the scaffold." The defects are verified. The causal step is marked INFERENCE in SUM section 7 and "not tested by an intervention" in SUM section 10.
- Section 7 and section 11: "the value of v1 lies in its teacher-written rows", "Teacher-written rows carry the gains". INFERENCE in SUM section 6, from one family. The poster also switches between "teacher-generated" (section 4, caption of section 7) and "teacher-written".

Terms that are fine
- The poster says "fixed in advance", never "pre-registered". That is the safer term: the plan is a dated file, not an external registration, and it is not under version control yet.

## 3. Course and owner requirements

What the course guideline says about the poster
- Only this: "There will be an in-class group presentation/poster presentation during the last week of classes. Staff will announce the individual session, order, and time limit." (GUIDE line 57) and "All submitted writing and presentation material must be in English." (GUIDE line 167).
- The guideline gives no poster size, no orientation, no submission channel, no deadline and no grading criteria for the poster. The deadline of 2026-12-02 10:00 Eastern and the content list come from the owner's instruction (STAT section 76).
- The sentence "All plots, figures, and tables must have a title, labeled axes and a caption" (GUIDE line 150) stands in the final report part. STAT section 76 records the same demand for the poster figures.

| Requirement | Source | Finding |
| --- | --- | --- |
| Size A1 | owner decision, STAT section 83 | Met. `pdfinfo` reports 2383.94 x 1683.78 pt (A1), one page |
| Orientation | not stated anywhere | Landscape was assumed. Open, see section 5 |
| Clearly motivated research question | STAT section 76 | Met, section 1 |
| Planner, coder, debugger architecture | owner's content list | Met, section 2 |
| Five configurations | owner's content list | Met, section 3 |
| Datasets and benchmarks, training and evaluation setup | STAT section 76 | Met, sections 4 and 9 |
| Functional accuracy and the primary contrast with uncertainty | owner's content list | Met, sections 5 and 6, intervals on every contrast |
| Critical ablations | owner's content list | Met, section 7 |
| Efficiency | owner's content list | Met, section 8 |
| External evaluation | owner's content list | Met for Design2Code, section 9. Web-Bench (not run) is not mentioned |
| Failure analysis, planner and debugger failures explained | owner's content list | Met, section 10 |
| Supported conclusions | STAT section 76 | Met with the wording edits of section 4 |
| Negative findings reported, floor-limited contrasts marked | owner's integrity list | Met: decision "not shown", floor marks, gray Llama 3.2 row |
| Verified results only | owner's integrity list | All digits verified. Five descriptive errors, section 0 |
| Order of sections as the owner asked | STAT section 76 | Met, sections 1 to 11 follow the list |
| English only | GUIDE line 167 | Met |
| Figure titles | STAT section 76 | Met for the six data figures. The scaffold diagram and the two tables of section 3 have a section heading and no title of their own |
| Axis labels | STAT section 76 | Met. All numeric axes are labeled with units. Category axes carry cell names |
| Captions | STAT section 76 | Met for the six data figures and the diagram. The two tables of section 3 have a sentence below them, not a caption |
| Editable source, print-ready PDF, checklist | STAT section 76 | Present |

Legibility at print size
- Sizes in the source: body 18.6 pt, small 16 pt, captions and references 14 pt (`style/fa3poster.sty`). Figures are included at column width, which is 0.318 x 80.9 cm = 25.7 cm for a figure width of 25.8 cm, so figure fonts print at their nominal size.
- Smallest text is 11.5 pt, not 12.5 pt as `CHECKLIST.md` says: the forest column header (FIG line 146), the legends of the ablation and failure figures (FIG lines 177 and 248) and the bar labels of the Design2Code figure (FIG line 288). Floor marks, the forest legend and the zero-page counts are 12 pt. This was derived from the sources, not measured on the PDF.
- Neither the guideline nor the owner's list gives a minimum size. The A3 proof of checklist item 7 is the test. A3 is half the linear size of A1, so the smallest text is 5.75 pt on the proof.
- Efficiency figure: the five cells differ by marker shape only, all in one color. In the Llama 3.2 panel the Gs-scaffold and S-single markers overlap near the x axis (17.7 s and 1.5% against 18.9 s and 1.9%).
- The failure figure uses three names for one thing: "lost the plan" (panel title), "fallback plan" (y axis), "default plan" (legend and text).

## 4. Proposed edits

All old texts are copied from `poster/poster.tex` unless a different file is named. Line numbers refer to the file as it is today. I could not rebuild, so the fit of longer texts is unchecked. Edits 2, 6 and 12 add about one line each.

### 4.1 Errors of fact (should not be printed as they are)

Edit 1, line 177, section 10 third bullet

Old
```
\item So the primary contrast compares two damaged systems. In Gemma 4, 6.9 of the 10.3 points come from 14 apps in which the specialists' planner failed and the default plan took over.
```
New
```
\item So the primary contrast compares two damaged systems. In Gemma 4, 6.9 of the 10.3 points come from 14 apps in which the specialists fell back to the default plan (53.3\%) while the union model ran on its own plan (1.2\%).
```
Reason
- The old text describes 57 apps, not 14. The 14 are defined by both arms (AUD C2, row "default / own"). This is the sentence a grader will probe first.

Edit 2, line 90, section 3 sentence under the tables

Old
```
The shaded rows are the \emph{primary contrast}: S-scaffold minus Gs-scaffold. G-scaffold minus Gs-scaffold measures size, scaffold minus single call measures the pipeline.
```
New
```
The shaded rows are the \emph{primary contrast}: S-scaffold minus Gs-scaffold. In Qwen3.5 the one small model is the 2B, so the debugger role is 0.8B against 2B. G-scaffold minus Gs-scaffold measures size, scaffold minus single call measures the pipeline.
```
Reason
- The audit requires this footnote (AUD D4 and section 4). It also covers "of the same size" in section 1 and "at fixed size" in the title of section 6.

Edit 3, line 101, section 4 last bullet

Old
```
\item A sealed final test set was never opened. Every number here is from the development set.
```
New
```
\item A sealed final test set was never opened. Every web-app pass rate here is from the 35 development specs.
```
Reason
- Section 9 reports Design2Code scores, which are not dev-set numbers.

Edit 4, line 64, caption of the scaffold diagram

Old
```
\figcap{The pipeline is frozen and identical for every cell. Each role is one model call with its own prompt. The single-call baseline writes the whole app in one reply.}
```
New
```
\figcap{The pipeline is frozen and identical for every scaffold cell. Each role has its own prompt. The single-call baseline writes the whole app in one reply.}
```
Reason
- A scaffold app takes 5.1 to 5.8 calls in the fine-tuned tier (ALL, cost table), and the diagram itself shows 2 plan tries, one file per call and repair rounds.

Edit 5, line 106, last sentence of the references

Old
```
Full references and all result files are in the project report and repository.
```
New, if `research/` is not committed and the report is not written by the print date
```
Full references will be in the project report. All result files are available from the team.
```
Reason
- Today no report exists and no FA3 file is committed. Keep the old sentence only if the owner commits the result files first. Before committing `research/`, decide what happens to `research/decisions2/eval/specs/final` (the sealed set) and to the audit's three folder names.

### 4.2 Required by the binding wording rules

Edit 6, line 130, section 6 second bullet

Old
```
\item A post-hoc second training seed in Gemma 4 keeps the sign at two thirds of the size. Pooled: $+8.4$ $[+1.0, +15.9]$.
```
New
```
\item A post-hoc second training seed in Gemma 4 keeps the sign at two thirds of the size ($+6.5$ $[-2.3, +15.4]$, includes 0). Pooled: $+8.4$ $[+1.0, +15.9]$. The decision uses first seeds only and is not recomputed.
```
Reason
- Rule 4. Also removes the impression that only the favorable interval is quoted.

Edit 7, line 118, section 5 second bullet

Old
```
\item After fine-tuning the scaffold \emph{loses to a single call} of the same model: $-16.9$ $[-23.4, -10.7]$ points over families.
```
New
```
\item After fine-tuning on dataset v1 the scaffold \emph{loses to a single call} of the same larger model: $-16.9$ $[-23.4, -10.7]$ points over families. This is a result about dataset v1 (see 10).
```
Reason
- Rule 3. "Larger" because -16.9 is G-scaffold minus G-single. The small-model value is -10.1 [-16.9, -3.7] over two families.

Edit 8, line 185, section 11 second bullet

Old
```
\item At a comparable budget one larger model beats three small specialists, and after fine-tuning a single call beats the scaffold.
```
New
```
\item At a comparable budget one larger model beats three small specialists, and after fine-tuning on dataset v1 a single call beats the scaffold.
```
Reason
- Rule 3.

Edit 9, line 131, section 6 third bullet

Old
```
\item Both Gemma 4 arms are 17 and 29 points \emph{under their untrained cells}. The role split loses less than the union model. Neither improves.
```
New
```
\item Pooled over both seeds, the Gemma 4 arms are 17 and 29 points \emph{under their untrained cells}. Under v1 training the role split loses less than the union model. Neither improves. Split by plan outcome: see 10.
```
Reason
- Rules 1 and 2. The values are the pooled ones (GP lines 43 and 44). The pointer brings the plan split next to the contrast as the audit asks.

Edit 10, line 142, section 7 second bullet

Old
```
\item A second training seed moves a cell by 1 to 7 points. The Qwen3.5 contrast stays negative, the Gemma 4 contrast stays positive.
```
New
```
\item A second training seed moves a cell by 1 to 7 points. No contrast changes sign: Qwen3.5 stays negative, Gemma 4 (post-hoc seed) stays positive. Both second-seed intervals include 0.
```
Reason
- Rule 5.

Edit 11, line 172, caption of the failure figure

Old
```
\figcap{Left: apps that fell back to the default plan after two cut plan calls. Right: pass rate by plan (not randomized).}
```
New
```
\figcap{Left: apps that fell back to the default plan after two cut plan calls. Right: pass rate by plan (not randomized). Seed 2 is the post-hoc Gemma 4 seed 4321.}
```
Reason
- Rule 5, without rebuilding the figure. The alternative is to change the label in `make_figures.py` line 225 (`"Gemma 4, seed 2"`). A longer label there may run into the left panel, so the caption is the safer place.

Edit 12, line 186, section 11 third bullet

Old
```
\item \emph{The data decides.} Rule-derived plans and one-line bug labels break the scaffold. Teacher-written rows carry the gains.
```
New
```
\item \emph{Dataset v1 is the likely cause.} Planners trained on rule-derived id lists loop, debuggers trained on one-line bug labels approve failing apps. In Qwen3.5 the gains vanish without the teacher-generated rows. No intervention tested these causes.
```
Reason
- The defects are verified, the causal step is marked INFERENCE and "not tested by an intervention" (SUM sections 7 and 10). A flat causal claim cannot be defended by a teammate who did not run the analysis.

Edit 13, line 141, section 7 first bullet, second sentence

Old
```
On this suite the value of v1 lies in its teacher-written rows.
```
New
```
On this suite the value of v1 appears to lie in its teacher-generated rows (inference, one family).
```
Reason
- Marked INFERENCE in SUM section 6. One term for the W12 rows.

### 4.3 Defensibility, owner's call

Edit 14, line 117, section 5 first bullet

Old
```
\item Fine-tuning lifts the single call where the base model is weak (Qwen3.5 4B \emph{+22.0}, Llama 3.2 3B \emph{+16.2} points) and lowers every Gemma 4 cell by 13 to 32 points.
```
New
```
\item Fine-tuning lifts the single call where the base model is weak (Qwen3.5 4B \emph{+22.0}, Llama 3.2 3B \emph{+16.2} points) and lowers every Gemma 4 cell by 13 to 32 points. With a lenient parse of single-call replies the Qwen3.5 4B gain is $+5.8$ $[-3.1, +14.7]$.
```
Reason
- The strict parse is the primary analysis by the plan, so the old bullet is not wrong. The lenient row is in the same result file (ALL line 210) and changes the reading for this one cell. If the sentence is not added, the team must be ready for the question.

### 4.4 Optional polish

Everything below is optional.

Edit 15, line 38, section 1
- Old: `fixed before any training run`
- New: `fixed before any full training run`
- Reason: the plan's own phrase (PLAN line 128).

Edit 16, line 187, section 11 limits
- Old: `\item Limits: development set only, one training seed for most checkpoints, Llama 3.2 at the floor.`
- New: `\item Limits: development set only, one training seed for most checkpoints, Llama 3.2 at the floor, unequal budgets (1.07 to 1.86), pipeline built around Qwen3.5.`
- Reason: the two limits a grader is most likely to raise (SUM section 10).

Edit 17, line 117, section 5 first bullet
- Add the intervals: `+22.0` $[+11.0, +33.8]$ and `+16.2` $[+8.8, +24.7]$.
- Reason: every other contrast on the poster carries its interval.

Edit 18, line 155, section 8 second bullet
- Old: `three servers hold the GPU 1.6 to 3.0 times as long as the larger model in the scaffold`
- New: `three servers hold the GPU 1.6 to 3.0 times as long (GPU seconds per cell) as the larger model in the scaffold`
- Reason: the figure shows wall-clock seconds per app, a different measure.

Edit 19, line 162, caption of the Design2Code figure
- Add: `One generation per page, no interval shown.`
- Reason: stated limit of the benchmark run (SUM section 10).

Edit 20, line 126, caption of the forest plot
- Old: `between two cells that load identical weights`
- New: `between two Gemma 4 cells that load identical weights`
- Reason: the band is drawn behind all three families.

Edit 21, line 97, section 4 sources bullet
- Old: `(12\% to 33\% of the tokens)`
- New: `(12\% to 33\% of the completion tokens per file)`
- Reason: the source's qualifiers.

Edit 22, line 100, section 4 decision rule
- Add after the first sentence: `It is refuted only if the contrast is below 0 in two. Otherwise it is not shown.`
- Reason: answers "why not rejected" on the poster itself (PLAN lines 151 to 153).

Edit 23, `make_figures.py` line 221
- Old: `a.set_ylabel("Apps on the fallback plan (%)")`
- New: `a.set_ylabel("Apps on the default plan (%)")`
- Reason: one name for the default plan. Needs a figure rebuild.

Edit 24, `make_figures.py`, efficiency figure
- Separate the two overlapping Llama 3.2 markers or label them. Needs a figure rebuild.

Edit 25, section 3 tables
- Add a one-line caption under each table, or accept the sentence below them as the caption.

Edit 26, `CHECKLIST.md` line 29
- "Smallest text: 12.5 pt in figure ticks" should read 11.5 pt (FIG lines 146, 177, 248, 288).

Edit 27, PDF metadata
- `pdfinfo` shows an empty title and author. Set them if the submission system displays them.

## 5. The nine open items of CHECKLIST.md as questions for the owner

1. Orientation, pick one: keep landscape, or rebuild in portrait.
   - Files: the guideline gives no orientation (GUIDE lines 55 to 57, STAT section 76).
   - Recommended: keep landscape, and ask course staff which boards are used before the A1 print.
2. Size, pick one: print on A1, or on a 24 x 36 in sheet at 102.6%.
   - Files: the owner decided A1 on 2026-11-23 (STAT section 83). The stakeholder text "2x3 ft (24x36 in), also called A1" names two different sizes (STAT section 76). The PDF is A1. The 102.6% follows from 609.6 mm against 594 mm.
   - Recommended: A1. Use the 102.6% route only if the shop stocks 24 x 36 in only.
3. Submission, open question: is the poster uploaded (Canvas, Gradescope), handed in on paper, or both, and is there a required file name or size limit?
   - Files: not stated anywhere. The guideline names Gradescope for the reports (GUIDE line 163) and Canvas for announcements (GUIDE line 17). The PDF is 300,023 bytes.
   - No recommended answer. Ask staff.
4. Authors, yes or no: are the five names and their order final? Yes or no: is an instructor line required?
   - Files: names and order equal the proposal (PROP line 27). Nothing says an instructor line is required. The course line is already in the header.
   - Recommended: yes to the first. Ask each teammate to confirm the spelling in the review of item 9.
5. Seal, yes or no: may a student poster carry the university seal?
   - Files: no rule found. The seal file was copied from the owner's two earlier posters (STAT section 89).
   - No recommended answer from the files. If no answer arrives before printing, removing the seal node in `style/fa3poster.sty` line 49 needs no permission.
6. Print shop, yes or no: can the shop print A1 borderless from an RGB PDF without bleed?
   - Files: the PDF is RGB without bleed, header and footer run to the page edge (CHECKLIST item 6).
   - Recommended: ask the shop first. A thin white border is acceptable if borderless is not offered.
7. Proof, yes or no: print one A3 proof before the A1 print?
   - Recommended: yes. Smallest figure text is 11.5 pt in the source (section 3 above).
8. References, pick one: keep the short author form, or print full citations.
   - Files: no report bibliography exists yet to align with (`fa3_handoff4.md` line 109).
   - Recommended: keep the short form, and confirm the three author names that are not in the proposal bibliography (item R2).
9. Team review, yes or no: has every teammate read the poster? Pick one: keep the label "W12", or rename it.
   - Files: no teammate has read it (CHECKLIST item 9, `fa3_handoff4.md` line 142). A copy is on Unity under `~/682_project/fa3/poster` (STAT section 90).
   - Recommended: keep "W12". It is defined at first use in section 4 and in the caption of section 7, and both legends say "W12 teacher data". Let the teammates decide in their review whether it reads clearly.

## 6. Submission readiness

Not ready to submit. Deadline: 2026-12-02 10:00 Eastern. Nothing was submitted by this review. Order of work:

1. Today: send questions 1, 2, 3 and 5 of section 5 to course staff, and question 6 to the print shop, with the shop's lead time. The Thanksgiving break falls inside this window.
2. Owner decides on the edits of section 4.1 and 4.2, and on edit 14.
3. Apply the accepted edits to `poster.tex` (and to `make_figures.py` if edits 23 or 24 are taken), rebuild with the two commands in `CHECKLIST.md`, and repeat the PDF checks: page size, embedded fonts, no overfull box, all three columns above the footer.
4. Team review of the rebuilt PDF by all five members, including name spelling.
5. A3 proof, read at arm's length.
6. A1 print.
7. Submit through the channel staff name, before 2026-12-02 10:00 Eastern.
8. Afterwards: refresh the poster copy on Unity, and decide what is committed to git.

## 7. Verified and assumed

Verified in this review
- Every item of section 1 against the file and line named there.
- Page size and page count with `pdfinfo`. File dates of the PDF, the source and the figures.
- Figures: titles, axis labels, legends and all plotted values, by reading `make_figures.py` and comparing each PNG by eye with the result tables. The PNG files were viewed, the vector PDFs inside the poster were viewed only through the full-page render.
- `git status` (read-only): `research/` and `poster/` untracked.

Not verified, stated as assumption
- The pipeline source and `lenient.py` were not opened. "One file per call" (item 2.3) and the nature of the lenient parse rest on the plan and the recorded counts.
- Embedded fonts, the absence of overfull boxes and the color-vision check are taken from `CHECKLIST.md`.
- The printed font sizes are derived from the style file and the figure script, not measured on the PDF.
- The three reference author names of item R2.
- Whether the proposed longer texts still fit their columns.
- Nothing under `research/decisions2/` was opened or listed.

## 8. Applied on 2026-11-25

Date in UTC, as in the research record (2026-11-24 19:17 Eastern). Sections 0 to 7 above describe the poster as it was before this section, which is the version kept in `poster/prev/`.

Scope, set by the coordinator's follow-up: the 5 errors of fact (edits 1 to 5), the 6 edits required by the binding wording rules (edits 6 to 11) and the 2 inferences stated as fact (edits 12 and 13). The original brief reserved poster changes for the owner. The owner can undo everything from the backups below.

### 8.1 Backups, made before any edit

| Backup | Copy of | Check |
| --- | --- | --- |
| `poster/prev/poster_2026-11-24.tex` | `poster.tex` as built on 2026-11-24 | sha256 equal to the original before the first edit |
| `poster/prev/poster_2026-11-24.pdf` | `poster.pdf` as built on 2026-11-24 | sha256 equal to the original before the rebuild |
| `poster/prev/make_figures_2026-11-24.py` | `make_figures.py` before the label change | `cmp` equal |
| `poster/prev/figures_2026-11-24/` | all 12 files of `figures/` before the figure rebuild | sha256 equal, file by file |

To undo: copy the two `poster_2026-11-24` files back to `poster.tex` and `poster.pdf`, the script back to `make_figures.py`, and `planner.pdf` and `planner.png` back to `figures/`.

### 8.2 Applied edits

Line numbers are those of `poster.tex`, which did not shift. Where the applied text is shorter than the text proposed in section 4, the reason is given. No number was changed.

Edit 1, line 177 (error of fact, the 14 apps)

Old
```
\item So the primary contrast compares two damaged systems. In Gemma 4, 6.9 of the 10.3 points come from 14 apps in which the specialists' planner failed and the default plan took over.
```
New
```
\item So the primary contrast compares two damaged systems. In Gemma 4, 6.9 of the 10.3 points come from 14 apps with the specialists on the default plan and the union model on its own plan.
```
Difference from section 4
- The two pass rates (53.3% and 1.2%) are left out. Column 3 had no spare line: its last baseline stood 0.66 cm above the footer, and a line takes 0.80 cm. The definition of the 14 apps by both arms, which is the correction, is complete.

Edit 2, line 90 (error of fact, Qwen3.5 debugger size)

Old
```
The shaded rows are the \emph{primary contrast}: S-scaffold minus Gs-scaffold. G-scaffold minus Gs-scaffold measures size, scaffold minus single call measures the pipeline.
```
New
```
The shaded rows are the \emph{primary contrast}: S-scaffold minus Gs-scaffold. In Qwen3.5 the one small model is the 2B, so the debugger role is 0.8B against 2B. G-scaffold minus Gs-scaffold measures size, scaffold minus single call measures the pipeline.
```
Difference from section 4
- None. The phrases "of the same size" (section 1) and "at fixed size" (title of section 6) stay, now qualified by this note, as the audit asks (a footnote, AUD section 4).

Edit 3, line 101 (error of fact, scope of "every number")

Old
```
\item A sealed final test set was never opened. Every number here is from the development set.
```
New
```
\item A sealed final test set was never opened. Every web-app pass rate here is from the 35 development specs.
```
Difference from section 4
- None.

Edit 4, line 64 (error of fact, caption of the scaffold diagram)

Old
```
\figcap{The pipeline is frozen and identical for every cell. Each role is one model call with its own prompt. The single-call baseline writes the whole app in one reply.}
```
New
```
\figcap{The pipeline is frozen and identical for every scaffold cell. Each role has its own prompt. The single-call baseline writes the whole app in one reply.}
```
Difference from section 4
- None.

Edit 5, line 106 (error of fact, last sentence of the references)

Old
```
Full references and all result files are in the project report and repository.
```
New
```
Full references and all result files are available from the authors on request.
```
Difference from section 4
- New wording, as the coordinator asked: true today and still true later. The report is not named because no report exists yet, and the repository is not named because the result files are not committed.

Edit 6, line 130 (wording rule 4, decision not recomputed)

Old
```
\item A post-hoc second training seed in Gemma 4 keeps the sign at two thirds of the size. Pooled: $+8.4$ $[+1.0, +15.9]$.
```
New
```
\item A post-hoc second training seed in Gemma 4 keeps the sign at two thirds of the size ($+6.5$~$[-2.3, +15.4]$, includes 0). Pooled: $+8.4$ $[+1.0, +15.9]$. The decision uses first seeds only and is not recomputed.
```
Difference from section 4
- A tie (`~`) keeps +6.5 on one line with its interval. The bullet now takes three lines and uses the one spare line of column 2.

Edit 7, line 118 (wording rule 3, section 5)

Old
```
\item After fine-tuning the scaffold \emph{loses to a single call} of the same model: $-16.9$ $[-23.4, -10.7]$ points over families.
```
New
```
\item After fine-tuning on dataset v1 the scaffold \emph{loses to a single call} of the same larger model: $-16.9$ $[-23.4, -10.7]$ points over families. This is a result about dataset v1 (see 10).
```
Difference from section 4
- None.

Edit 8, line 185 (wording rule 3, section 11)

Old
```
\item At a comparable budget one larger model beats three small specialists, and after fine-tuning a single call beats the scaffold.
```
New
```
\item At a comparable budget one larger model beats three small specialists, and after fine-tuning on dataset v1 a single call beats the scaffold.
```
Difference from section 4
- None.

Edit 9, line 131 (wording rules 1 and 2)

Old
```
\item Both Gemma 4 arms are 17 and 29 points \emph{under their untrained cells}. The role split loses less than the union model. Neither improves.
```
New
```
\item Pooled over both seeds, the Gemma 4 arms are 17 and 29 points \emph{under their untrained cells}. Under v1 training the role split loses less than the union model. Neither improves (see 10).
```
Difference from section 4
- "Split by plan outcome: see 10." became "(see 10)" so that the bullet keeps its two lines. "Pooled over both seeds" and "Under v1 training" are in.

Edit 10, line 142 (wording rule 5, section 7)

Old
```
\item A second training seed moves a cell by 1 to 7 points. The Qwen3.5 contrast stays negative, the Gemma 4 contrast stays positive.
```
New
```
\item A second training seed moves a cell by 1 to 7 points. No contrast changes sign: Qwen3.5 stays negative, Gemma 4 (post-hoc seed) stays positive. Both second-seed intervals include 0.
```
Difference from section 4
- None.

Edit 11, `make_figures.py` line 225 and `poster.tex` line 172 (wording rule 5, failure figure)

Old label
```
("Gemma 4, seed 2", "dev-gemma4-fa3s2-colab", names[1:])]
```
New label
```
("Gemma 4, post-hoc", "dev-gemma4-fa3s2-colab", names[1:])]
```
Old caption
```
\figcap{Left: apps that fell back to the default plan after two cut plan calls. Right: pass rate by plan (not randomized).}
```
New caption
```
\figcap{Left: apps on the default plan after two cut plan calls. Right: pass rate by plan (not randomized). Post-hoc: seed 4321.}
```
Difference from section 4
- Section 4 proposed the caption only. The label in the figure now says post-hoc itself, and the caption names the seed. The longer label "Gemma 4, post-hoc seed" was tried in the scratchpad and ran into the last bar of the left panel, so the shorter one is used. The first caption sentence was shortened ("that fell back to" became "on") so that the caption stays on one line.
- Figure rebuild: `python -X utf8 make_figures.py` (matplotlib 3.10.8, Python 3.14.3). `planner.pdf` and `planner.png` changed. The five other PNG files came out byte-identical to the backups, and the five other PDF files differed only in the 7 bytes of their creation date, so those five PDF files were put back from the backup. The only changed figure files are the two planner files.

Edit 12, line 186 (inference stated as fact, section 11)

Old
```
\item \emph{The data decides.} Rule-derived plans and one-line bug labels break the scaffold. Teacher-written rows carry the gains.
```
New
```
\item \emph{Likely cause: dataset v1.} We infer, without an intervention, that rule-derived plans and one-line bug labels break the scaffold and that teacher-generated rows carry the Qwen3.5 gains.
```
Difference from section 4
- Shorter, so that the bullet keeps its two lines in column 3. The qualifiers are all in: likely, inferred, no intervention, teacher-generated, Qwen3.5.

Edit 13, line 141 (inference stated as fact, section 7)

Old
```
On this suite the value of v1 lies in its teacher-written rows.
```
New
```
We infer that on this suite the value of v1 lies in its teacher-generated rows.
```
Difference from section 4
- "(inference, one family)" became "We infer that", so that the bullet keeps its two lines. The family is named in the figure title and the caption directly above ("Ablation in Qwen3.5").

### 8.3 Not applied

- Edit 14 (lenient parse of the Qwen3.5 4B gain): owner's call, out of scope.
- Edits 15 to 25 and 27 (optional polish): out of scope. This includes the y axis label "Apps on the fallback plan (%)" and the overlapping Llama 3.2 markers in the efficiency figure.
- Edit 26 is a correction of `CHECKLIST.md`, not of the poster. It was made, because the value is now measured (8.4).
- Nothing was left out for lack of space. Four edits were shortened to fit (1, 9, 12 and 13, as described above), and the caption of edit 11 was reworded to stay on one line.

### 8.4 Rebuild and layout check

Toolchain
- The one named in `CHECKLIST.md`: `latexmk -pdf poster.tex` with MiKTeX (pdfTeX 1.40.29), run with `-outdir` pointing to a scratch folder so that no auxiliary file is left in `poster/`. The resulting PDF was copied to `poster/poster.pdf`.

Results on the new `poster/poster.pdf`

| Check | Tool | Result |
| --- | --- | --- |
| Pages and size | `pdfinfo` | 1 page, 2383.94 x 1683.78 pt (A1), rotation 0, landscape |
| Boxes | LaTeX log | no overfull and no underfull box, no error. The only warning is the old beamer note on `mathserif` |
| Fonts | `pdffonts` | all embedded, 7 Type 1 for the text, DejaVu Sans TrueType for the figures, no bitmap font |
| Raster images | `pdfimages -list` | one, the seal, 400 x 398 px at 194 ppi |
| Smallest text | PyMuPDF span sizes | 11.47 pt (nominal 11.5), 18 spans, same as before the edits. No font was reduced |
| Numbers | numeric tokens of the old and the new PDF text | all 293 tokens of the old PDF are in the new one. 18 were added: +6.5, -2.3, +15.4, 35, 4321, and parts of "0.8B", "2B", "v1", "Qwen3.5", "see 10", "include 0" |

Column bottoms, distance from the last baseline to the top of the footer bar (PyMuPDF)

| Column | Before | After | Change |
| --- | --- | --- | --- |
| 1 | 2.58 cm | 0.99 cm | two lines added (edits 2 and 3) |
| 2 | 1.59 cm | 0.76 cm | one line added (edit 6) |
| 3 | 0.66 cm | 0.66 cm | no line added |

All three columns end above the footer. The right edges of the text are where they were (774.9, 1556.8 and 2338.6 pt against 774.7, 1556.8 and 2338.6 pt).

Viewed
- The whole page through the Read tool, and nine crops at 100 dpi (three per column, about reading size on a screen). Every edited panel was read: caption of section 2, the sentence under the tables of section 3, last bullet of section 4, references, the bullets of sections 5, 6 and 7, the failure figure with its new label and caption, the bullets of sections 10 and 11. No collision, no clipped text, no orphaned number. Two lines end close to the right margin (third bullet of section 10, third bullet of section 11). They are inside the column and the log reports no overfull box.

### 8.5 State after this section

- Closed: the five errors of fact of section 0 and the wording gaps of section 2.
- Open: edit 14, the optional polish, and the nine questions of section 5. The A3 proof and the team review now have to use the new PDF.
- The poster copy on Unity (`~/682_project/fa3/poster`) is the previous version. It was not touched.
- Nothing was committed and nothing was submitted.

## 9. Applied on 2026-11-30

Asked for by the owner on 2026-11-30 after a check of the poster against the record. Backup made before the edits: `prev/poster_2026-11-25.tex` and `prev/poster_2026-11-25.pdf` (sha256 `bb38d567115c` and `a655c0afea59`). No figure and no number of record was changed.

Edit A, line 57 (error of fact, repair loop)

Old
```
\draw[flow] (dbg.north) to[out=140,in=40] node[note,above] {repair rounds} (code.north);
```
New
```
\draw[flow] (dbg.50) .. controls +(0.75,1.1) and +(-0.75,1.1) .. node[note,above] {repair rounds} (dbg.130);
```
Reason
- The fix call goes to the debugger, not to the coder: `apply_fixes_with="debugger"` is the default in `query_pipeline.py` line 758, and the report's diagram and text say the same. The loop now starts and ends on the debugger. The curve has the height of the old one, so the diagram did not grow.

Edit B, line 38 (edit 15 of section 4)

Old
```
fixed before any training run
```
New
```
fixed before any full training run
```

Edit C, line 117 (edit 14 of section 4, lenient parse)

Old
```
\item Fine-tuning lifts the single call where the base model is weak (Qwen3.5 4B \emph{+22.0}, Llama 3.2 3B \emph{+16.2} points) and lowers every Gemma 4 cell by 13 to 32 points.
```
New
```
\item Fine-tuning lifts the single call where the base is weak: Qwen3.5 4B \emph{+22.0} (lenient parse $+5.8$~$[-3.1, +14.7]$), Llama 3.2 3B \emph{+16.2}. It costs every Gemma 4 cell 13 to 32 points.
```
Difference from section 4
- The sentence proposed there needs a third line, and column 2 has 0.76 cm against a line of 0.80 cm. The applied text keeps two lines: "model" and the first "points" are dropped and "lowers ... by" became "costs".

Edit D, line 155 (three servers)

Old
```
\item The specialists are the most expensive cell: three servers hold the GPU 1.6 to 3.0 times as long as the larger model in the scaffold.
```
New
```
\item The specialists are the most expensive cell: served as three separate full models, not as adapters on one base, they hold the GPU 1.6 to 3.0 times as long as the larger model in the scaffold.
```
Reason
- Every specialist was merged into its base model and served by its own vLLM server (`served.json` of the fine-tuned runs). Serving the adapters on one shared base was not tried, so the cost ratio is for this way of serving.

Rebuild and checks on the new `poster.pdf` (sha256 `b6b130099eee`, `poster.tex` `8e3cabb530ef`)

- `latexmk -pdf` with the output folder in a scratch directory, PDF copied to `poster/poster.pdf`.
- 1 page, 2383.94 x 1683.78 pt (A1). No overfull or underfull box. All fonts embedded, Type 1 for the text and TrueType for the figures. One raster image, the seal.
- Last baseline above the footer: 1.00, 0.76 and 0.66 cm for columns 1 to 3 (before: 0.99, 0.76, 0.66). No bullet gained a line.
- The interval of the lenient parse is in `compare_all.md`. Every other number is unchanged.
- Viewed: the whole page and crops of the diagram, the first bullet of section 5, the second bullet of section 8 and the bottom of all columns.

Not applied: edits 16 to 25 and 27 of section 4. SWE-bench is still not on the poster.

Unity: `poster.pdf`, `poster.tex`, `CHECKLIST.md` and the two backup files were copied to `~/682_project/fa3/poster` on 2026-11-30 20:20 UTC, hashes equal to the laptop. Nothing was committed and nothing was submitted.

## 10. Reworded on 2026-11-30

The owner asked for a different framing of the analysis in the report, the poster and the group document: a diagnosis of what role-level training data needs, instead of "two defects of dataset v1". The owner approved the wording first. No number, no figure content and no claim of the decision rule changed. Backup before the edits: `prev/poster_2026-11-30a.tex` and `.pdf`, `prev/make_figures_2026-11-30a.py`, `prev/figures_2026-11-30a/`.

| Where | Old | New |
| --- | --- | --- |
| Section 10 title | Failure analysis | Diagnosis |
| Planner figure title (`make_figures.py` line 244) | Failure analysis: the planner targets of dataset v1 | Diagnosis: the planner targets of dataset v1 |
| Section 10, first bullet | Planner. [...] Fine-tuned planners copy the form and repeat ids until the token limit. Apps that escape to the default plan score higher [...] | Planner: it learned its target format. [...] Fine-tuned planners copy the form and run into the output cap. Apps on the default plan score higher [...] |
| Section 10, second bullet | Debugger. | Debugger: line-level labels, feature-level bugs. |
| Section 10, third bullet | So the primary contrast compares two damaged systems. | So the contrast measures specialization on v1 data. |
| Section 11, third bullet | Likely cause: dataset v1. We infer, without an intervention, that rule-derived plans and one-line bug labels break the scaffold and that teacher-generated rows carry the Qwen3.5 gains. | Likely cause: a train-serve mismatch. Role targets are reconstructed from finished code, not recorded from the running pipeline. We infer this without an intervention. |
| Section 11, limits | Limits: development set only, one training seed for most checkpoints, Llama 3.2 at the floor. | Limits: one dataset version, dev set only, mostly one training seed, Llama 3.2 at the floor. |

Notes
- The sentence on the teacher-generated rows left the conclusions. It is still in section 7.
- Kept as they were: "not shown at this sample size", the Gemma 4 wording of section 6, "This is a result about dataset v1", and every number.
- The planner figure was rebuilt alone with Matplotlib 3.10.8, the version of the other figures. Its text lines other than the title are identical and the image below the title strip is pixel-identical at 100 dpi.

Checks on the new `poster.pdf` (sha256 `3b805887ef90`, `poster.tex` `37503f51b7c1`): 1 page A1, no overfull or underfull box, all fonts embedded, last baselines 1.00, 0.76 and 0.66 cm above the footer as before, no bullet gained a line. Viewed: the lower half of column 3.

Unity: the changed files (`poster.pdf`, `poster.tex`, `CHECKLIST.md`, `make_figures.py`, the planner figure and the backups) were copied to `~/682_project/fa3/poster` on 2026-11-30 about 21:15 UTC, hashes equal to the laptop. Nothing was committed and nothing was submitted.
