#!/usr/bin/env python3
"""Split the converted end-of-section exercises into one HTML file per problem.

usage: build_exercises.py REPO_ROOT OUT_DIR

Reads <REPO_ROOT>/<chapter>/HTML/*.html (made by convert.py) and writes
OUT_DIR/exercise_<number>_<title>.html, OUT_DIR/figures/*, and OUT_DIR/index.html.
OUT_DIR is expected to be <REPO_ROOT>/MyOpenMath/exercises so that links back
into the textbook (../../<chapter>/HTML/...) resolve.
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
CHAPTERS = ['ch_intro_to_data', 'ch_summarizing_data', 'ch_probability', 'ch_distributions',
            'ch_foundations_for_inf', 'ch_inference_for_props', 'ch_inference_for_means',
            'ch_regr_simple_linear', 'ch_regr_mult_and_log']

CSS = """
body { font-family: Georgia, "Times New Roman", serif; line-height: 1.55; color: #1f2328;
       max-width: 46rem; margin: 1.5rem auto; padding: 0 1rem; }
.eoce-num, .eoce-title, h2 { font-family: "Helvetica Neue", Arial, sans-serif; color: #2a5d8f; }
.eoce-num { font-weight: bold; margin-right: 0.3em; }
h2 { font-size: 1rem; text-transform: uppercase; letter-spacing: 0.05em; margin-top: 1.5rem; }
img { max-width: 100%; height: auto; }
.center, figure { text-align: center; }
table { border-collapse: collapse; margin: 0.75rem auto; font-size: 0.9rem; }
th, td { padding: 0.2rem 0.6rem; }
thead th { border-top: 1.5px solid #333; border-bottom: 1px solid #333; }
tbody tr:last-child td { border-bottom: 1.5px solid #333; }
.table-scroll { overflow-x: auto; }
ol.parts, ol.subparts { list-style: none; counter-reset: part; padding-left: 2.2em; }
ol.parts > li, ol.subparts > li { counter-increment: part; position: relative; margin: 0.3em 0; }
ol.parts > li::before { content: "(" counter(part, lower-alpha) ")"; position: absolute; left: -2.2em; }
ol.subparts > li::before { content: counter(part, lower-roman) "."; position: absolute; left: -2.2em; }
li > p { margin: 0.2em 0; }
.source { font-size: 0.85rem; color: #59636e; }
.solution { background: #e8f0f8; padding: 0.5rem 1rem; border-radius: 4px; }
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


def slug(t):
    t = t.strip().rstrip('.').rstrip('?').lower()
    t = re.sub(r"[’']", '', t)
    t = re.sub(r'[^a-z0-9]+', '_', t).strip('_')
    return t[:60].rstrip('_')


# ---- pass 1: collect every exercise and where it lives ------------------
items = []          # dicts: chapter, page, soup element, number, title, label, id
by_id = {}          # html id of an exercise -> its file name
for ci, ch in enumerate(CHAPTERS, 1):
    d = os.path.join(ROOT, ch, 'HTML')
    pages = sorted(f for f in os.listdir(d) if f.endswith('.html') and f != 'index.html')
    for page in pages:
        soup = BeautifulSoup(open(os.path.join(d, page), encoding='utf-8'), 'html.parser')
        h1 = soup.find('main').find('h1')
        section = h1.get_text(' ', strip=True) if h1 else ''
        for ex in soup.select('div.eoce'):
            num = ex['data-number']
            t = ex.select_one('.eoce-title')
            title = t.get_text(' ', strip=True).rstrip('.') if t else ''
            fname = 'exercise_%s_%s.html' % (num, slug(title) or 'untitled')
            item = {'chapter': ch, 'chnum': ci, 'page': page, 'section': section, 'el': ex,
                    'num': num, 'title': title, 'label': ex.get('data-label'),
                    'id': ex.get('id'), 'file': fname}
            items.append(item)
            if item['id']:
                by_id[(ch, item['id'])] = fname

names = [i['file'] for i in items]
assert len(names) == len(set(names)), 'duplicate file names'

os.makedirs(os.path.join(OUT, 'figures'), exist_ok=True)


def rewrite_link(href, ch, page):
    """Point a link from a chapter page at the right place from OUT."""
    if href.startswith(('http://', 'https://', 'mailto:')):
        return href
    m = re.match(r'(?:\.\./\.\./([^/]+)/HTML/)?([^#]*)(?:#(.*))?$', href)
    tch, tpage, frag = m.group(1) or ch, m.group(2) or page, m.group(3)
    if frag and (tch, frag) in by_id:
        return by_id[(tch, frag)]
    return '../../%s/HTML/%s%s' % (tch, tpage, '#' + frag if frag else '')


# ---- pass 2: write files ------------------------------------------------
copied = set()
for it in items:
    ex = copy.copy(it['el'])
    ch = it['chapter']
    for a in ex.find_all('a', href=True):
        a['href'] = rewrite_link(a['href'], ch, it['page'])
    for im in ex.find_all('img'):
        src = im['src']
        base = os.path.basename(src)
        if base not in copied:
            shutil.copy(os.path.join(ROOT, ch, 'HTML', src), os.path.join(OUT, 'figures', base))
            copied.add(base)
        im['src'] = 'figures/' + base
    # solution: shown as its own section instead of a click-to-open box
    sol_html = ''
    det = ex.find('details', class_='solution')
    if det:
        det.summary.decompose()
        sol_html = '<h2>Solution</h2>\n<div class="solution">%s</div>\n' % det.decode_contents().strip()
        det.decompose()
    src = ex.find('p', class_='source')
    src_html = ''
    if src:
        src.extract()
        src_html = str(src)
    for k in ('class', 'id'):
        ex.attrs.pop(k, None)
    ex['class'] = ['problem']
    metas = '\n'.join('<meta name="%s" content="%s">' % (k, html.escape(str(v), quote=True)) for k, v in [
        ('exercise-number', it['num']), ('exercise-title', it['title']),
        ('exercise-label', it['label'] or ''), ('chapter', it['chnum']),
        ('section', it['section']), ('has-solution', 'true' if sol_html else 'false')])
    where = ('Exercise %s, from <a href="../../%s/HTML/%s%s">%s</a>.' % (
        it['num'], ch, it['page'], '#' + it['id'] if it['id'] else '', html.escape(it['section'])))
    body = (HEAD.format(title=html.escape('Exercise %s: %s' % (it['num'], it['title'])), metas=metas, css=CSS)
            + '<h2>Problem</h2>\n' + str(ex) + '\n' + src_html + '\n' + sol_html + FOOT.format(where=where))
    with open(os.path.join(OUT, it['file']), 'w', encoding='utf-8') as f:
        f.write(body)

# ---- a listing of every file ------------------------------------------
rows, cur = [], None
for it in items:
    if it['chnum'] != cur:
        if cur is not None:
            rows.append('</ul>')
        cur = it['chnum']
        rows.append('<h2>Chapter %d</h2>\n<ul>' % cur)
    rows.append('<li><a href="%s">%s %s</a>%s</li>' % (
        it['file'], it['num'], html.escape(it['title']),
        '' if it['el'].find('details', class_='solution') else ' <small>(no solution in book)</small>'))
rows.append('</ul>')
with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(HEAD.format(title='Exercises', metas='', css=CSS) + '<h1>Exercises, one file per problem</h1>\n'
            + '\n'.join(rows) + FOOT.format(where='%d exercises.' % len(items)))

json.dump([{k: it[k] for k in ('num', 'title', 'label', 'chnum', 'section', 'file')} for it in items],
          open(os.path.join(OUT, 'exercises.json'), 'w'), indent=1)
print(len(items), 'exercise files;', len(copied), 'figures')
