# Final report draft: files, open items, sources

First full draft, built 2026-11-24 from the frozen v1 results. Due 2026-12-15. Nothing in `tex_files/`, `research/` or `poster/` was changed.

Updated 2026-11-30 at the owner's request: the SWE-bench Verified paragraph of section 5.5 now carries the final validation of the grading (item 1 below). Nothing else in the text changed. The files as they were before are in `prev/`.

Checked later on 2026-11-30 against `personal_DONOTCOMMIT/2026-11-30/Project_report_Guideline.md`, again at the owner's request. Edits made for it, with no change in length (11 pages, main content ends on page 8):

- Data: the Stack item names the recorded normalizing edits, and the paragraph on labels, filtering and partitions now ends with the data limitations. The guideline lists preprocessing and data limitations under Data.
- Methods: the scaffold and the grader are named as our own, and PEFT, Transformers and Playwright are named and cited (references 16 to 18). The guideline asks to cite reused software and to separate third-party parts from ours.
- Table 1: the caption now starts with what the table shows.
- Discussion: one sentence acknowledges that the results are development-set results from mostly one training seed.
- To keep the length, a few phrases were shortened in the benchmark paragraph of Related Work and in the SWE-smith item.

Still open for full compliance: the Contributions section (items 2 and 3 below). The version before this check is `prev/report_2026-11-30a`.

## Files

- `report.pdf`: 11 pages. Main content (abstract to Discussion and Conclusion) is pages 1 to 8. Limitations and Ethics Statement starts on page 9, Contributions is on page 10, References are on pages 10 and 11.
- `report.tex`: source. Preamble of the course template `tex_files/main.tex` (11pt article, 1 in margins, Times, `abstract`, `titlesec` section format, inline `thebibliography`), plus `booktabs`, `array`, `xcolor`, `tikz`, `caption`, `enumitem`, `hyperref`.
- `make_figures.py`: builds `figures/forest.pdf`, `figures/planner.pdf` and `figures/efficiency.pdf` at paper width from the result JSON files and `poster/data/plan_split.json`.
- `template.sty`, `packages.sty`: copied from `tex_files/` as asked. They are not loaded. `main.tex` does not load them either, and `packages.sty` loads `biblatex`, which does not work with the template's inline `thebibliography`.

Rebuild:

```
python -X utf8 make_figures.py
latexmk -pdf report.tex
```

## What the guideline asks and how the draft meets it

| Requirement (`personal_DONOTCOMMIT/project-guideline.md`) | Draft |
| --- | --- |
| 8 pages, not counting citations, Limitations and Ethics Statement, Contributions | main content ends on page 8, with about one line to spare |
| Recommended sections 1 to 10 | title, authors and abstract, then sections 1 Introduction, 2 Related Work, 3 Data, 4 Methods and Experimental Setup, 5 Results and Analysis, 6 Discussion and Conclusion, 7 Limitations and Ethics Statement, 8 Contributions, References |
| Abstract in one paragraph | yes |
| Course template | preamble of `main.tex` |
| Title, labeled axes and caption on every figure and table | Figures 2 and 3 carry a title and axis labels inside the plot, every float has a caption |
| Revise the proposal, separate planned from completed work | Related Work and the limits name what changed: Vibe Code Bench not run, Web-Bench not run, Design2Code for Qwen3.5 only, SWE-bench Verified run under a modified protocol that the text names as such (section 5.5) |
| Generative AI | "Allowed in all capacities". No disclosure is asked for |

The guideline is silent on citation style, an appendix, author emails and an AI disclosure.

## (a) Open items for the owner

1. SWE-bench Verified. Section 5.5 holds the result paragraph since 2026-11-25 (the red box is gone). It reports a modified protocol and says so in its first sentence. It gives the larger model of each family in the single-fix mode only. The full table (32 runs, both modes, paired tests, flagged instances) is `research/fa3/swebench/full1_table.md`. Since 2026-11-30 it is labeled exploratory and outside the decision rule, its counts are on the 266 instances with valid controls (65, 68 and 16 untrained, 53, 43 and 12 fine-tuned, the instances of the paired tests), and it gives the finished comparison with the official Docker harness: 453 of 462 patches on 58 instances with the same verdict, all 9 differences on `django__django-10097`, one of the six flagged instances. Not in the paragraph for lack of space: the counts on all 272 (67, 69 and 16, 53, 43 and 13), that the other 228 instances count as unresolved, that the fine-tuned Qwen3.5 2B model resolves more than its untrained version (20 against 11 of 272), the test-list differences of the comparison, and that the criterion fixed before the comparison is not met as written (`research/fa3/swebench/status.md` section 22). Page 8 is full to its last line, so any added sentence needs an equal cut.
2. Contributions. Each member's actual contribution is not in any source I read.
3. AI acknowledgment. The guideline asks for none. Decide whether to add one.
4. Authors. Names and order are from `tex_files/proposal.tex` (the poster has the same list). The template shows an email under each author and the proposal left them out, so the draft has none.
5. Title. Kept from the proposal. Decide whether it still fits a negative primary result.
6. Page budget. Any added sentence needs an equal cut. Material that is ready and left out for space: `figures/efficiency.pdf` (pass rate against wall time, 15 cells), the Design2Code columns Text, Position, Color and CLIP, the full cost table of `v1_summary.md` section 8, the dataset table of `status.md` section 49.
7. Names. "W12" and "FA3 v1" are internal labels and are defined once in the text. A change of "FA3 v1" also needs the legend of `figures/planner.pdf` rebuilt.
8. Citations. Titles and authors of the 12 arXiv papers were checked against the arXiv API on 2026-11-24. FireAct is cited as arXiv 2310.05915 (2023). The proposal had "ICML, 2024", which arXiv does not list. The venues of MetaGPT (ICLR 2024), Mixture-of-Agents (ICLR 2025) and LoRA (ICLR 2022) were confirmed on the ICLR proceedings and conference pages on 2026-11-30. The three software references added that day (PEFT, Transformers, Playwright) were checked against the PEFT README entry, the ACL Anthology and playwright.dev. PEFT is cited as "Mangrulkar et al." because copies of its entry list six or seven authors. Design2Code (NAACL 2025), vLLM (SOSP 2023) and SWE-bench (ICLR 2024) are confirmed by the arXiv comment field. The three model families are cited by their Hugging Face repository ids from `research/fa3/colab/env/models.txt`. Replace them if the team wants official model citations.
9. Ethics paragraph. Three sentences are assumptions from the project rules, not checked facts: no dataset or checkpoint was published, the gated terms were accepted by a team member, no human subjects.
10. Vibe Code Bench. The sentence on why it was not run is from `research/benchmark_feasibility.md` of 2026-11-19. Recheck if access changed.
11. Qualitative examples are inline text (the looping id list, a FAIL label). There is no screenshot of a generated app.
12. Format choices of mine where the template is silent: subsection headings in bold at body size with tighter spacing, small captions, `\clearpage` before section 7 so that the 8 pages are easy to verify.
13. Team review. No teammate has read the draft.

## (b) Todos left in the text

| Where | Todo |
| --- | --- |
| Section 8 | Describe each member's actual contribution |
| Section 8 | Decide whether to add an acknowledgment of AI tool use |

## (c) Source of every table and figure

Paths are under `research/fa3/` unless they start with another folder.

| Item | Content | Source |
| --- | --- | --- |
| Figure 1 | scaffold diagram, calls per app | `eval/PLAN.md` sections 1 and 2, `README.md` section 3, calls column of the cost table in `eval/results/fa3-dev/compare_all.md` |
| Table 1, left | the five cells | `eval/PLAN.md` 8.1, `README.md` section 1 |
| Table 1, right | sizes, parameter ratios, weight memory | `v1_summary.md` section 8, `eval/results/params-fa3/params.md` (base rows, fine-tuned Gemma 4 ratios in the caption) |
| Table 2 | scoreboard | `v1_summary.md` section 3. Same numbers in `compare_all.md`, `compare_gemma4_seeds.md`, `status.md` sections 71 and 73 |
| Figure 2 | primary contrast per family and seed | `make_figures.py` from `compare_qwen35_seeds.json`, `compare_qwen35_pooled.json`, `compare_all.json`, `compare_gemma4_seeds.json`, `compare_gemma4_pooled.json`. Values equal `v1_summary.md` section 4 |
| Table 3 | Gemma 4 split by plan outcome | `audit_v1.md` finding C2 (first seed), `status.md` section 88 (second seed) |
| Table 4 | secondary contrasts | `v1_summary.md` section 5, `compare_all.md` (secondary contrasts, cross-family summary, lenient re-parse) |
| Figure 3, left | apps on the default plan | `make_figures.py` from the `planner_fallback` counter in `compare_all.json` |
| Figure 3, right | pass rate by plan | `poster/data/plan_split.json` (all apps on the default plan against all other apps of the cell) |
| Table 5 | Design2Code Block means and zero pages | `v1_summary.md` section 9, `eval/results/fa3-dev/d2c_contrasts.md` (official scoring) |

Numbers that appear only in the text:

| Text | Source |
| --- | --- |
| Dataset rows, sources, audits and fixes, 135 of 493, validation rows | `status.md` sections 49 and 63, `audit_v1.md` B2 and B4 |
| 80 concepts, 35 and 45, 215 workflows | `research/decisions2/evaluation.md`, `eval/PLAN.md` section 3 |
| Lenient re-parse (47.5 [38.5, 56.7], +5.8 [-3.1, +14.7]) | `compare_all.md`, lenient section |
| SWE-bench Verified paragraph (272 of 500, 453 of 462 patches on 58 instances, six flagged instances, 65, 68 and 16, 53, 43 and 12 of 266, the three p values, 78% to 100% and 0.4% to 65% of the 272 audits with no issue) | `research/fa3/swebench/full1_table.md` (column "Resolved of 266 unflagged" of the G-scaffold model in mode `fix`, paired contrasts, outcome table), `research/fa3/swebench/status.md` sections 4, 17 and 22 |
| Debugger counts (69 of 78, 56 of 56, 20 of 76, 47 of 56, 15 to 95 and 6 to 14 of 105) | pipeline counters in `compare_all.md` |
| Planner counts, id-list contracts (190 of 343, 44 of 48, 0 of 315) | `compare_all.md`, `audit_v1.md` B1 |
| Wall seconds, GPU seconds, single-stream ratios | `v1_summary.md` section 8, `compare_all.md` cost table, `latency_*.md` |
| Qwen3.5 controls | `v1_summary.md` section 6, `status.md` sections 71 and 73 |
| Design2Code contrasts | `v1_summary.md` section 9, `d2c_contrasts.md`, `d2c_repcheck.md` |

Check run on the final PDF: all 93 distinct "value [low, high]" intervals in the PDF were searched in the sources. 92 are verbatim in `v1_summary.md`. The other one is the lenient re-parse value, which is in `compare_all.md`.

## (d) Review items from the coordinator (2026-11-24)

Each was checked against the files before the text was changed.

| Item | Handled | Where |
| --- | --- | --- |
| 1. "Hold in every family" | yes. Family means with intervals, and the two per-family intervals that include 0 are named (Llama 3.2 larger model, Qwen3.5 small model) | abstract, section 1, section 5.2, Table 4, section 7 |
| 2. Plan split for Gemma 4 S-scaffold | yes. One definition: all apps on a plan of the cell's planner. 38.6% over 57 apps against 20.4% over 48 apps, from `audit_v1.md` C2 and `poster/data/plan_split.json`. The 27.8% of the summary is not used | section 5.3, Figure 3 caption |
| 3. The 14 apps | yes. "the specialists ran on the default plan (53.3%) and the union model on its own plan (1.2%)" | section 5.1, Table 3 |
| 4. Fixed size and the Qwen3.5 debugger | yes | section 1, section 4 (cells), section 5.1 (primary contrast), section 7, Table 1 lists 2B, 2B, 0.8B |
| 5. "Each role is one model call" | removed. The caption says each role can be called several times, 5.1 to 5.8 calls per app in the fine-tuned tier | Figure 1 caption |
| 6. Lenient re-parse | yes. Primary +22.0 [+11.0, +33.8], lenient +5.8 [-3.1, +14.7] in the same place | section 4 (protocol), section 5.1, Table 4 caption, section 7 |
| 7. "Most approved apps pass nothing" | replaced by counts: 20 of 76 to 47 of 56 | section 5.3, section 7 (ethics) |
| 8. Repair rounds | counts: 15 to 95 of 105 untrained, 6 to 14 of 105 fine-tuned | section 5.3 |
| 9. "Before any training run" | the plan's wording "before any full training run" | abstract, section 1, section 4 |
| 10. Dev set statements | every such statement is limited to our suite, and Design2Code is named apart | section 1, section 3, section 7 |
| 11. Causal reading | worded as an inference that no intervention tested | abstract, section 5.3, section 5.5, section 6, section 7 |
| 12. AI disclosure | the guideline asks for none. One-line todo left | section 8 |
| Author list | taken from `tex_files/proposal.tex`. The poster has the same five names | title block |

## (e) Things in the sources that do not agree

1. `v1_summary.md` section 7 gives 27.8% for Gemma 4 S-scaffold apps on a fine-tuned plan. `audit_v1.md` C2 and `poster/data/plan_split.json` give 20.4%. The first leaves out 14 apps with a cut code call (`status.md` section 77).
2. `v1_summary.md` section 8 gives the Gemma 4 ratios of the untrained files (1.855, 1.467, 1.236) without saying so. The fine-tuned checkpoints give 1.861, 1.473, 1.240 (`params.md`), and `compare_all.md` prints those.
3. `v1_summary.md` section 1 says three results hold in every family where they can be measured. Two per-family intervals of the scaffold against single call contrast include 0.
4. `v1_summary.md` never mentions the lenient re-parse of `compare_all.md`, under which the Qwen3.5 4B single-call gain is +5.8 [-3.1, +14.7].
5. `v1_summary.md` section 7: "most approved apps pass no workflow" in the small-model cells does not hold for Gemma 4 (20 of 76, 31 of 69). "5% to 13%" of runs with a repair round against a lowest first-seed count of 6 of 105. "Every FAIL target is a one-line defect" against 77% that name exactly one line (`audit_v1.md` B2).
6. `v1_summary.md` section 5 says every Gemma 4 cell drops by 13 to 32 points. The smallest drop is 12.6.
7. `v1_summary.md` section 1 says the rule was fixed before any training run. `eval/PLAN.md` section 8 says before any full training run. The poster said the same as the summary until 2026-11-30 and now has the plan's wording.
8. `v1_summary.md` says all results are on the 35 dev specs. The Design2Code results are on 100 pages of that benchmark.
9. `status.md` section 73 calls the SWE-smith rows "edits of Python repositories" in an inference. `README.md` and the summary say JavaScript and TypeScript instances.
10. The poster's scaffold diagram drew the repair loop from the debugger back to the coder. `README.md` section 3 gives the fix call to the debugger. Corrected in the poster on 2026-11-30.
11. `tex_files/proposal.tex` cites FireAct as ICML 2024. arXiv lists no venue for 2310.05915.
