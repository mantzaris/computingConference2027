# Camera-ready package (2026-11-15)

Both author names, affiliations and emails supplied by the user are now in the final PDF and metadata. The [source ZIP](../paper/final/GoT-war_camera_ready_source.zip) includes standalone compilation instructions. The manuscript body is unchanged; the build verifies named authors instead of anonymity. Older review and anonymous-build notes below describe prior versions.

# Final conference paper location

The final manuscript is **[paper/final/GoT-war_final_paper.pdf](../paper/final/GoT-war_final_paper.pdf)**.
Its source, figures and [build instructions](../paper/final/README.md) are in the same folder.
The renamed paper was recompiled and verified at 22 pages on 13 November 2026,
with its manuscript text and figure assets preserved.

# Previous addition: manuscript literature coverage (2026-10-14)

The [current paper](../paper/final/GoT-war_final_paper.pdf) now has 29 distinct cited works, adding 20 research references while preserving the original nine entries and the author's current manuscript edits. It contains 22 pages (16 main, two references, four appendices) and the unchanged 211-word abstract. The expanded argument covers narrative comprehension, causal reasoning, language-to-program methods, human-facing explanation, source grounding and the actual Qwen3 model family. [EDITORIAL.md](../paper/final/EDITORIAL.md) records primary-source verification, relevant full-text sections and citation locations for every addition. The build checks bibliography identity and citation coverage as well as the existing scientific and publication checks. All pages were visually inspected; experimental results, equations, seven figures and captions are unchanged. No inference was run. The previous revision notes below are historical.

# Previous addition: publication manuscript revision (2026-10-14)

The manuscript folder now also contains its seven figure PDFs and the official class/support files. It compiles locally with `pdflatex -jobname=GoT-war_final_paper manuscript.tex`, `bibtex GoT-war_final_paper`, and two further pdfLaTeX passes with the same job name, without sibling repository directories. The full build verifies all copies against the originals and repeats compilation in an isolated folder; see the editorial note for package requirements. This portability change does not alter scientific content or figure artwork.

The [anonymous paper](../paper/final/GoT-war_final_paper.pdf) revises reviewed commit `955023a` into a finished manuscript: 15 main pages plus five reference/appendix pages, a 204-word abstract and seven unchanged publication figures. The contribution is stated concretely, the documented Blackwater construction trace links actual proposals and passages to equations and execution, and a new benchmark table reports the original model-level results and failure denominator. Partial-family uncertainty is explicitly distinguished from incomplete encoding and genuine factual errors. Temporary manuscript wording is removed; the single AI declaration states assistance and author responsibility without claiming completed independent review.

Reproduce with `python3 scripts/build_narrative_paper.py`. The build derives the table from unrounded archived estimates, recomputes the comparison from SCM-level scores, replays existing queries, checks source locations when the private corpus is present, and verifies equations, figure hashes, fonts, anonymity, captions and conference limits. See [verification](../paper/final/verification.json) and the [editorial note](../paper/final/EDITORIAL.md). All final pages were inspected at publication size. No new inference or experiment, push or submission was performed. Original results, review packets, bibliography and figure files remain unchanged; independent researcher adjudication remains pending in its historical records.

---

# Preserved addition: complete narrative-maps conference draft (2026-10-13)

Read [the anonymous Computing Conference 2027 manuscript](../paper/final/GoT-war_final_paper.pdf), [LaTeX source](../paper/final/manuscript.tex), and [internal editorial note](../paper/final/EDITORIAL.md). The paper leads with the Crow reference example, develops six television cases through four detailed application figures, and puts Humpty, Wolf and the calibrated generation assessment in appendices. It uses the actual `svproc` class and unchanged 122 mm publication figures, with short new captions. The earlier explicit-rule benchmark is a separate supporting execution result. No previous experiment, figure, reassessment or manuscript was modified.

Rebuild with `python3 scripts/build_narrative_paper.py` from GoT-war. The command verifies source counts, numerical claims, equation transcriptions, existing intervention results, figure hashes, conference limits and anonymous metadata. The final draft has 14 main pages plus five reference/appendix pages and a 207-word abstract. Source interpretation and author responsibility still require substantive human review; the paper does not claim independent adjudication or measured comprehension gains. There is no anonymous artifact URL yet. The documented storage allowance is now 360 files / 9.5 MiB total / 2 MiB per file to preserve earlier releases and add the separate draft. No inference, push or submission was performed.

---

# Preserved addition: calibrated reassessment and publication figures (2026-10-13)

Read the [balanced simple-story reassessment](../experiments/simple_stories/REASSESSMENT.md), [machine-readable audit](../experiments/simple_stories/reassessment.json), and [publication figure index](../paper/publication/README.md). Seven new SVG/PDF figures cover three author-reference stories and the shortlisted Blackwater, Red Wedding, Bolton (combined mechanism/interventions) and Astapor views. [The actual-class inclusion proof](../paper/publication/example.pdf) supplies manuscript-ready captions. Reproduce with `python3 scripts/publication_figures.py --compile`.

The historical 0/6 describes strict acceptance, not absence of useful events or explanations. Nine of 11 controlled joint descriptions are compatible but not entailed by their partial encodings; two Wolf descriptions conflict with the wrong factual response value. A general adapter recovers unambiguous attachments without changing facts, functions or parent sets. Separate diagnostic projections resolve two Crow questions correctly, leave all four Humpty questions unresolved, and expose a definite wrong Wolf answer; these are not rescored autonomous successes. No corrected SCM or fresh inference is substituted for the original generations.

All prior results, archives and figures remain unchanged. Publication labels/layouts are editorial changes; equations and intervention answers are unchanged. Independent review remains pending. The documented release allowance is now 350 files / 9 MiB total / 2 MiB per file to preserve the old portfolio and add separate publication outputs. Commit on main; do not push or submit.

---

# Preserved addition: simple stories (2026-10-13)

The separately requested introductory experiment is in [`experiments/simple_stories/`](../experiments/simple_stories/RESULTS.md): six frozen texts, three author reference SCMs, twelve intervention questions, exact Qwen request/output records, three SVGs and a three-page PDF, and a comparison table. Reproduce with `python3 scripts/simple_stories.py` from GoT-war. Qwen direct answers: 12/12; valid first constructions: 0/6; three repairs repeat their originals. Reference execution: 12/12; four targeted mutations detected. Figures are labelled author references, not generated successes. The service ran 6.26 minutes / 18,814 generated tokens and was stopped by its scoped watchdog; the pod and Jupyter remain available. Independent researcher review is pending. V1–V4 results and their closed budgets are preserved.

# Research handoff

**Version 4 application delivery (2026-10-13):** six GoT television cases, 18 figure views, partial families and 12 conditional SCMs are in [the gallery/catalogue](../results/v4/GALLERY.html), [vector portfolio](../figures/v4/PORTFOLIO.pdf) and [results](../results/v4/RESULTS.md). All 18 selected queries remain unresolved in the broad partial families; six separate the two explicit scenarios. This is an exploratory application portfolio, not validated literary discovery. [Method/reproduction](V4_METHOD.md) and [pending review](../results/v4/REVIEW_PACKET.md) explain the limits. The replacement authorized pod ran 17 Qwen source passes (36,659 generated tokens); Codex constructed and revised the final source-grounded hypotheses. Its exact token metadata is unavailable. No new benchmark or manuscript rewrite was run. Raw records/transcripts stay local. V1–v3 findings and v3's unrun comparison remain intact. Release limits are 320 files, 8 MiB total, 2 MiB per file; no push or submission.

---

**Version 3 development delivery (2026-10-13):** mechanism-first records, evidence-driven revision, partial finite function families, separate source/description/execution checks, and informative Graphviz rendering are implemented under `src/got_war/v3/`. Read [the v3 report](../results/v3/RESULTS.md), [method/diagnosis](V3_METHOD.md), [catalogue](../results/v3/CATALOGUE.md) and [pending review packet](../results/v3/REVIEW_PACKET.md).

The authorized pod's CUDA initialization failed with code 999 and `/dev/nvidia-uvm` returned an I/O error. The 15:02:48–17:02:48 UTC immutable v3 window was closed at 15:09:56 with zero inference requests/tokens. The planned three-case A/B/C comparison is **unrun**, not a measured negative or positive result. Offline authored fixtures and finite-engine checks are explicitly labeled; no fresh grounded literary construction is claimed. The pod/Jupyter remain intact, and only v3-owned supervision was stopped. Do not reset this completed budget; a subsequent inference attempt requires a separately authorized window.

V1/v2 results and frozen inference code remain unchanged; old researcher review stays pending. All work remains on `main`, with pushing/submission left to the researcher. The documented file allowance is now 280 while the total 8-MiB and single-file 2-MiB caps are unchanged. The versioned bundle restores offline records and preserved pre-inference v3 files without full transcripts or weights.

---

**Preserved version 2 handoff follows.**

**Version 2 delivery:** `campaign_v2_20261012T160349Z` completed all 120 fixed controlled records (24 development, 24 calibration, 72 test). Its original hard deadline remains 2026-10-13 16:03:49 UTC. The project model service stopped after inference at 22:47 UTC on 2026-10-12; the GPU was clear and Jupyter remained available. Final accounting and staged-export checks are separate artifacts. No push or submission is authorized.

Read [the complete version 2 delivery report](../results/v2/DELIVERY.md), [results](../results/v2/RESULTS.md), [error analysis](../results/v2/ERROR_ANALYSIS.md), [manuscript](../paper/v2/manuscript.pdf), and [reproduction guide](V2_REPRODUCIBILITY.md). Primary execution accuracy is 77.8% versus direct 56.7%, with a paired gain of 21.0 points [9.6, 32.8]. Source ranking is worse than direct ranking. Sixteen held-out syntheses fail; 40/72 explanations pass the frozen checks. All failures remain in their primary denominators.

Fresh Five Kings discovery fails. Conditional refinement retains one six-node hypothesis with seven unsupported directional judgments and zero path weights. It demonstrates mathematical coalition distinctions, not a grounded war explanation. The endpoint and factual-null references coincide. The source-review form is unfilled, and the researcher explicitly asked to keep independent review pending. Other application expansion and a second model were not run. The appropriate contribution is a controlled methods evaluation and failure analysis.

The source, inference and analysis protocol is frozen in `configs/v2_frozen_protocol.json`. Do not rewrite version 1 tables, silently repair version 2 scores, or launch further inference under a completed campaign. Full source context and failed candidates remain in ignored project folders; the compact release excludes weights and raw transcripts. Continue to use `main`, preserve the 250-file/8-MiB/2-MiB-per-file release limits, and leave pushing to the researcher.

---

**Preserved version 1 handoff follows.**

The executable prototype, measured comparisons, source audits, figures and anonymous manuscript scaffold are delivered. The application does **not** yet establish source-valid explanations of the three conflicts. Work is committed directly to `main`; nothing has been pushed or submitted.

## Findings

The primary controlled experiment completed 96 text records from 60 generating SCMs, with 12 development, 12 calibration and 36 test SCMs. Both test paraphrases stay in the same split. All primary synthesis prompts use the same verified AST contract. Another 24 records complete three seeds on the predeclared balanced 12-SCM subset, giving 120 records overall without increasing the number of independent SCMs.

| Primary held-out method | Mean eight-query score | 95% SCM bootstrap interval |
| --- | ---: | --- |
| B0: direct text answer | 0.6771 | [0.6232, 0.7309] |
| B1: text plus generated graph | 0.5903 | [0.5365, 0.6458] |
| B2: first admissible executable model | 0.6927 | [0.5798, 0.8056] |
| P: compatible-rule uncertainty handling | 0.7865 | [0.6753, 0.8854] |

P–B0 is +0.1094, with interval [−0.0208, 0.2292]. Overall superiority is not established. B2–B0 is +0.2292 with complete mechanisms and −0.1979 with an omitted mechanism. Initial/eventual validity is 72/80 of 96 primary records, and 92/100 of 120 records including extra seeds. Failed inference remains in the denominator.

The seed subset yields a P–B0 difference of +0.2049 [−0.0487, 0.4271] after averaging seeds within each of 12 SCMs. It is a sensitivity analysis, not another independent test set. A1 evidence weighting does not establish a ranking improvement. A2 naive summation fails the contrast identity on 26/59 admitted primary test texts; maximum absolute error is 3, while coalition efficiency residuals are zero. A post-hoc benchmark weakness is substantial: all 43 identified structural queries in the incomplete condition preserve the factual outcome; 47 others are ambiguous. The benchmark needs harder identified, outcome-changing queries.

## Application status

The corpus contains 32 Wikipedia television episode Plot summaries and 241 segments. HBO and the television wiki returned HTTP 403; the attempted official Emmy screenplay returned HTTP 404. Exact access records are preserved. Robert's Rebellion was replaced at the source gate with the northern campaign against Bolton rule. No book continuity is mixed into the corpus.

| Principal conflict model | Nodes / edges | Paths | Unsupported edges | Distinct retained functions |
| --- | ---: | ---: | ---: | ---: |
| Five Kings | 10 / 13 | 6 | 12 | 1 |
| Northern campaign | 8 / 12 | 6 | 7 | 1 |
| Daenerys's conquest | 3 / 2 | 2 | 2 | 1 |

Only Five Kings meets the size target; this is not a claim that its ten nodes and mechanisms have independent evidential validation. Two accepted Five Kings generations are functionally equivalent. Three diverse mechanisms per case were not obtained. Source compression and model-construction failures contribute to the shortfalls; source-access limitations alone do not explain them. Earlier and failed generations remain archived, and no graphs were padded.

Every retained principal path has zero weakest-link support because it includes an unsupported mechanism. All weighted segment priorities are therefore zero and provide no informative ranking. The exact path allocations reconstruct each assumed 0→1 model contrast: six equal 1/6 shares for Five Kings and the northern campaign, and two 1/2 shares for Daenerys. Those values are not war probabilities, individual event effects, or historical responsibility. Boundary-derived references preserve these allocations; the alternative domain-endpoint contrast reduces them to zero.

All four final free-text explanations fail the trace audit and are withheld. Some prose confuses path and event contributions or claims a uniquely strongest tied path; some audit outputs quote their own instructions. The northern model also introduces “Edmure Tully (the Blackfish)” despite the personal name being absent from the entire frozen packet; the same-model source critic accepted it. The discrepancy remains flagged without an analyst-supplied identity or causal correction. Source/chronology critique is not independent human adjudication.

Paired application baselines share the frozen packets: 16 questions each for Five Kings and the northern campaign, seven for Daenerys, including four factual/structural questions per case. Canonical intervention counts are 12, 12 and 3; Daenerys falls short of the question target. Literary counterfactual outcomes have no gold labels, so baseline/model agreement is descriptive only.

## Verification, resources and failures

The scientific suite passed **19 tests in 3.40 seconds**. Re-execution reproduces all four models' stored queries and attributions, with 35/35 exact source-offset checks matching the private packets. Maximum application efficiency residual is approximately 1.11×10⁻¹⁶. These are software/traceability checks, not semantic truth checks. Graphviz SVG/PDF figures and the anonymous PDF were inspected by the automated assistant at manuscript scale; no human readability study is claimed.

The campaign took approximately **six elapsed hours** through packaging, within the immutable 24-hour ceiling. Qwen3-14B-AWQ used the existing RTX 4090 for substantive extraction, synthesis, repair, evidence assessment and explanation generation. Model-service residency was **5.67 hours**; sampled utilization-weighted GPU time was approximately **2.49 hours**, which is not billed GPU time. Peak sampled VRAM was **21,996 MiB**. The server counted **935,619 generated tokens**, including interrupted streams where exported; completed responses reported 922,897. There were 956 logged requests and 15 API/JSON request failures; validation failures are additional and preserved. The 316 failure-inventory entries overlap across request, repair and stage levels and are not 316 independent failures. Billing cost is unknown.

Initial setup failures involved tokenizer compatibility and an inherited optional downloader setting. Application failures include malformed ASTs and schemas, ungrounded claims, time/scope mistakes, missing outcome evidence in an earlier retrieval stage, invalid background variables and failed prose audits. Exact development decisions and recovery artifacts are retained. Early timeouts before token checkpointing lack complete partial text; this limitation is recorded rather than reconstructed.

Only the project model-service process group was stopped, at 10:36:42 UTC on 2026-10-12. A subsequent check found 1 MiB GPU use, no compute processes, and a Jupyter HTTP 302 response. The pod, SSH and Jupyter remain running. No billing settings were changed. The project watchdog closes through its `COMPLETE` marker. All 956 exact request specifications were synchronized to the ignored local private prompt cache; credentials, source packets, model weights and caches are excluded from Git.

## Files to review

- [Measured results](../results/RESULTS.md), [primary comparisons](../results/method_comparison.csv), [seed sensitivity](../results/seed_robustness_summary.json), and [benchmark diagnostics](../results/diagnostic_summary.json).
- [Causal paths](../results/causal_paths.csv), [weak-support pathways](../results/influential_weak_support.csv), [segment priorities](../results/segment_priorities.csv), and [sensitivity records](../results/sensitivity.json).
- [Source audit](../results/source_audit.csv), [final source critique](../results/final_source_critique.csv), [variable/equation catalog](../results/variable_equation_catalog.csv), and the [unfilled review form](REVIEW_FORM_GENERATED.csv).
- [Five Kings network](../figures/five_kings_network.svg), [northern network](../figures/northern_campaign_network.svg), [Daenerys network](../figures/daenerys_conquest_network.svg), [paired worlds](../figures/paired_counterfactual.pdf), and [path allocation](../figures/path_contributions.pdf). Each principal network has a JSON source/equation index and a PDF export.
- [Anonymous manuscript PDF](../paper/manuscript.pdf) and [LaTeX source](../paper/manuscript.tex), using the downloaded official template and verified reference metadata.
- [Reproduction instructions](REPRODUCIBILITY.md), [usage](../results/usage.json), [verification](../results/artifact_verification.json), [failure inventory](../results/failures.jsonl), and [published artifact manifest](../results/artifact_manifest.json).
- [Repository storage policy](REPOSITORY_STORAGE.md), [compact reproduction manifest](../results/reproduction_manifest.json), and [clean export validation](../results/release_validation.json). The full run archive and its historical manifest remain local; the compressed release retains the inputs needed to reproduce final analyses.

## Scientific decisions for the researcher

1. Decide whether the negative application findings justify a methods/failure-analysis paper, or whether a new authorized campaign with richer primary sources is needed before making literary claims.
2. Independently review event entailment, aliases, within-episode chronology, outcome scope, reference semantics and structural assumptions. The supplied form is unfilled; no human review has occurred.
3. Strengthen the controlled benchmark's identified intervention coverage and evaluate a factual carry-forward baseline in a newly frozen study. Do not retrofit its post-hoc diagnostic into a predeclared result.
4. Review related-work positioning, source licensing, the manuscript's scientific arguments and the conference's GenAI policy before taking authorship responsibility or submitting.

The second model, independent application seed repetitions, evidence-guided selection ablation and interactive explorer were not run. No paper submission or Git push was performed.
