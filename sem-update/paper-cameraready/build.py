"""Compile the minimal reviewer revision and its diff against the final submission.

Run with Python 3. Requires XeLaTeX, latexdiff, Poppler, the original fonts,
and the unchanged baseline in ../manuscript. No experiments are run.
"""
from pathlib import Path
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import zipfile

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'manuscript'
BUILD = HERE / 'build'
STEM = 'main-cameraready'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def make_source_zip():
    """Bundle only the clean manuscript and its portable compilation inputs."""
    assets = json.loads((HERE/'assets.json').read_text())['assets']
    inputs = [STEM+'.tex', 'references.bib'] + list(assets)
    for name, asset in assets.items():
        assert sha(HERE/name) == asset['sha256'], 'Asset checksum mismatch: '+name
    readme = (
        'Graph Repair and Intervention Prediction with Generative Structural Equation Models\n'
        'Camera-ready source: Alexander V. Mantzaris and James H. Korris.\n\n'
        'Requires XeLaTeX and a legitimate installation of Times New Roman\n'
        '(regular, bold, italic and bold italic). Fonts are not bundled.\n'
        'Standard LaTeX packages listed in main-cameraready.tex are required,\n'
        'including fontspec, newtxmath, xurl, hyperref, amsmath, amssymb,\n'
        'graphicx, booktabs, array and multicol.\n\n'
        'Extract all files together, preserving the figures/ directory.\n'
        'From the extracted directory run three times:\n'
        'xelatex -halt-on-error main-cameraready.tex\n\n'
        'Output: main-cameraready.pdf. No repository checkout is required.\n'
        'The formatted bibliography is embedded in main-cameraready.tex;\n'
        'references.bib is optional citation metadata. No BibTeX step is needed.\n'
    )
    entries = {name: (HERE/name).read_bytes() for name in inputs}
    entries['README_SOURCE.txt'] = readme.encode('utf-8')
    archive = HERE/(STEM+'-source.zip')
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as bundle:
        for name, data in entries.items():
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, data)
    with zipfile.ZipFile(archive) as bundle:
        assert bundle.testzip() is None
        assert set(bundle.namelist()) == set(entries)
        assert all(bundle.read(name) == data for name, data in entries.items())
    return dict(file=archive.name, sha256=sha(archive), bytes=archive.stat().st_size,
                members={name: hashlib.sha256(data).hexdigest() for name, data in entries.items()})


def run(args, env=None):
    result = subprocess.run(args, cwd=HERE, env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(' '.join(map(str, args))+'\n'+result.stdout[-8000:])
    return result.stdout


def protected(text):
    return {
        'preamble': text.split(r'\begin{document}')[0],
        'identity': text.split(r'\begin{document}')[1].split(r'\begin{abstract}')[0],
        'keywords': re.findall(r'\\keywords\{[^\n]*', text),
        'headings': re.findall(r'\\(?:sub)*section\*?\{[^\n]*', text),
        'inline_math': re.findall(r'(?<!\\)\$(.*?)(?<!\\)\$', text, re.S),
        'equations': re.findall(r'\\begin\{equation\}.*?\\end\{equation\}', text, re.S),
        'tables': re.findall(r'\\begin\{table\}.*?\\end\{table\}', text, re.S),
        'figures': re.findall(r'\\begin\{figure\}.*?\\end\{figure\}', text, re.S),
        'citations': re.findall(r'\\cite\{[^}]+\}', text),
        'bibliography': text.split(r'\begin{thebibliography}')[1],
    }


def compile_pdf(stem):
    folder = BUILD / stem
    folder.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    env.update(TEXINPUTS=str(HERE)+':', TEXMFVAR=str(BUILD/'texmf-var'),
               TEXMFCONFIG=str(BUILD/'texmf-config'))
    command = ['xelatex', '-interaction=nonstopmode', '-halt-on-error',
               '-file-line-error', '-recorder', '-output-directory='+str(folder), stem+'.tex']
    for stage in range(3):
        (folder/('latex%d.stdout'%stage)).write_text(run(command, env))
    pdf = HERE/(stem+'.pdf')
    shutil.copyfile(folder/(stem+'.pdf'), pdf)
    text = run(['pdftotext', '-layout', str(pdf), '-'])
    (folder/'manuscript.txt').write_text(text)
    log = (folder/(stem+'.log')).read_text(errors='replace')
    assert not re.search(r'undefined|Rerun to get cross-references right', log, re.I), stem
    assert 'Overfull' not in log, stem+': overfull box'
    info = run(['pdfinfo', str(pdf)])
    fonts = run(['pdffonts', str(pdf)])
    assert not re.search(r'\sno\s+(?:yes|no)\s+(?:yes|no)\s+\d+\s+\d+\s*$', fonts, re.M), stem
    assert 'TimesNewRomanPSMT' in fonts, 'Original text font missing'
    aux = (folder/(stem+'.aux')).read_text()
    page = lambda label: int(re.search(r'\\newlabel\{'+label+r'\}\{\{[^}]*\}\{(\d+)\}', aux)[1])
    keys = re.findall(r'\\bibcite\{([^}]+)\}', aux)
    assert len(keys) == len(set(keys)) == 21
    return dict(pages=int(re.search(r'Pages:\s+(\d+)', info)[1]),
                main_pages=page('maintext-end'), appendix_start_page=page('appendix-start'),
                references=len(keys), no_overfull_boxes=True, resolved_references=True,
                embedded_fonts=True, sha256=sha(pdf), bytes=pdf.stat().st_size)


def main():
    manifest = json.loads((HERE/'revisions.json').read_text())
    assert sha(BASE/'main.tex') == manifest['baseline_sha256'], 'Baseline source changed'
    before = (BASE/'main.tex').read_text()
    after = (HERE/(STEM+'.tex')).read_text()
    expected = before
    for edit in manifest['edits']:
        assert expected.count(edit['before']) == edit['occurrences'], edit['reason']
        expected = expected.replace(edit['before'], edit['after'])
    assert expected == after, 'Source contains changes outside the recorded reviewer edits'
    assert protected(before) == protected(after), 'Protected paper content changed'
    assets = json.loads((HERE/'assets.json').read_text())['assets']
    unchanged = ['assets.json', 'references.bib'] + list(assets)
    for name in unchanged:
        assert sha(HERE/name) == sha(BASE/name), 'Supporting asset changed: '+name
    originals = [p for p in BASE.iterdir() if p.is_file()] + [BASE/name for name in assets if '/' in name]
    originals.append(HERE.parent/'main.pdf')
    baseline_hashes = {str(p): sha(p) for p in originals}

    (HERE/'changes.patch').write_text(''.join(difflib.unified_diff(
        before.splitlines(keepends=True), after.splitlines(keepends=True),
        fromfile='manuscript/main.tex', tofile='paper-cameraready/main-cameraready.tex')))
    diff = run(['latexdiff', '--type=UNDERLINE', '--disable-citation-markup',
                '--math-markup=0', '--graphics-markup=none',
                str(BASE/'main.tex'), str(HERE/(STEM+'.tex'))])
    diff = diff.replace(str(BASE/'main.tex'), '../manuscript/main.tex')
    diff = diff.replace(str(HERE/(STEM+'.tex')), STEM+'.tex')
    legend = (r'\par\smallskip{\footnotesize\noindent Review copy: '
              r'\DIFadd{blue underlining = additions}; '
              r'\DIFdel{red strikeout = deletions}.}\par\smallskip')
    diff = diff.replace(r'\maketitle', r'\maketitle'+'\n'+legend, 1)
    (HERE/(STEM+'-diff.tex')).write_text(diff)

    clean = compile_pdf(STEM)
    marked = compile_pdf(STEM+'-diff')
    archive = make_source_zip()
    assert clean['main_pages'] <= 18 and clean['pages']-clean['main_pages'] <= 7
    assert baseline_hashes == {str(p): sha(p) for p in originals}, 'Original files changed'
    words = lambda s: re.findall(r"\b[\w]+(?:[-'][\w]+)*\b", s)
    old, new = words(before), words(after)
    retained = removed = added = 0
    for tag, a, b, c, d in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if tag == 'equal': retained += b-a
        else: removed += b-a; added += d-c
    abstract = after.split(r'\begin{abstract}')[1].split(r'\keywords')[0]
    assert 150 <= len(words(abstract)) <= 250
    report = dict(baseline='manuscript/main.tex', baseline_commit=manifest['baseline_commit'],
                  baseline_sha256=manifest['baseline_sha256'], source_sha256=sha(HERE/(STEM+'.tex')),
                  original_files_unchanged=True, protected_content_unchanged=list(protected(before)),
                  supporting_inputs_unchanged={n:sha(HERE/n) for n in unchanged},
                  scoped_replacements=len(manifest['edits']),
                  replacement_occurrences=sum(e['occurrences'] for e in manifest['edits']),
                  word_diff=dict(scope='Word tokens in LaTeX source, including commands; punctuation excluded',
                                 original=len(old), revised=len(new), retained=retained, removed=removed, added=added),
                  abstract_words=len(words(abstract)), clean_pdf=clean, diff_pdf=marked,
                  source_zip=archive,
                  scope='Reviewer-requested text changes only; no new experiments, numerical results or causal claims.')
    (HERE/'verification.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ['scoped_replacements','replacement_occurrences','word_diff','abstract_words','clean_pdf','diff_pdf']}, indent=2))


if __name__ == '__main__':
    main()
