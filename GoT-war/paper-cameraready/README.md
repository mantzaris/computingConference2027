# Reviewer revisions: camera-ready paper

**[Clean paper: main-cameraready.pdf](main-cameraready.pdf)** — 22 pages.

**[Camera-ready source ZIP: main-cameraready-source.zip](main-cameraready-source.zip)** — includes the clean LaTeX source, bibliography (`.bib` and `.bbl`), captions, benchmark table, seven figure PDFs, conference class/style files and `README_SOURCE.txt` with standalone compilation instructions. The 16-file archive was extracted and compiled independently to 22 pages; its text and all rendered pages match the clean PDF after the same PDF processing.

**[Marked diff: main-cameraready-diff.pdf](main-cameraready-diff.pdf)** — 23 pages, with blue underlining for additions and red strikeout for deletions. The extra page comes from displaying both versions of revised text.

The baseline is [`../paper/final/manuscript.tex`](../paper/final/manuscript.tex), corresponding to the existing `GoT-war_final_paper.pdf`. The revised source is [`main-cameraready.tex`](main-cameraready.tex). [`changes.patch`](changes.patch) provides the exact source diff.

The requested author update lists Alexander V. Mantzaris, **Samira Jahangiri**, and James H. Korris, in that order. Samira shares Alexander's existing University of Central Florida affiliation (institution 1, USA), with `samira.jahangiri@ucf.edu`. Only the author list, running header, PDF author metadata and email field changed from the previous camera-ready source; everything after `\maketitle` is byte-for-byte unchanged. Both PDFs and the source ZIP include this update.

## Changes requested by the reviewers

| Comment | Targeted revision |
| --- | --- |
| Reviewer 1, item 1: description of the paper | No change requested. |
| Reviewer 1, item 2: independent validation and unresolved application answers | Section 6.5 explicitly states that none of the 18 questions is identified by the encoded evidence alone. Section 7 explicitly states that the same Codex assistant constructed and assessed the mechanisms and that no independent human annotation was performed. |
| Reviewer 1, item 3: transcription source | Section 7 explicitly identifies the single unofficial collection and lack of independent corroboration, and proposes independent human assessment against the aired episodes. |
| Reviewer 1, item 4: comparison with Li and Koupaee | A short paragraph in Section 7 states that no comparison was run on these cases and proposes a comparison with passages, outcome scopes and questions held fixed. No comparative superiority is claimed. |
| Reviewer 1, grammar and formatting | Local corrections to spelling, agreement, tense, prepositions, unclear transitions and comma splices; no section reorganization. |
| Reviewer 2: Boolean simplification | Section 7 states what the Boolean representation omits and proposes multivalued or continuous variables and probabilistic mechanisms as future work. |
| Both reviewers: abstract grammar | “Comprises of six” becomes “comprises six”; the abstract is otherwise unchanged. |

The requested independent annotation and comparison experiments have **not** been performed. The revision addresses these points through explicit limitations and future work, rather than presenting new evidence. All equations, numerical results, figures, figure captions, bibliography entries, title and scientific keywords are preserved. The benchmark table caption has a punctuation correction. The original `paper/final/` files are unchanged.

The reviewer revision contains 38 localized replacements: 33 grammar/wording/punctuation corrections and five limitation/future-work clarifications. With the four requested author-field updates, the source word-token comparison (excluding punctuation and including LaTeX commands) retains 7,408 of 7,461 original tokens, removes 53 and adds 163. Exact replacements and punctuation changes are visible in the marked diff and patch.

## Rebuild and checks

From the repository root:

```sh
python3 GoT-war/paper-cameraready/build.py
```

The build needs Python 3, pdfLaTeX with `newtx`, BibTeX, `latexdiff`, Ghostscript and Poppler. It compiles both PDFs, regenerates the source ZIP, source diff and [`verification.json`](verification.json), and checks protected content against the original while allowing only the requested author fields. It also verifies that the reviewed manuscript body is unchanged. It uses existing results and performs no inference. Compiler intermediates and preview images stay in the ignored `GoT-war/.private/cameraready-review/` directory.

The clean source is self-contained with the supplied bibliography, figures and template files. It can also be compiled in this directory with:

```sh
pdflatex main-cameraready.tex
bibtex main-cameraready
pdflatex main-cameraready.tex
pdflatex main-cameraready.tex
```

Both PDFs compile with resolved references, no overfull boxes, embedded fonts, seven figures and 29 references. The clean paper retains 16 main-text pages, two reference pages and four appendix pages. All 13 copied supporting inputs match the original files byte for byte. Numerical experiments have not been rerun for this text-only revision.
