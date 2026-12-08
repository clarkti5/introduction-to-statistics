#!/usr/bin/env python3
"""Split the converted worked Examples into one HTML file per example.

usage: build_examples.py REPO_ROOT OUT_DIR [example|guided_practice]

The third argument picks what to split (default: example). Guided Practice
files get their answer from the book's footnote answer.

Reads <REPO_ROOT>/<chapter>/HTML/*.html (made by convert.py) and writes
OUT_DIR/example_<number>_<first words of the prompt>.html, OUT_DIR/figures/*,
OUT_DIR/index.html and OUT_DIR/examples.json. OUT_DIR is expected to be
<REPO_ROOT>/MyOpenMath/examples, next to MyOpenMath/exercises (made by
build_exercises.py), so links between the two folders and back into the
textbook resolve.

Figures and tables an example refers to ("Figure 2.2 shows ...") are copied
into the example's file under "Referenced figures" so it reads on its own.
"""
import copy
import html
import json
import os
import re
import shutil
import sys

from bs4 import BeautifulSoup

ROOT, OUT = sys.argv[1], sys.argv[2]
KIND = sys.argv[3] if len(sys.argv) > 3 else 'example'
K = {'example': dict(sel='div.box.example', prefix='example', name='Example', answer='Solution',
                     json='examples.json', folder='examples'),
     'guided_practice': dict(sel='div.box.guided-practice', prefix='guided_practice', name='Guided Practice',
                             answer='Answer', json='guided_practices.json', folder='guided_practices')}[KIND]
OTHER = {'example': 'guided_practice', 'guided_practice': 'example'}[KIND]
CHAPTERS = ['ch_intro_to_data', 'ch_summarizing_data', 'ch_probability', 'ch_distributions',
            'ch_foundations_for_inf', 'ch_inference_for_props', 'ch_inference_for_means',
            'ch_regr_simple_linear', 'ch_regr_mult_and_log']
EX_DIR = os.path.join(os.path.dirname(OUT.rstrip('/')), 'exercises')

CSS = """
body { font-family: Georgia, "Times New Roman", serif; line-height: 1.55; color: #1f2328;
       max-width: 46rem; margin: 1.5rem auto; padding: 0 1rem; }
h1, h2 { font-family: "Helvetica Neue", Arial, sans-serif; color: #2a5d8f; }
h1 { font-size: 1.4rem; border-bottom: 3px solid #b03a2e; padding-bottom: 0.3rem; }
h2 { font-size: 1rem; text-transform: uppercase; letter-spacing: 0.05em; margin-top: 1.5rem; }
img { max-width: 100%; height: auto; }
.center, figure { text-align: center; }
figure { margin: 1.25rem 0; }
figcaption { font-size: 0.9rem; color: #59636e; text-align: left; max-width: 38rem; margin: 0.4rem auto 0; }
.fig-num { font-weight: bold; color: #2a5d8f; }
figure .subfig { display: inline-block; vertical-align: top; margin: 0 1%; }
table { border-collapse: collapse; margin: 0.75rem auto; font-size: 0.9rem; }
th, td { padding: 0.2rem 0.6rem; }
thead th { border-top: 1.5px solid #333; border-bottom: 1px solid #333; }
tbody tr:last-child td { border-bottom: 1.5px solid #333; }
.table-scroll { overflow-x: auto; }
.prompt { border-left: 4px solid #2a5d8f; background: #fafcfe; padding: 0.5rem 1rem; }
.solution { padding: 0 0.25rem; }
ol.parts, ol.subparts { list-style: none; counter-reset: part; padding-left: 2.2em; }
ol.parts > li, ol.subparts > li { counter-increment: part; position: relative; margin: 0.3em 0; }
ol.parts > li::before { content: "(" counter(part, lower-alpha) ")"; position: absolute; left: -2.2em; }
ol.subparts > li::before { content: counter(part, lower-roman) "."; position: absolute; left: -2.2em; }
li > p { margin: 0.2em 0; }
.meta { font-size: 0.8rem; color: #59636e; border-top: 1px solid #d0d7de; margin-top: 2rem; padding-top: 0.5rem; }
"""

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{metas}
<script>
window.MathJax = {{ loader: {{ load: ['[tex]/textmacros'] }}, tex: {{ packages: {{ '[+]': ['textmacros'] }}, inlineMath: [['\\\\(', '\\\\)']], displayMath: [['\\\\[', '\\\\]']] }} }};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
<style>{css}</style>
</head>
<body>
"""

FOOT = ('<p class="meta">{where}<br>Adapted from <em>OpenIntro Statistics</em>, Fourth Edition, '
        'by David Diez, Mine &Ccedil;etinkaya-Rundel, and Christopher Barr '
        '(<a href="https://www.openintro.org/book/os/">openintro.org/book/os</a>). '
        'Not affiliated with or endorsed by OpenIntro. Licensed under '
        '<a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>.</p>\n</body>\n</html>\n')

STOP = {'a', 'an', 'the', 'of', 'in', 'on', 'is', 'are', 'to', 'for', 'and', 'or', 'we', 'what', 'how',
        'suppose', 'consider', 'this', 'that', 'be', 'it', 'if', 'do', 'does', 'can', 'would', 'with'}


def slug_from_prompt(el, nwords=6):
    """Examples have no titles: name the file from the prompt's key words."""
    el = copy.copy(el)
    for a in el.select('a.xref'):        # "Figure 2.2", "Example 7.40", ... say nothing about content
        a.replace_with(' ')
    t = el.get_text(' ', strip=True)
    t = re.sub(r'\b(Figures?|Examples?|Guided Practice|Sections?|Exercises?|Chapters?|Appendix)\b', ' ', t)
    t = re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', ' ', t)          # drop math
    t = re.sub(r"[’']", '', t.lower())
    words = [w for w in re.findall(r'[a-z0-9]+', t) if w not in STOP]
    return '_'.join(words[:nwords]) or 'example'


def question_part(box):
    """The box's question, without its title line or answer."""
    if KIND == 'example':
        p = box.find('div', class_='prompt')
        return p if p is not None else box
    q = copy.copy(box)
    for t in q.select('p.box-title, details.answer'):
        t.decompose()
    return q


def answer_part(box):
    if KIND == 'example':
        return box.find('div', class_='solution')
    d = box.find('details', class_='answer')
    if d is None:
        return None
    d = copy.copy(d)
    if d.summary:
        d.summary.decompose()
    return d


# ---- load every chapter page once ---------------------------------------
pages = {}          # (chapter, page) -> soup
for ch in CHAPTERS:
    d = os.path.join(ROOT, ch, 'HTML')
    for page in sorted(os.listdir(d)):
        if page.endswith('.html') and page != 'index.html':
            pages[(ch, page)] = BeautifulSoup(open(os.path.join(d, page), encoding='utf-8'), 'html.parser')

# exercise files made by build_exercises.py, so links to exercises go there
ex_by_id = {}
ex_json = os.path.join(EX_DIR, 'exercises.json')
if os.path.exists(ex_json):
    ex_files = {e['num']: e['file'] for e in json.load(open(ex_json))}
    for (ch, page), soup in pages.items():
        for ex in soup.select('div.eoce[id]'):
            if ex['data-number'] in ex_files:
                ex_by_id[(ch, ex['id'])] = ex_files[ex['data-number']]

# files of the other box kind (examples <-> guided practices), if already built
other_by_id = {}
other_dir = {'example': 'guided_practices', 'guided_practice': 'examples'}[KIND]
other_json = os.path.join(os.path.dirname(OUT.rstrip('/')), other_dir,
                          {'example': 'guided_practices.json', 'guided_practice': 'examples.json'}[KIND])
if os.path.exists(other_json):
    for e in json.load(open(other_json)):
        if e.get('label'):
            other_by_id[(CHAPTERS[e['chnum'] - 1], e['label'])] = '../%s/%s' % (other_dir, e['file'])

items, by_id = [], {}
for ci, ch in enumerate(CHAPTERS, 1):
    for (c, page), soup in sorted(pages.items()):
        if c != ch:
            continue
        h1 = soup.find('main').find('h1')
        section = h1.get_text(' ', strip=True) if h1 else ''
        for ex in soup.select(K['sel']):
            num = ex['data-number']
            prompt = question_part(ex)
            fname = '%s_%s_%s.html' % (K['prefix'], num, slug_from_prompt(prompt))
            it = {'chapter': ch, 'chnum': ci, 'page': page, 'section': section, 'el': ex,
                  'num': num, 'id': ex.get('id'), 'file': fname,
                  'summary': prompt.get_text(' ', strip=True)}
            items.append(it)
            if it['id']:
                by_id[(ch, it['id'])] = fname

names = [i['file'] for i in items]
assert len(names) == len(set(names)), 'duplicate file names'
os.makedirs(os.path.join(OUT, 'figures'), exist_ok=True)
copied = set()


def resolve(href, ch, page):
    """(chapter, page, fragment) a chapter-page link points at."""
    m = re.match(r'(?:\.\./\.\./([^/]+)/HTML/)?([^#]*)(?:#(.*))?$', href)
    return m.group(1) or ch, m.group(2) or page, m.group(3)


def rewrite_link(href, ch, page):
    if href.startswith(('http://', 'https://', 'mailto:')):
        return href
    tch, tpage, frag = resolve(href, ch, page)
    if frag and (tch, frag) in by_id:
        return by_id[(tch, frag)]
    if frag and (tch, frag) in other_by_id:
        return other_by_id[(tch, frag)]
    if frag and (tch, frag) in ex_by_id:
        return '../exercises/' + ex_by_id[(tch, frag)]
    return '../../%s/HTML/%s%s' % (tch, tpage, '#' + frag if frag else '')


def fix_assets(el, ch):
    for im in el.find_all('img'):
        base = os.path.basename(im['src'])
        if base not in copied:
            shutil.copy(os.path.join(ROOT, ch, 'HTML', im['src']), os.path.join(OUT, 'figures', base))
            copied.add(base)
        im['src'] = 'figures/' + base


for it in items:
    ch, page = it['chapter'], it['page']
    ex = copy.copy(it['el'])
    # referenced figures/tables (looked up before links are rewritten)
    figs, seen = [], set()
    for a in ex.select('a.xref'):
        tch, tpage, frag = resolve(a['href'], ch, page)
        soup = pages.get((tch, tpage))
        tgt = soup.find(id=frag) if (soup and frag) else None
        if tgt is not None and tgt.name == 'figure' and frag not in seen and not ex.find(id=frag):
            seen.add(frag)
            fig = copy.copy(tgt)
            fix_assets(fig, tch)
            for b in fig.find_all('a', href=True):
                b['href'] = rewrite_link(b['href'], tch, tpage)
            figs.append(fig)
    for a in ex.find_all('a', href=True):
        tch, tpage, frag = resolve(a['href'], ch, page) if not a['href'].startswith('http') else (None, None, None)
        # figures copied into this file: link to the copy
        a['href'] = '#' + frag if frag in seen else rewrite_link(a['href'], ch, page)
    fix_assets(ex, ch)
    prompt = question_part(ex)
    sol = answer_part(ex)
    other_figs = [f for f in figs]
    metas = '\n'.join('<meta name="%s" content="%s">' % (k, html.escape(str(v), quote=True)) for k, v in [
        ('%s-number' % KIND.replace('_', '-'), it['num']), ('%s-label' % KIND.replace('_', '-'), it['id'] or ''),
        ('has-answer', 'true' if sol is not None else 'false'),
        ('chapter', it['chnum']), ('section', it['section'])])
    where = K['name'] + ' %s, from <a href="../../%s/HTML/%s%s">%s</a>.' % (
        it['num'], ch, page, '#' + it['id'] if it['id'] else '', html.escape(it['section']))
    body = [HEAD.format(title=html.escape('%s %s' % (K['name'], it['num'])), metas=metas, css=CSS),
            '<h1>%s %s</h1>' % (K['name'], it['num']),
            '<div class="prompt">%s</div>' % prompt.decode_contents().strip()]
    if sol is not None:
        body += ['<h2>%s</h2>' % K['answer'], '<div class="solution">%s</div>' % sol.decode_contents().strip()]
    else:
        body += ['<p class="meta">The book gives no separate answer for this one.</p>']
    if other_figs:
        body.append('<h2>Referenced figures</h2>')
        body += [str(f) for f in other_figs]
    body.append(FOOT.format(where=where))
    with open(os.path.join(OUT, it['file']), 'w', encoding='utf-8') as f:
        f.write('\n'.join(body))
    it['nfigs'] = len(other_figs)
    it['has_answer'] = sol is not None

# ---- listing --------------------------------------------------------------
rows, cur = [], None
for it in items:
    if it['chnum'] != cur:
        if cur is not None:
            rows.append('</ul>')
        cur = it['chnum']
        rows.append('<h2>Chapter %d</h2>\n<ul>' % cur)
    s = it['summary']
    s = s if len(s) <= 110 else s[:107].rsplit(' ', 1)[0] + '…'
    rows.append('<li><a href="%s">%s %s</a> — %s</li>' % (it['file'], K['name'], it['num'], html.escape(s)))
rows.append('</ul>')
with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(HEAD.format(title=K['name'] + 's', metas='', css=CSS)
            + '<h1>%ss, one file each</h1>\n' % K['name']
            + '\n'.join(rows) + FOOT.format(where='%d files.' % len(items)))
json.dump([{'num': it['num'], 'label': it['id'], 'chnum': it['chnum'], 'section': it['section'],
            'file': it['file'], 'referenced_figures': it['nfigs'], 'has_answer': it['has_answer']}
           for it in items],
          open(os.path.join(OUT, K['json']), 'w'), indent=1)
print(len(items), KIND, 'files;', len(copied), 'figures;',
      sum(1 for i in items if i['nfigs']), 'with referenced figures')
