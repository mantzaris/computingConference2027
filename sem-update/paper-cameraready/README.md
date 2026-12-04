# Minimal camera-ready revision

This revision addresses the two supplied reviews of **Graph Repair and
Intervention Prediction with Generative Structural Equation Models**. Its baseline
is `../manuscript/main.tex` from commit `e95887f` (15 November 2026).

- [Clean paper](main-cameraready.pdf): 24 pages, including 18 pages of main text.
- [Diff PDF](main-cameraready-diff.pdf): 25 pages; blue underlining marks additions
  and red strikeout marks deletions. This copy is for review.
- [Revised LaTeX source](main-cameraready.tex).
- [Camera-ready source ZIP](main-cameraready-source.zip): the clean source,
  all eight figures, template files, citation metadata and standalone build instructions.
- [Exact source patch](changes.patch) and [reviewer-linked edits](revisions.json).
- [Build and preservation checks](verification.json).

| Reviewer request | Minimal response in the paper |
| --- | --- |
| R1: The clear diagnostic advantage is limited to fifteen five-node synthetic systems. | Section 6 explicitly limits the clear advantage to those systems and five systems per family. Section 7 limits the accuracy/harm tradeoff to this comparison. |
| R1: Fixed flows, random repair, DCDI-DSF and ridge undermine a general repair claim. | The abstract attributes the wind-tunnel gain to fixed-graph flows. Section 6 explicitly states the 0.331/0.332 near tie, the capped DCDI-DSF baseline's 0.220 result, ridge's light-tunnel lead, and the stronger evidence for fixed-graph mechanisms. Section 7 disclaims a general advantage of repair. The existing 100-node abstention, 0.12% ensemble gain and one-tenth fixed-flow cost remain unchanged. |
| R1: Consistent terminology, first-use abbreviation definitions and clearer difficult sentences. | Standardized the names of the repair procedure and endpoint; defined previously unexplained technical abbreviations or spelled them out; clarified the introductory question, the distance-array definitions and the mean contrast. The AI declaration's first sentence is simplified while spelling out AI. |
| R2: Scaling fails to repair the underlying graph; improve this in future work. | The existing weak-recovery and 100-node results remain explicit. Section 6 adds that the already-proposed scaling improvements must be evaluated for both structural recovery and intervention prediction. These are future directions, not claims of completed improvements. |
| R2: “each of the procedure” in Section 3.5. | Changed exactly to “each of the procedures”. |

There are 29 recorded replacements affecting 32 occurrences. The source word
comparison retains 9,346 tokens, removes 125 and adds 192: a net addition of
67 words. This count includes LaTeX command words and excludes punctuation.

The title, authors, keywords, headings, mathematical expressions, eight equation
groups, four tables, seven figure environments (eight figure PDFs), citations,
21 bibliography entries, template and fonts are unchanged. The original source,
PDFs and source ZIP are untouched. No code, experiments or numerical results were
changed. The existing numerical evidence checks passed, covering 235
claim/evidence records from 17 saved result files. Both PDFs compile without
unresolved references or overfull boxes; changed text and representative diff
pages were visually checked.

Abbreviation wording was checked against the primary descriptions for
[CUDA](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html)
and [SiLU](https://docs.pytorch.org/docs/main/generated/torch.nn.modules.activation.SiLU.html).
The existing [Li and Russo citation](https://proceedings.mlr.press/v337/li26e.html)
is retained while its once-used, unexplained method acronym is replaced by the
authors' names. No bibliography additions were needed for these reviews.

To regenerate both PDFs, the source diff and the source ZIP, run `python3 build.py` here. It checks
the baseline hash and permits only the edits listed in `revisions.json`. It writes
only within this directory; intermediate files stay in the ignored `build/`
folder. Compilation requires XeLaTeX, genuine Times New Roman, the existing
standard LaTeX packages, `latexdiff`, and Poppler utilities.

For standalone compilation of the clean paper, keep `main-cameraready.tex`,
`figures/`, `svproc.cls`, `aliascnt.sty` and `remreset.sty` together and run
`xelatex -halt-on-error main-cameraready.tex` three times. The bibliography is
embedded in the source; no BibTeX step is needed.

The 14-file source ZIP was extracted into a fresh directory and compiled without
repository inputs. Its PDF text and all 24 rendered pages match the delivered
camera-ready PDF exactly. Archive integrity, member hashes and this independent
build check are recorded under `source_zip` in `verification.json`.
