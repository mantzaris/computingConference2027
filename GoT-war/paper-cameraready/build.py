"""Build the reviewer revision and a word-level diff against paper/final.

Run: python3 GoT-war/paper-cameraready/build.py
Only this directory's outputs and ignored compiler intermediates are written.
No inference, result regeneration, or changes to the original paper are made.
"""
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import zipfile


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = ROOT / "paper/final"
BUILD = ROOT / ".private/cameraready-review/build"
STEM = "main-cameraready"
AUTHORS = ["Alexander V. Mantzaris", "Samira Jahangiri", "James H. Korris"]
REVIEWED_BODY_SHA256 = "1d022721a07863eca5667ddf30dbae91d0352b439669e3e399e5f801c670b856"
AUTHOR_UPDATES = [
    (r"pdfauthor={Alexander V. Mantzaris and James H. Korris}",
     r"pdfauthor={Alexander V. Mantzaris, Samira Jahangiri and James H. Korris}"),
    (r"\author{Alexander V. Mantzaris\inst{1} \and James H. Korris\inst{2}}",
     r"\author{Alexander V. Mantzaris\inst{1} \and Samira Jahangiri\inst{1} \and James H. Korris\inst{2}}"),
    (r"\authorrunning{A. V. Mantzaris and J. H. Korris}",
     r"\authorrunning{A. V. Mantzaris, S. Jahangiri and J. H. Korris}"),
    (r"\email{alexander.mantzaris@ucf.edu}",
     r"\email{alexander.mantzaris@ucf.edu, samira.jahangiri@ucf.edu}"),
]
UNCHANGED = [
    "captions.tex", "benchmark_values.tex", "references.bib",
    "svproc.cls", "aliascnt.sty", "remreset.sty",
    "crow.pdf", "humpty.pdf", "wolf.pdf", "blackwater_mechanism.pdf",
    "red_wedding_mechanism.pdf", "bolton_mechanism_interventions.pdf",
    "astapor_overview.pdf",
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(args, cwd=HERE, env=None):
    result = subprocess.run(args, cwd=cwd, env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(" ".join(map(str, args)) + "\n" + result.stdout[-8000:])
    return result.stdout


def protected_content(source):
    """Check that mathematical expressions, headings and identity are preserved."""
    return {
        "inline_math": re.findall(r"(?<!\\)\$(.*?)(?<!\\)\$", source, re.S),
        "equations": re.findall(r"\\begin\{equation\}(.*?)\\end\{equation\}", source, re.S),
        "headings": re.findall(r"\\(?:sub)?section\*?\{[^\n]*", source),
        "identity": re.findall(r"\\(?:title|titlerunning|author|authorrunning|keywords)\{[^\n]*", source),
        "affiliations": re.findall(r"\\institute\{.*?\\maketitle", source, re.S),
        "figures": re.findall(r"\\begin\{figure\}.*?\\end\{figure\}", source, re.S),
        "citation_keys": sorted(set(k for group in re.findall(r"\\cite\{([^}]+)\}", source)
                                     for k in group.split(","))),
        "preamble": source.split(r"\begin{document}")[0],
        "appendices": source.split(r"\appendix", 1)[1],
    }


def compile_pdf(stem, folder):
    folder.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    for key in ("TEXINPUTS", "BIBINPUTS", "BSTINPUTS"):
        env.pop(key, None)
    env["BIBINPUTS"] = str(HERE) + os.pathsep
    tex = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
           "-file-line-error", "-output-directory=" + str(folder), stem + ".tex"]
    run(tex, env=env)
    run(["bibtex", stem], cwd=folder, env=env)
    for _ in range(3):
        run(tex, env=env)
    pdf = HERE / (stem + ".pdf")
    run(["gs", "-q", "-dBATCH", "-dNOPAUSE", "-sDEVICE=pdfwrite",
         "-dCompatibilityLevel=1.5", "-dEmbedAllFonts=true", "-dSubsetFonts=true",
         "-dCompressFonts=true", "-dOmitInfoDate=true", "-dOmitID=true",
         "-sOutputFile=" + str(pdf), str(folder / (stem + ".pdf"))])
    log = (folder / (stem + ".log")).read_text()
    text = run(["pdftotext", "-layout", str(pdf), "-"])
    (folder / (stem + ".txt")).write_text(text)
    info = run(["pdfinfo", str(pdf)])
    fonts = run(["pdffonts", str(pdf)])
    aux = (folder / (stem + ".aux")).read_text()
    assert not re.search(r"undefined|Rerun to get cross-references right", log, re.I), stem
    assert "Overfull" not in log, stem + ": overfull box"
    assert not re.search(r"\sno\s+(?:yes|no)\s+(?:yes|no)\s+\d+\s+\d+\s*$", fonts, re.M), stem
    assert all(name in text for name in AUTHORS), stem
    assert "samira.jahangiri@ucf.edu" in text, stem
    metadata_author = re.search(r"^Author:\s*(.*)$", info, re.M)[1]
    assert all(name in metadata_author for name in AUTHORS), stem
    assert [metadata_author.index(name) for name in AUTHORS] == sorted(metadata_author.index(name) for name in AUTHORS), stem
    if stem == STEM:
        first_page = text.split("\f", 1)[0]
        assert [first_page.index(name) for name in AUTHORS] == sorted(first_page.index(name) for name in AUTHORS)
    return {
        "pages": int(re.search(r"Pages:\s+(\d+)", info)[1]),
        "main_pages": int(re.search(r"\\newlabel\{sec:main-end\}\{\{[^}]*\}\{(\d+)\}", aux)[1]),
        "references": len(re.findall(r"\\bibcite\{", aux)),
        "figure_captions": len(re.findall(r"^Fig\. \d+\.", text, re.M)),
        "resolved_references": True, "no_overfull_boxes": True,
        "embedded_fonts": True, "sha256": sha(pdf), "bytes": pdf.stat().st_size,
    }


def make_source_zip(clean):
    """Package the clean source and fresh bibliography after a successful build."""
    entries = {STEM + ".tex": (HERE / (STEM + ".tex")).read_bytes()}
    entries.update({name: (HERE / name).read_bytes() for name in UNCHANGED})
    entries[STEM + ".bbl"] = (BUILD / "clean" / (STEM + ".bbl")).read_bytes()
    instructions = (
        "Camera-ready source package\n\n"
        "Explaining Narrative Events with Generative AI and Structural Causal Models\n"
        "Alexander V. Mantzaris, Samira Jahangiri and James H. Korris\n\n"
        "Main source: main-cameraready.tex\nOutput: main-cameraready.pdf\n\n"
        "Extract all files into one directory. Requires pdfLaTeX, BibTeX,\n"
        "newtxtext/newtxmath and the standard packages listed in the source.\n"
        "The class/styles, seven figure PDFs, bibliography, captions and benchmark\n"
        "table are included. No repository paths are required.\n\n"
        "Compile from the extracted directory:\n"
        "pdflatex -interaction=nonstopmode -halt-on-error main-cameraready.tex\n"
        "bibtex main-cameraready\n"
        "pdflatex -interaction=nonstopmode -halt-on-error main-cameraready.tex\n"
        "pdflatex -interaction=nonstopmode -halt-on-error main-cameraready.tex\n\n"
        "The generated main-cameraready.bbl is included as well as references.bib.\n"
        "The clean paper has %d pages (%d main text, %d references/appendices).\n"
        "This package contains the clean camera-ready sources, without review markup.\n"
        % (clean["pages"], clean["main_pages"], clean["pages"] - clean["main_pages"])
    )
    entries["README_SOURCE.txt"] = instructions.encode()
    archive = HERE / (STEM + "-source.zip")
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as bundle:
        for name, data in entries.items():
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, data)
    with zipfile.ZipFile(archive) as bundle:
        assert bundle.testzip() is None
        assert set(bundle.namelist()) == set(entries)
        assert all(bundle.read(name) == data for name, data in entries.items())
    return {"file": archive.name, "sha256": sha(archive), "bytes": archive.stat().st_size,
            "members": {name: hashlib.sha256(data).hexdigest() for name, data in entries.items()}}


def main():
    baseline_paths = [p for p in BASE.iterdir() if p.is_file()]
    baseline_hashes = {p.name: sha(p) for p in baseline_paths}
    before = (BASE / "manuscript.tex").read_text()
    after = (HERE / (STEM + ".tex")).read_text()
    # Allow exactly the requested author fields, preserving the reviewed body.
    original_authorship = after
    for old, new in AUTHOR_UPDATES:
        assert before.count(old) == original_authorship.count(new) == 1, new
        original_authorship = original_authorship.replace(new, old)
    assert protected_content(before) == protected_content(original_authorship), "Protected manuscript content changed"
    assert hashlib.sha256(after.split(r"\maketitle", 1)[1].encode()).hexdigest() == REVIEWED_BODY_SHA256, "Reviewed manuscript body changed"
    for name in UNCHANGED:
        assert sha(BASE / name) == sha(HERE / name), "Changed supporting input: " + name

    patch = "".join(difflib.unified_diff(
        before.splitlines(keepends=True), after.splitlines(keepends=True),
        fromfile="paper/final/manuscript.tex",
        tofile="paper-cameraready/main-cameraready.tex"))
    (HERE / "changes.patch").write_text(patch)
    diff = run(["latexdiff", "--type=UNDERLINE", "--disable-citation-markup",
                "--math-markup=0", "--graphics-markup=none",
                str(BASE / "manuscript.tex"), str(HERE / (STEM + ".tex"))])
    diff = diff.replace(str(BASE / "manuscript.tex"), "../paper/final/manuscript.tex")
    diff = diff.replace(str(HERE / (STEM + ".tex")), STEM + ".tex")
    diff = diff.replace("%DIF > \n", "%DIF >\n")
    # Markup is confined to the review copy; the clean manuscript has no legend.
    legend = (r"\par\smallskip{\footnotesize\noindent Review copy: "
              r"\DIFadd{blue underlining = additions}; "
              r"\DIFdel{red strikeout = deletions}.}\par\smallskip")
    diff = diff.replace(r"\maketitle", r"\maketitle" + "\n" + legend, 1)
    (HERE / (STEM + "-diff.tex")).write_text(diff)

    clean = compile_pdf(STEM, BUILD / "clean")
    marked = compile_pdf(STEM + "-diff", BUILD / "diff")
    assert clean["main_pages"] <= 18 and clean["pages"] - clean["main_pages"] <= 7
    assert clean["references"] == marked["references"] == 29
    assert clean["figure_captions"] == marked["figure_captions"] == 7
    assert baseline_hashes == {p.name: sha(p) for p in baseline_paths}, "Original paper changed"
    archive = make_source_zip(clean)

    words = lambda s: re.findall(r"\b[\w]+(?:[-'][\w]+)*\b", s)
    old_words, new_words = words(before), words(after)
    matcher = difflib.SequenceMatcher(None, old_words, new_words, autojunk=False)
    removed = added = retained = 0
    for tag, a, b, c, d in matcher.get_opcodes():
        if tag == "equal":
            retained += b-a
        else:
            removed += b-a
            added += d-c
    abstract = after.split(r"\begin{abstract}")[1].split(r"\keywords")[0]
    assert 150 <= len(words(abstract)) <= 250
    report = {
        "baseline": "paper/final/manuscript.tex",
        "baseline_sha256": sha(BASE / "manuscript.tex"),
        "source_sha256": sha(HERE / (STEM + ".tex")),
        "original_paper_files_unchanged": True,
        "unchanged_supporting_inputs": {n: sha(HERE / n) for n in UNCHANGED},
        "protected_content_unchanged": [k for k in protected_content(before) if k not in ("identity", "preamble", "affiliations")],
        "preserved_except_requested_author_fields": ["identity", "preamble", "affiliations"],
        "authorship_update": {"authors_in_order": AUTHORS, "second_author_email": "samira.jahangiri@ucf.edu",
                              "second_author_affiliation": "Same existing UCF affiliation as Alexander V. Mantzaris (institution 1), USA",
                              "reviewed_body_unchanged": True, "reviewed_body_sha256": REVIEWED_BODY_SHA256},
        "word_diff": {"scope": "Word tokens in LaTeX source, including commands; punctuation excluded",
                      "original": len(old_words), "revised": len(new_words),
                      "retained": retained, "removed": removed, "added": added},
        "abstract_words": len(words(abstract)),
        "clean_pdf": clean, "diff_pdf": marked,
        "source_zip": archive,
        "scientific_scope": "Text revision only; no new annotation, comparison experiment, inference or result claims.",
    }
    (HERE / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: report[k] for k in ["word_diff", "abstract_words", "clean_pdf", "diff_pdf"]}, indent=2))


if __name__ == "__main__":
    main()
