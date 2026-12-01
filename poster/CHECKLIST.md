# FA3 poster: files, rebuild, open items

Built 2026-11-24 from the frozen v1 results (`research/fa3/status.md` section 88, `research/fa3/v1_summary.md`). 13 text corrections applied and rebuilt 2026-11-25 (5 errors of fact, 6 wording rules of the audit, 2 inferences now worded as inferences). The list with old and new text is `poster/REVIEW.md` section 8 in the repository. The previous version is in `prev/`.

Four more edits applied and rebuilt 2026-11-30 at the owner's request: the repair loop of the scaffold diagram now sits on the debugger, "before any full training run", the lenient parse beside the Qwen3.5 4B gain, and the specialists named as three separately served full models. Old and new text are in `poster/REVIEW.md` section 9. The version before these edits is `prev/poster_2026-11-25`.

Reworded later on 2026-11-30, again at the owner's request: section 10 is now "Diagnosis", its bullets name what the planner and the debugger learned, the conclusion gives a train-serve mismatch as the likely cause, and the limits lead with "one dataset version". The planner figure has the new title, nothing else in it changed. No number changed. Old and new text are in `poster/REVIEW.md` section 10. The version before is `prev/poster_2026-11-30a`.

State on 2026-11-30: not submitted. Submission needs the owner's approval. The same files are on Unity in `~/682_project/fa3/poster` (without `REVIEW.md`).

## Files

- `poster.pdf`: the print-ready poster, one page, A1 landscape (841 x 594 mm).
- `poster.tex`, `style/fa3poster.sty`: editable source (beamer, in the style of the two reference posters).
- `make_figures.py`: builds the six figures in `figures/` from the result files in `research/fa3/eval/results`.
- `data/plan_split.json`: pass rates by plan outcome, computed once from the run logs so the figures rebuild without them.
- `style/umassseal.png`: copied from the reference posters.

## Rebuild

```
python -X utf8 make_figures.py
latexmk -pdf poster.tex
```

Needs MiKTeX with `beamer`, `cmbright` and `hfbright`. Do not load `fontenc` with T1: the body font then falls back to bitmap fonts.

## Verified on the PDF

- Page size 2383.94 x 1683.78 pt, which is A1.
- Every font is embedded as an outline font (Type 1 for the text, TrueType for the figures). No bitmap font.
- Figures are vector. The only raster image is the seal, 400 x 398 px, 194 ppi at its printed size.
- No overfull box in the LaTeX log, and all three columns end above the footer.
- Chart colors pass the color-vision check for the three series used (base, W12, fine-tuned).
- Every number was checked against the result files. Smallest text: 11.5 pt in the figures (legends of the ablation and failure figures, bar labels of the Design2Code figure, column header of the forest plot, measured in the PDF), 12.5 pt figure ticks, 14 pt captions, 18.6 pt body.

## Open before submission (due 2026-12-02, 10:00 Eastern)

1. Orientation. The poster is landscape. The guideline gives no orientation. A portrait board needs a new layout.
2. Size. Built for A1 as decided. On a 24 x 36 in sheet, print at 102.6% (fits the 24 in height, leaves about 25 mm of white on each side).
3. Where and how to submit (Canvas or other), file name and size limit are not known to me.
4. Title and authors are taken from the proposal. Confirm the names, their order, and whether an instructor or course line is required.
5. The university seal: confirm that student posters may use it. If a wordmark is required, replace `style/umassseal.png`.
6. Print shop: the PDF is RGB and has no bleed. The header and footer run to the page edge, so ask for borderless printing or accept a thin white border. Ask whether they need CMYK.
7. Proof: print one A3 copy and read the figure ticks and captions at arm's length before the A1 print.
8. References are in short author form. The six first authors (Hong, Chen, Belcak, Si, Yang, Lozhkov) match the bibliography of the report draft (`report/report.tex`, checked 2026-11-25). Decide whether the short form stays.
9. Team review: no teammate has read the poster yet. The version to read is `poster.pdf` here, not `prev/`. "W12" is our name for the earlier study and may need a different label for readers outside the team.
10. Not applied: the optional polish (`REVIEW.md` edits 16 to 25 and 27, among them empty PDF title and author fields). Edits 14 and 15 were applied on 2026-11-30.
