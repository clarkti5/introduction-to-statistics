#!/usr/bin/env python3
"""Convert one OpenIntro Statistics chapter from LaTeX to HTML,
one page per section plus a chapter-exercises page and an index.

usage: convert.py REPO_ROOT CHAPTER_FOLDER CHAPTER_NUMBER OUT_DIR [--list-figures]
"""
import html
import json
import os
import re
import subprocess
import sys

from bs4 import BeautifulSoup, NavigableString

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texutil import strip_comments, sub_macros, sub_envs  # noqa: E402

ROOT, CH, CHNUM, OUT = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
LIST_FIGS = '--list-figures' in sys.argv
WARN = []


def warn(msg):
    WARN.append(msg)
    print('WARNING:', msg, file=sys.stderr)


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def slugify(t):
    t = re.sub(r'\\[A-Za-z]+', '', t)
    t = re.sub(r'[^A-Za-z0-9]+', '-', t).strip('-').lower()
    return t


def html_id(label):
    return re.sub(r'[^A-Za-z0-9_\-:.]', '-', label)


# ---------------------------------------------------------------- 1. load
texdir = os.path.join(ROOT, CH, 'TeX')
main = strip_comments(read(os.path.join(texdir, CH + '.tex')))


def _inline(m):
    return '\n\n' + strip_comments(read(os.path.join(ROOT, m.group(1)))) + '\n\n'


main = re.sub(r'\{?\\input\{([^}]+)\}\}?', _inline, main)
review = strip_comments(read(os.path.join(texdir, 'review_exercises.tex')))
text = main + '\n\nZZPAGEBREAKREVIEWZZ\n\n' + review

# chapter title from the chapterpage block, then drop the block
m = re.search(r'\\begin\{chapterpage\}\{([^}]*)\}', text)
CHAPTER_TITLE = m.group(1) if m else CH
chap_labels = re.findall(r'\\label\{([^}]*)\}',
                         re.search(r'\\begin\{chapterpage\}.*?\\end\{chapterpage\}', text, re.S).group(0))
text = re.sub(r'\\begin\{chapterpage\}.*?\\end\{chapterpage\}', '', text, flags=re.S)
text = re.sub(r'\\renewcommand\{\\chapterfolder\}\{[^}]*\}', '', text)


# ------------------------------------- 1b. expand macros defined in the chapter
def expand_user_macros(s):
    from texutil import parse_args
    pat = re.compile(r'\\(?:re)?newcommand\*?\s*(?:\{\\([A-Za-z]+)\}|\\([A-Za-z]+))')
    defs = {}
    out, pos = [], 0
    while True:
        m = pat.search(s, pos)
        if not m:
            out.append(s[pos:])
            break
        out.append(s[pos:m.start()])
        name = m.group(1) or m.group(2)
        (nargs, default, body), end = parse_args(s, m.end(), 'oom')
        defs[name] = (int(nargs or 0), body)
        pos = end
    s = ''.join(out)
    if not defs:
        return s
    table = {}
    for name, (n, body) in defs.items():
        def fn(*args, body=body):
            r = body
            for k, a in enumerate(args, 1):
                r = r.replace('#%d' % k, a)
            return r
        table[name] = ('m' * n, fn)
    for _ in range(5):
        s2 = sub_macros(s, table)
        if s2 == s:
            break
        s = s2
    return s


text = expand_user_macros(text)

# numbered display math: the HTML shows no equation numbers, so treat it as
# unnumbered and drop labels inside (they would land inside the math)
def _unnumber(m):
    body = re.sub(r'\\label\{[^}]*\}', '', m.group(2))
    return '\\begin{%s*}%s\\end{%s*}' % (m.group(1), body, m.group(1))


text = re.sub(r'\\begin\{(align|equation|eqnarray|gather)\}(.*?)\\end\{\1\}', _unnumber, text, flags=re.S)
for _ in range(3):
    text = re.sub(r'(\\(?:label|ref|vref|pageref|subref)\{[^{}]*)\{\}', r'\1', text)

# ------------------------------------------- 2. pair footnotemark / footnotetext
marks = []


def _mark(m):
    marks.append(len(marks))
    return 'ZZFNMARK%dZZ' % (len(marks) - 1)


text = re.sub(r'\\footnotemark(\{\})?', _mark, text)
fn_queue = list(range(len(marks)))
fn_text = {}


def _fntext(body):
    if not fn_queue:
        warn('footnotetext without a pending footnotemark')
        return ''
    fn_text[fn_queue.pop(0)] = body
    return ''


text = sub_macros(text, {'footnotetext': ('m', _fntext)})
text = re.sub(r'\\addtocounter\{footnote\}\{[^}]*\}', '', text)
if fn_queue:
    warn('footnotemarks without text: %s' % fn_queue)

# ------------------------------------------------ 3. numbering / label scan
labels = {}          # label -> dict(num, kind, sub, page)


def scan_labels(s):
    tok = re.compile(
        r'\\(section|subsection|subsubsection)(\*?)(?![A-Za-z])'
        r'|\\caption(?![A-Za-z])'
        r'|\\label\{([^}]*)\}'
        r'|\\eoce(?![A-Za-z])'
        r'|\\item(?![A-Za-z])(\s*\[)?'
        r'|\\begin\{(\w+)\}'
        r'|\\end\{(\w+)\}'
        r'|\\subfigure(?![A-Za-z])'
        r'|ZZPAGEBREAKREVIEWZZ')
    sec = sub = fig = eq = eo = subfig = 0
    page = 0
    last = (str(CHNUM), 'Chapter', None)
    stack = []  # [env, saved_last, counter]
    for m in tok.finditer(s):
        g = m.group(0)
        if g == 'ZZPAGEBREAKREVIEWZZ':
            page += 1
            continue
        if m.group(1):
            if m.group(2):
                continue
            if m.group(1) == 'section':
                sec += 1
                sub = 0
                page += 1
                last = ('%d.%d' % (CHNUM, sec), 'Section', None)
            elif m.group(1) == 'subsection':
                sub += 1
                last = ('%d.%d.%d' % (CHNUM, sec, sub), 'Section', None)
        elif g.startswith('\\caption'):
            fig += 1
            subfig = 0
            last = ('%d.%d' % (CHNUM, fig), 'Figure', None)
        elif g.startswith('\\subfigure'):
            subfig += 1
            letter = chr(ord('a') + subfig - 1)
            last = ('%d.%d(%s)' % (CHNUM, fig + 1, letter), 'Figure', letter)
        elif m.group(3) is not None:
            lab = m.group(3)
            if lab in labels:
                warn('duplicate label %s' % lab)
            labels[lab] = {'num': last[0], 'kind': last[1], 'sub': last[2], 'page': page}
        elif g.startswith('\\eoce'):
            eo += 1
            last = ('%d.%d' % (CHNUM, eo), 'Exercise', None)
        elif g.startswith('\\item'):
            if stack and stack[-1][0] in ('enumerate', 'parts', 'subparts') and not m.group(4):
                stack[-1][2] += 1
                n = stack[-1][2]
                kind = stack[-1][0]
                if kind == 'parts':
                    v = chr(ord('a') + n - 1)
                elif kind == 'subparts':
                    v = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii'][n - 1]
                else:
                    v = str(n)
                last = (v, 'item', None)
        elif m.group(5):
            env = m.group(5)
            stack.append([env, last, 0])
            if env == 'figure':
                subfig = 0
            if env in ('nexercise', 'nexample'):
                eq += 1
                last = ('%d.%d' % (CHNUM, eq), 'Guided Practice' if env == 'nexercise' else 'Example', None)
        elif m.group(6):
            if stack:
                last = stack.pop()[1]
    return {'sections': sec, 'figures': fig, 'gp_examples': eq, 'eoce': eo}


counts = scan_labels(text)
for lab in chap_labels:
    labels[lab] = {'num': str(CHNUM), 'kind': 'Chapter', 'sub': None, 'page': 0}

# chapter-level labels for every chapter (lets "Chapter~\\ref{...}" work book-wide)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chapters.json')) as f_:
    CHAPTERS = json.load(f_)

# labels from chapters converted earlier (--xref DIR, repeatable)
XREF = {}
for i_, arg in enumerate(sys.argv):
    if arg == '--xref':
        d = sys.argv[i_ + 1]
        with open(os.path.join(d, '.labels.json')) as f_:
            for k, v in json.load(f_).items():
                v['href'] = os.path.relpath(os.path.join(d, v['file']), OUT)
                XREF[k] = v

# --------------------------------------------------------- 4. solutions
solsrc = strip_comments(read(os.path.join(ROOT, 'extraTeX', 'eoceSolutions', 'eoceSolutions.tex')))
chunks = re.split(r'\\eocesolch\{[^}]*\}', solsrc)
solutions = []
if len(chunks) > CHNUM:
    sub_macros(chunks[CHNUM], {'eocesol': ('m', lambda b: solutions.append(b) or '')})
# eocesol steps the counter by two: solutions belong to exercises 1, 3, 5, ...
SOL_BY_NUM = {2 * i + 1: s for i, s in enumerate(solutions)}
if len(solutions) != (counts['eoce'] + 1) // 2:
    warn('found %d solutions for %d exercises' % (len(solutions), counts['eoce']))

# ------------------------------------------------------ 5. transformation
META = {}
IMAGES = []
ANCHORS = []
REFS = []
CITES = []


def meta(d):
    META[len(META)] = d
    return 'ZZMETA%dZZ' % (len(META) - 1)


def include_graphics(opt, path):
    """A raw \\includegraphics[width=..]{<chapter>/figures/<dir>/<file>}."""
    m = re.search(r'width\s*=\s*([^,\]]+)', opt or '')
    width = m.group(1).strip() if m else None
    parts = path.strip().split('/figures/', 1)
    rel = parts[1] if len(parts) == 2 else path.strip()
    d, f = os.path.split(rel)
    return img(None, width, d or f, f)


def figure_full_path(alt, width, path):
    """\\FigureFullPath[alt]{width}{<chapter>/figures/<dir>/<file>}: a figure given by its path
    from the repository root (used in the exercise solutions and in Chapters 7-9). Before
    this was handled, these figures were silently dropped."""
    p = path.strip()
    parts = p.split('/figures/', 1)
    if len(parts) == 2:
        chap, rel = parts
        d, f = os.path.split(rel)
        if chap != CH:  # a figure kept in another chapter's folder
            d = os.path.join('..', '..', chap, 'figures', d)
    else:
        d, f = os.path.split(p)
    return img(alt, width and width.strip() + '\\textwidth', d, f)


def scaled(k, w):
    w = (w or '').strip()
    return '%g\\textwidth' % (float(k) * (float(w) if w else 1.0))


def img(alt, width, d, f):
    IMAGES.append({'alt': alt or '', 'width': (width or '').strip(), 'dir': d, 'file': f})
    return '{}ZZIMG%dZZ' % (len(IMAGES) - 1)


def cite_token(key):
    CITES.append(key.strip())
    return '{}ZZCITE%dZZ' % (len(CITES) - 1)


state = {'sec': 0, 'sub': 0, 'fig': 0, 'eq': 0, 'eoce': 0}


def do_section(star, title):
    if star:
        return '\n\n\\section*{%s}\n\n' % title
    state['sec'] += 1
    state['sub'] = 0
    return '\n\nZZPAGE%dZZ\n\n\\section*{ZZSECNUM%d.%dZZ %s}\n\n' % (
        state['sec'], CHNUM, state['sec'], title)


def do_subsection(star, title):
    if star:
        return '\n\n\\subsection*{%s}\n\n' % title
    state['sub'] += 1
    return '\n\n\\subsection*{ZZSECNUM%d.%d.%dZZ %s}\n\n' % (CHNUM, state['sec'], state['sub'], title)


# sections and subsections in one ordered pass
def _sections(s):
    # \\section[short]{long}: the short form is the plain one meant for headers/TOC
    pat = re.compile(r'\\(section|subsection)(\*?)(?![A-Za-z])')
    out, pos = [], 0
    from texutil import parse_args
    while True:
        m = pat.search(s, pos)
        if not m:
            out.append(s[pos:])
            return ''.join(out)
        out.append(s[pos:m.start()])
        (short, title), e = parse_args(s, m.end(), 'om')
        title = short if short else title
        out.append((do_section if m.group(1) == 'section' else do_subsection)(m.group(2), title))
        pos = e


text = _sections(text)


# environments ----------------------------------------------------------
def env_gp(body):
    state['eq'] += 1
    num = '%d.%d' % (CHNUM, state['eq'])
    answers = []

    def take(m):
        i = int(m.group(1))
        if i in fn_text:
            answers.append(fn_text.pop(i))
        return ''
    body = re.sub(r'ZZFNMARK(\d+)ZZ', take, body)
    ans = ''.join('\n\n\\begin{oigpanswer}\n%s\n\\end{oigpanswer}\n' % a for a in answers)
    return '\n\n\\begin{oigp}\n%s\n\n%s\n%s\n\\end{oigp}\n\n' % (
        meta({'type': 'gp', 'num': num}), body, ans)


def env_example(body, prompt):
    state['eq'] += 1
    num = '%d.%d' % (CHNUM, state['eq'])
    return ('\n\n\\begin{oiexample}\n%s\n\n%s\n\n\\begin{oiexanswer}\n%s\n\\end{oiexanswer}\n'
            '\\end{oiexample}\n\n') % (meta({'type': 'example', 'num': num}), prompt, body)


def env_onebox(body, title):
    return '\n\n\\begin{oionebox}\n%s \\textbf{%s}\n\n%s\n\\end{oionebox}\n\n' % (
        meta({'type': 'onebox'}), title, body)


def unwrap(body, *a):
    return '\n\n' + body + '\n\n'


def scale_figs(body, w):
    """Figures inside a minipage were sized relative to the minipage."""
    m = re.match(r'\s*([\d.]+)\s*\\(textwidth|linewidth)', w or '')
    if not m:
        return body
    return re.sub(r'\\Figure(s{0,2})(?![A-Za-z])', r'\\Figure\1X{%s}' % m.group(1), body)


def tipbox(arg, body):
    """tipBox puts \\tipBoxTitle{title} and the text together in its argument."""
    from texutil import parse_args
    m = re.match(r'\s*\\tipBoxTitle', arg)
    title, rest = '', arg
    if m:
        (opt, title), end = parse_args(arg, m.end(), 'om')
        rest = arg[end:]
    return '\n\n\\begin{oionebox}\n%s \\textbf{%s}\n\n%s\n\n%s\n\\end{oionebox}\n\n' % (
        meta({'type': 'onebox'}), title, rest, body)


ENVS = {
    'nexercise': ('', env_gp),
    'nexample': ('m', env_example),
    'exercisewrap': ('', unwrap),
    'examplewrap': ('', unwrap),
    'onebox': ('m', env_onebox),
    'minipage': ('om', lambda b, o, w: '\n\n' + scale_figs(b, w) + '\n\n'),
    'landscape': ('', unwrap),
    'multicols': ('m', unwrap),
    'quotation': ('', lambda b: '\n\\begin{quote}\n%s\n\\end{quote}\n' % b),
    'adjustwidth': ('mm', lambda b, *a: '\n\\begin{quote}\n%s\n\\end{quote}\n' % b),
    'parts': ('', lambda b: '\n\\begin{enumerate}[(a)]\n%s\n\\end{enumerate}\n' % b),
    'subparts': ('', lambda b: '\n\\begin{enumerate}[i.]\n%s\n\\end{enumerate}\n' % b),
    'romanparts': ('', lambda b: '\n\\begin{enumerate}[I.]\n%s\n\\end{enumerate}\n' % b),
    'tipBox': ('m', lambda b, t: tipbox(t, b)),
}
text = sub_envs(text, ENVS)


# end-of-chapter exercises ---------------------------------------------
def do_eoce(content, _sol):
    state['eoce'] += 1
    n = state['eoce']
    num = '%d.%d' % (CHNUM, n)
    cites = []

    def grab(k):
        cites.append(k.strip())
        return ''
    content = sub_macros(content, {'footfullcite': ('m', grab)})
    lab = re.search(r'\\label\{([^}]*)\}', content)
    sol = SOL_BY_NUM.get(n)
    soltex = '\n\n\\begin{oieocesol}\n%s\n\\end{oieocesol}\n' % sol if sol else ''
    return '\n\n\\begin{oieoce}\n%s\n\n%s\n%s\n\\end{oieoce}\n\n' % (
        meta({'type': 'eoce', 'num': num, 'n': n, 'label': lab.group(1) if lab else None,
              'cites': cites}), content.strip(), soltex)


text = sub_macros(text, {'eoce': ('mm', do_eoce)})


# inline macros ---------------------------------------------------------
def redirect(go, txt):
    return '\\href{https://www.openintro.org/redirect.php?go=%s}{%s}' % (go, txt)


def caption(short, body):
    state['fig'] += 1
    SUBFIG['n'] = 0
    return '\\caption{ZZFIGNUM%d.%dZZ %s}' % (CHNUM, state['fig'], body)


SUBFIG = {'n': 0}


def subfigure(cap, body):
    SUBFIG['n'] += 1
    letter = chr(ord('a') + SUBFIG['n'] - 1)
    return '\n\n\\begin{oisubfig}\n%s\n\n(%s) %s\n\\end{oisubfig}\n\n' % (body, letter, cap or '')


SUBREFS = []


def subref(lab):
    SUBREFS.append(lab)
    return '{}ZZSUBREF%dZZ' % (len(SUBREFS) - 1)


def label(lab):
    ANCHORS.append(lab)
    return '{}ZZANC%dZZ' % (len(ANCHORS) - 1)


def pageref(lab):
    REFS.append(lab)
    return '{}ZZPAGEREF%dZZ' % (len(REFS) - 1)


def ref(lab):
    REFS.append(lab)
    return '{}ZZREF%dZZ' % (len(REFS) - 1)


def qt(punct, title):
    return '\\textbf{%s%s}' % (title, '.' if punct is None else punct)


def footnote_mark_leftover(m):
    i = int(m.group(1))
    if i in fn_text:
        return '\\footnote{%s}' % fn_text.pop(i)
    return ''


text = re.sub(r'ZZFNMARK(\d+)ZZ', footnote_mark_leftover, text)

# Column specifications with spaces, like {l | rr | rr} or \multicolumn{2}{| c}{...}, make
# pandoc give up on the whole table and print it as raw text (Exercise 1.44). Drop the spaces.
text = re.sub(r'(\\begin\{tabular\}\{)([^{}]*)\}', lambda m: m.group(1) + m.group(2).replace(' ', '') + '}', text)
text = re.sub(r'(\\multicolumn\{\d+\}\{)([^{}]*)\}', lambda m: m.group(1) + m.group(2).replace(' ', '') + '}', text)

MACROS = {
    'index': ('om', lambda o, a: ''),
    'indexthis': ('mm', lambda a, b: a),
    'term': ('m', lambda a: '\\textbf{%s}' % a),
    'termsub': ('mm', lambda a, b: '\\textbf{%s}' % a),
    'termni': ('m', lambda a: '\\textbf{%s}' % a),
    'hiddenterm': ('m', lambda a: a),
    'data': ('m', lambda a: '\\texttt{%s}' % a),
    'datalink': ('m', lambda a: '\\texttt{%s}' % a),
    'var': ('m', lambda a: '\\texttt{%s}' % a),
    'resp': ('m', lambda a: '\\texttt{%s}' % a),
    'D': ('m', lambda a: a),
    'mbox': ('m', lambda a: a),
    'oiRedirect': ('mm', redirect),
    'Figure': ('omm', lambda alt, w, f: img(alt, w and w + '\\textwidth', f, f)),
    'Figures': ('ommm', lambda alt, w, d, f: img(alt, w and w + '\\textwidth', d, f)),
    'Figuress': ('ommm', lambda alt, w, d, f: img(alt, w, d, f)),
    'FigureX': ('momm', lambda k, alt, w, f: img(alt, scaled(k, w), f, f)),
    'FiguresX': ('mommm', lambda k, alt, w, d, f: img(alt, scaled(k, w), d, f)),
    'FiguressX': ('mommm', lambda k, alt, w, d, f: img(alt, w, d, f)),
    'FigureFullPath': ('omm', figure_full_path),
    'caption': ('om', caption),
    'subfigure': ('om', subfigure),
    'subref': ('m', subref),
    'pageref': ('m', pageref),
    'rule': ('omm', lambda o, a, b: '\\_' * 8),
    'cents': ('', lambda: '¢'),
    'textcent': ('', lambda: '¢'),
    'degree': ('', lambda: '°'),
    'indfunc': ('mm', lambda a, b: '\\texttt{%s}_{\\texttt{%s}}' % (a, b)),
    'lmlevel': ('m', lambda a: ':~\\emph{%s}' % a),
    'textdegree': ('', lambda: '°'),
    'ec': ('m', lambda a: '\\textcolor{%s}{(%s)}' % (COLORS.get('oiB', '#569bbd'), a)),
    'fbox': ('m', lambda a: '\\textbf{%s}' % a),
    'MakeLowercase': ('m', lambda a: a),
    'MakeUppercase': ('m', lambda a: a),
    'includegraphics': ('om', include_graphics),
    'highlight': ('m', lambda a: '\\textbf{%s}' % a),
    'highlightO': ('m', lambda a: '\\textcolor{%s}{\\textbf{%s}}' % (COLORS.get('highlightO', '#1a4dcc'), a)),
    'highlightT': ('m', lambda a: '\\textcolor{%s}{\\emph{%s}}' % (COLORS.get('highlightT', '#994d1a'), a)),
    'rotatebox': ('omm', lambda o, ang, a: a),
    'R': ('', lambda: '\\textbf{R}'),
    'titlebreak': ('o', lambda o: ''),
    'Add': ('m', lambda a: ''),
    'Cut': ('m', lambda a: ''),
    'label': ('m', label),
    'ref': ('m', ref),
    'vref': ('m', ref),
    'qt': ('om', qt),
    'qtq': ('m', lambda t: '\\textbf{%s?}' % t),
    'footfullcite': ('m', lambda k: '\\footnote{%s}' % cite_token(k)),
    'chapterintro': ('m', lambda a: '\n\n' + a + '\n\n'),
    'sectionintro': ('m', lambda a: '\n\n' + a + '\n\n'),
    'exercisesheader': ('o', lambda o: '\n\n\\subsection*{ZZEXHEADZZ%s}\n\n' % (o or 'Exercises')),
    'reviewexercisesheader': ('o', lambda o: ''),
    'setlength': ('mm', lambda a, b: ''),
    'captionsetup': ('m', lambda a: ''),
    'setstretch': ('m', lambda a: ''),
    'addvspace': ('m', lambda a: ''),
    'vspace': ('m', lambda a: ''),
    'hspace': ('m', lambda a: ''),
    'tipBoxTitle': ('om', lambda o, t: '\\textbf{%s}' % t),
    'Comment': ('m', lambda a: ''),
    'CalculatorVideos': ('m', lambda a: ''),
}


def _load_colors():
    cols = {}
    try:
        src = strip_comments(read(os.path.join(ROOT, 'extraTeX', 'style', 'colorsV1.tex')))
    except OSError:
        return cols
    for name, a, b, c in re.findall(r'\\definecolor\{(\w+)\}\{rgb\}\{([\d.]+),([\d.]+),([\d.]+)\}', src):
        cols[name] = '#%02x%02x%02x' % tuple(round(float(x) * 255) for x in (a, b, c))
    return cols


COLORS = _load_colors()


def convert_color(s):
    """\\color{name} switches colour until the end of its group or table cell;
    turn it into \\textcolor{#hex}{...} which pandoc understands."""
    pat = re.compile(r'\\color\{(\w+)\}')
    while True:
        m = pat.search(s)
        if not m:
            return s
        j, depth, n = m.end(), 0, len(s)
        while j < n:
            c = s[j]
            if c == '\\':
                if s.startswith('\\\\', j) and depth == 0:
                    break
                if s.startswith('\\end{', j) and depth == 0:
                    break
                j += 2
                continue
            if c == '{':
                depth += 1
            elif c == '}':
                if depth == 0:
                    break
                depth -= 1
            elif c == '&' and depth == 0:
                break
            j += 1
        col = COLORS.get(m.group(1), m.group(1))
        if m.group(1) == 'black' or col in ('#000000',):
            s = s[:m.start()] + s[m.end():j] + s[j:]
            continue
        s = s[:m.start()] + '\\textcolor{%s}{%s}' % (col, s[m.end():j]) + s[j:]


# a fill-in-the-blank line: \\underline{\\hspace{20mm}}
text = re.sub(r'\\underline\{\\hspace\*?\{[^}]*\}\}', r'\\_\\_\\_\\_\\_\\_\\_\\_', text)
# "{\\color{white}.....}" is the book's trick for indenting a line
text = re.sub(r'\{\\color\{white\}[.]+\}', r'\\quad{}', text)
text = convert_color(text)
# named colours in explicit \\textcolor{name}{..}
text = re.sub(r'\\textcolor\{(\w+)\}', lambda m: '\\textcolor{%s}' % COLORS.get(m.group(1), m.group(1)), text)
text = re.sub(r'\\(vspace|hspace)\*', r'\\\1', text)


def _pageref_phrase(m):
    lab = m.group(2)
    before = text[max(0, m.start() - 120):m.start()]
    if re.search(r'\\ref\{%s\}\s*$' % re.escape(lab), before):
        return ''  # "Figure~\ref{x} on page~\pageref{x}": the page part means nothing online
    return ('In' if m.group(1) == 'On' else 'in') + ' \\pageref{%s}' % lab


text = re.sub(r'\s*\b(on|On)\s+page~?\\pageref\{([^}]*)\}',
              lambda m: ((' ' if m.group(0)[0].isspace() else '') + _pageref_phrase(m))
              if _pageref_phrase(m) else '', text)
text = re.sub(r'page~?\\pageref', r'\\pageref', text)
text = re.sub(r'\\renewcommand\\?[A-Za-z]+\{[^}]*\}', '', text)
text = re.sub(r'\\renewcommand\\[A-Za-z]+', '', text)
text = re.sub(r'\\raisebox\{[^}]*\}(\[[^\]]*\])*', '', text)
text = sub_macros(text, MACROS)

def fix_underline_in_text(s):
    """MathJax only allows \\underline in math, but the book writes
    \\text{... \\underline{X} ...} (Section 3.2). Drop the underline and
    keep the words: \\text{... X ...}."""
    from texutil import match_brace
    out, pos = [], 0
    pat = re.compile(r'\\text\s*\{')
    while True:
        m = pat.search(s, pos)
        if not m:
            out.append(s[pos:])
            return ''.join(out)
        b = m.end() - 1
        e = match_brace(s, b)
        inner = s[b + 1:e - 1]
        out.append(s[pos:m.start()])
        if '\\underline' not in inner:
            out.append(s[m.start():e])
            pos = e
            continue
        pieces, k = [], 0
        for u in re.finditer(r'\\underline\s*\{', inner):
            if u.start() < k:
                continue
            ub = u.end() - 1
            ue = match_brace(inner, ub)
            pieces.append(('t', inner[k:u.start()]))
            pieces.append(('u', inner[ub + 1:ue - 1]))
            k = ue
        pieces.append(('t', inner[k:]))
        # drop the underline but keep its words, all inside one \\text{}
        out.append('\\text{%s}' % ''.join(txt for kind, txt in pieces))
        pos = e


text = fix_underline_in_text(text)

SIMPLE = {
    r'\\us\{\}': r'\\_', r'\\us(?![A-Za-z])': r'\\_',
    r'\$\\pounds(\{\})?\$': '£',
    r'\\pounds(\{\})?': '£',
    r'\\(newpage|clearpage|noindent|centering|raggedright|raggedleft|'
    r'small|footnotesize|scriptsize|normalsize|large|Large|stdvspace|exspace|vfill|hfill|indent)(?![A-Za-z])(\{\})?': '',
    r'\\textwidth-\d+mm': '',
    r'\\cline\{[^}]*\}': '',
}
for k, v in SIMPLE.items():
    text = re.sub(k, v, text)

if LIST_FIGS:
    print(json.dumps(sorted({(i['dir'], i['file']) for i in IMAGES})))
    sys.exit(0)

# ---------------------------------------------------------- 6. split pages
parts = re.split(r'ZZPAGE(\d+)ZZ|ZZPAGEBREAKREVIEWZZ', text)
# re.split with a group: [pre, num1, body1, num2, body2, ..., None, review]
intro_tex = parts[0]
pages = []  # dicts: slug, title, num, tex
i = 1
while i < len(parts):
    num, body = parts[i], parts[i + 1]
    pages.append({'num': num, 'tex': body})
    i += 2
for p in pages:
    if p['num'] is None:
        p['num'] = 'review'
        p['title'] = 'Chapter %d exercises' % CHNUM
        p['slug'] = '%d-%d-chapter-exercises' % (CHNUM, counts['sections'] + 1)
    else:
        t = re.search(r'\\section\*\{ZZSECNUM[\d.]+ZZ (.*?)\}\n', p['tex']).group(1)
        p['title'] = t
        p['slug'] = ('%d-%s-%s' % (CHNUM, p['num'], slugify(t)))[:50].rstrip('-')
        p['num'] = '%d.%s' % (CHNUM, p['num'])
        # the page's <h1> comes from the template
        p['tex'] = re.sub(r'\\section\*\{ZZSECNUM[\d.]+ZZ .*?\}\n', '', p['tex'], count=1)
    p['tex'] = p['tex'].replace('\\subsection*{', '\\section*{')  # h2 inside page via shift

PAGE_FILES = ['index.html'] + [p['slug'] + '.html' for p in pages]

# --------------------------------------------------------- 7. bibliography
BIB = {}


def parse_bib(path):
    """Minimal .bib reader: key -> (type, {field: raw value})."""
    from texutil import match_brace
    src = read(path)
    out = {}
    for m in re.finditer(r'@(\w+)\s*\{\s*([^,\s]+)\s*,', src):
        start = src.index('{', m.start())
        try:
            end = match_brace(src, start)
        except ValueError:
            continue
        body = src[m.end():end - 1]
        fields = {}
        for f in re.finditer(r'(\w+)\s*=\s*', body):
            j = f.end()
            if j < len(body) and body[j] == '{':
                e = match_brace(body, j)
                fields.setdefault(f.group(1).lower(), body[j + 1:e - 1])
            elif j < len(body) and body[j] == '"':
                e = body.index('"', j + 1)
                fields.setdefault(f.group(1).lower(), body[j + 1:e])
        out[m.group(2)] = (m.group(1).lower(), fields)
    return out


def _note_to_html(note):
    t = sub_macros(note, {'oiRedirect': ('mm', redirect), 'urlwofont': ('m', lambda u: '\\url{%s}' % u)})
    return tex_inline_to_html(t)


def build_bib(keys):
    """Format each citation on its own (formatting them together makes citeproc
    replace repeated authors with '———' and add 'n.d.a', 'n.d.b', ...).
    Entries that are only a 'note' (most @misc data sources) are rendered
    straight from the note, which citeproc would otherwise drop."""
    keys = sorted(set(keys))
    bibpath = os.path.join(ROOT, 'eoce.bib')
    entries = parse_bib(bibpath)
    for k in keys:
        typ, fields = entries.get(k, (None, {}))
        if typ is None:
            warn('citation key not found in eoce.bib: %s' % k)
            BIB[k] = html.escape(k)
            continue
        if 'note' in fields and not any(f in fields for f in ('author', 'title', 'journal')):
            BIB[k] = _note_to_html(fields['note'])
            continue
        md = '---\nnocite: |\n  @' + k + '\n---\n'
        r = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html', '--citeproc',
                            '--bibliography', bibpath], input=md, capture_output=True, text=True)
        soup = BeautifulSoup(r.stdout, 'html.parser')
        d = soup.select_one('div.csl-entry')
        txt = d.decode_contents().strip() if d else ''
        if 'note' in fields and fields['note'].strip():
            note = _note_to_html(fields['note'])
            if BeautifulSoup(note, 'html.parser').get_text().strip() not in BeautifulSoup(txt, 'html.parser').get_text():
                txt = (txt + ' ' + note).strip()
        BIB[k] = txt or html.escape(k)


all_keys = list(CITES)
for mtd in META.values():
    all_keys += mtd.get('cites', [])


# ------------------------------------------------------- 8. figures
def figure_file(d, f):
    base = os.path.join(ROOT, CH, 'figures', d, f)
    if os.path.splitext(f)[1] and os.path.exists(base):
        return base
    for ext in ('.pdf', '.png', '.jpg', '.JPG', '.jpeg'):
        if os.path.exists(base + ext):
            return base + ext
    # The book was built on macOS, where file names ignore case (GRE_intro.pdf is gre_intro.pdf).
    folder, name = os.path.split(base)
    if os.path.isdir(folder):
        stem = os.path.splitext(name)[0].lower() if os.path.splitext(name)[1] else name.lower()
        for cand in sorted(os.listdir(folder)):
            cs, ce = os.path.splitext(cand)
            if cs.lower() == stem and ce.lower() in ('.pdf', '.png', '.jpg', '.jpeg'):
                return os.path.join(folder, cand)
    return None


FIGOUT = {}

# Fonts that R's pdf() device uses without embedding them. ZapfDingbats draws the plotting
# symbols (filled and open circles), Symbol draws Greek letters and math signs. If this machine
# has no substitute, pdftocairo silently draws nothing (or the wrong character) for them, so
# scatterplots and dot plots lose their points. Debian/Ubuntu: install fonts-urw-base35.
# macOS ships ZapfDingbats and Symbol. Alternatively map them in fontconfig to the URW
# fonts that come with TeX Live (uzdr.pfb = Dingbats, usyr.pfb = Standard Symbols L).
_FONT_OK = {}
_FONT_HINT = {'ZapfDingbats': ('dingbat', 'zapf'), 'Symbol': ('symbol',)}


def check_pdf_fonts(src):
    out = subprocess.run(['pdffonts', src], capture_output=True, text=True).stdout.splitlines()[2:]
    for line in out:
        parts = line.split()
        if len(parts) < 5:
            continue
        name, emb = parts[0].split('+')[-1], parts[-4]
        base = next((k for k in _FONT_HINT if name.startswith(k)), None)
        if base is None or emb == 'yes':
            continue
        if base not in _FONT_OK:
            got = subprocess.run(['fc-match', '-f', '%{family}', base],
                                 capture_output=True, text=True).stdout.lower()
            _FONT_OK[base] = any(h in got for h in _FONT_HINT[base]) or got.strip() == base.lower()
        if not _FONT_OK[base]:
            sys.exit('%s uses the font %s, which is not embedded and has no substitute on this '
                     'machine; its points or symbols would be lost. Install fonts-urw-base35 '
                     '(or map %s in fontconfig) and run again.' % (src, base, base))


def convert_figures():
    os.makedirs(os.path.join(OUT, 'figures'), exist_ok=True)
    for d, f in sorted({(i['dir'], i['file']) for i in IMAGES}):
        key = (d, f)  # the name as the page refers to it
        src = figure_file(d, f)
        if not src:
            warn('missing figure %s/%s' % (d, f))
            continue
        ext = os.path.splitext(src)[1].lower()
        f = os.path.splitext(f)[0] if os.path.splitext(f)[1].lower() in ('.pdf', '.png', '.jpg', '.jpeg') else f
        if ext == '.pdf':
            check_pdf_fonts(src)
            dst = os.path.join(OUT, 'figures', f + '.svg')
            subprocess.run(['pdftocairo', '-svg', src, dst], check=True)
            if os.path.getsize(dst) > 800_000:
                # very dense plots: a PNG is far lighter than the SVG
                os.remove(dst)
                subprocess.run(['pdftocairo', '-png', '-r', '200', '-singlefile', src,
                                os.path.join(OUT, 'figures', f)], check=True)
                dst = os.path.join(OUT, 'figures', f + '.png')
        else:
            dst = os.path.join(OUT, 'figures', f + ('.jpg' if ext in ('.jpg', '.jpeg') else ext))
            try:
                from PIL import Image
                im = Image.open(src)
                if im.width > 1600:
                    im.thumbnail((1600, 1600))
                if dst.endswith('.jpg'):
                    im.convert('RGB').save(dst, quality=85)
                else:
                    im.save(dst, optimize=True)
            except ImportError:
                import shutil
                shutil.copy(src, dst)
        FIGOUT[key] = 'figures/' + os.path.basename(dst)


convert_figures()


# ------------------------------------------------------------ 9. helpers
def tex_inline_to_html(s):
    r = subprocess.run(['pandoc', '-f', 'latex', '-t', 'html', '--mathjax', '--wrap=none'],
                       input=s, capture_output=True, text=True)
    out = r.stdout.strip()
    if out.startswith('<p>') and out.endswith('</p>') and out.count('<p>') == 1:
        out = out[3:-4]
    return out


build_bib(all_keys)


def alt_text(s):
    s = re.sub(r'(\{\})?ZZ(PAGE)?REF(\d+)ZZ',
               lambda m: (labels.get(REFS[int(m.group(3))]) or XREF.get(REFS[int(m.group(3))]) or {'num': '?'})['num'], s)
    s = s.replace('~', ' ')
    s = s.replace('\\%', '%').replace('\\$', '$').replace("''", '"').replace('``', '"')
    s = re.sub(r'\\[A-Za-z]+', '', s).replace('{', '').replace('}', '')
    return re.sub(r'\s+', ' ', s).strip()


def width_style(w):
    if not w:
        return 'max-width:100%'
    m = re.match(r'([\d.]+)\\textwidth', w)
    if m:
        return 'width:%g%%' % (float(m.group(1)) * 100)
    m = re.match(r'([\d.]+)mm', w)
    if m:
        return 'width:%dpx;max-width:100%%' % round(float(m.group(1)) * 3.78)
    return 'max-width:100%'


def _target(lab, cur_page):
    if lab in labels:
        info = labels[lab]
        href = ('' if info['page'] == cur_page else PAGE_FILES[info['page']]) + '#' + html_id(lab)
        return info, href
    if lab in XREF:
        return XREF[lab], XREF[lab]['href'] + '#' + html_id(lab)
    if lab in CHAPTERS:
        c = CHAPTERS[lab]
        if not c.get('folder'):  # appendix tables etc. that are not converted: number only
            return {'num': c['num'], 'kind': 'Appendix', 'sub': None}, None
        return {'num': c['num'], 'kind': 'Chapter', 'sub': None}, '../../%s/HTML/index.html' % c['folder']
    return None, None


def ref_html(i, cur_page):
    lab = REFS[i]
    info, href = _target(lab, cur_page)
    if info is None:
        warn('undefined reference %s' % lab)
        return '<span class="xref-missing">??</span>'
    if href is None:
        return info['num']
    return '<a class="xref" href="%s">%s</a>' % (href, info['num'])


def pageref_html(i, cur_page):
    lab = REFS[i]
    info, href = _target(lab, cur_page)
    if info is None:
        warn('undefined reference %s' % lab)
        return '<span class="xref-missing">??</span>'
    kind = info.get('kind') or ''
    word = kind if kind in ('Figure', 'Section', 'Exercise', 'Example', 'Guided Practice') else 'Section'
    return '<a class="xref" href="%s">%s %s</a>' % (href, word, info['num'])


def subref_html(i, cur_page):
    lab = SUBREFS[i]
    info, href = _target(lab, cur_page)
    if info is None or not info.get('sub'):
        warn('bad subref %s' % lab)
        return '(?)'
    return '<a class="xref" href="%s">(%s)</a>' % (href, info['sub'])


def img_html(i):
    im = IMAGES[i]
    src = FIGOUT.get((im['dir'], im['file']))
    if src is None:
        warn('no converted figure for %s/%s' % (im['dir'], im['file']))
        src = 'figures/MISSING-' + im['file']
    return '<img class="oi-figure" src="%s" alt="%s" style="%s">' % (
        src, html.escape(alt_text(im['alt']), quote=True), width_style(im['width']))


def run_pandoc(tex):
    r = subprocess.run(['pandoc', '-f', 'latex', '-t', 'html5', '--mathjax', '--wrap=none',
                        '--shift-heading-level-by=1'],
                       input=tex, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    for line in r.stderr.strip().splitlines():
        warn('pandoc: ' + line)
    return r.stdout


def postprocess(htmltext, cur_page):
    h = htmltext
    h = re.sub(r'ZZREF(\d+)ZZ', lambda m: ref_html(int(m.group(1)), cur_page), h)
    h = re.sub(r'ZZPAGEREF(\d+)ZZ', lambda m: pageref_html(int(m.group(1)), cur_page), h)
    h = re.sub(r'ZZSUBREF(\d+)ZZ', lambda m: subref_html(int(m.group(1)), cur_page), h)
    h = re.sub(r'ZZIMG(\d+)ZZ', lambda m: img_html(int(m.group(1))), h)
    h = re.sub(r'ZZANC(\d+)ZZ',
               lambda m: '<span class="anchor" id="%s"></span>' % html_id(ANCHORS[int(m.group(1))]), h)
    h = re.sub(r'ZZCITE(\d+)ZZ', lambda m: BIB.get(CITES[int(m.group(1))], ''), h)
    h = re.sub(r'ZZFIGNUM([\d.]+)ZZ\s*', r'<span class="fig-num">Figure \1.</span> ', h)
    h = re.sub(r'ZZSECNUM([\d.]+)ZZ\s*', r'<span class="sec-num">\1</span> ', h)
    h = h.replace('ZZEXHEADZZ', '')
    soup = BeautifulSoup(h, 'html.parser')

    def take_meta(div):
        p = div.find('p')
        mm = re.search(r'ZZMETA(\d+)ZZ', p.get_text()) if p else None
        if not mm:
            return None, None
        md = META[int(mm.group(1))]
        for s in p.find_all(string=re.compile('ZZMETA')):
            s.replace_with(NavigableString(re.sub(r'ZZMETA\d+ZZ\s*', '', str(s))))
        return md, p

    for div in soup.select('div.oigp'):
        md, p = take_meta(div)
        if p and not p.get_text(strip=True):
            p.decompose()
        div['class'] = ['box', 'guided-practice']
        div['data-number'] = md['num']
        t = soup.new_tag('p', attrs={'class': 'box-title'})
        t.string = 'Guided Practice %s' % md['num']
        div.insert(0, t)
    for div in soup.select('div.oigpanswer'):
        det = soup.new_tag('details', attrs={'class': 'answer'})
        sm = soup.new_tag('summary')
        sm.string = 'Show answer'
        det.append(sm)
        for c in list(div.contents):
            det.append(c.extract())
        div.replace_with(det)
    for div in soup.select('div.oiexample'):
        md, p = take_meta(div)
        if p and not p.get_text(strip=True):
            p.decompose()
        div['class'] = ['box', 'example']
        div['data-number'] = md['num']
        ans = div.find('div', class_='oiexanswer')
        prompt = soup.new_tag('div', attrs={'class': 'prompt'})
        for c in list(div.contents):
            if c is ans:
                break
            prompt.append(c.extract())
        t = soup.new_tag('p', attrs={'class': 'box-title'})
        t.string = 'Example %s' % md['num']
        div.insert(0, prompt)
        div.insert(0, t)
        if ans:
            ans['class'] = ['solution']
    for div in soup.select('div.oionebox'):
        md, p = take_meta(div)
        div['class'] = ['box', 'onebox']
        if p:
            p['class'] = ['box-title']
            st = p.find('strong')
            if st:
                st.unwrap()
    for div in soup.select('div.oieoce'):
        md, p = take_meta(div)
        if p is not None and not p.get_text(strip=True) and not p.find('img'):
            nxt = p.find_next_sibling('p')
            p.decompose()
            p = nxt
        div['class'] = ['eoce']
        div['data-number'] = md['num']
        if md.get('label'):
            div['data-label'] = md['label']
        num = soup.new_tag('span', attrs={'class': 'eoce-num'})
        num.string = md['num']
        if p:
            st = p.find('strong')
            if st:
                st['class'] = ['eoce-title']
            p.insert(0, ' ')
            p.insert(0, num)
        if md.get('cites'):
            src = soup.new_tag('p', attrs={'class': 'source'})
            src.append(BeautifulSoup('<span class="source-label">Source:</span> ' +
                                     ' '.join(BIB.get(k, k) for k in md['cites']), 'html.parser'))
            sol = div.find('div', class_='oieocesol')
            if sol:
                sol.insert_before(src)
            else:
                div.append(src)
        sol = div.find('div', class_='oieocesol')
        if sol:
            det = soup.new_tag('details', attrs={'class': 'solution'})
            sm = soup.new_tag('summary')
            sm.string = 'Show solution'
            det.append(sm)
            for c in list(sol.contents):
                det.append(c.extract())
            sol.replace_with(det)
            div['data-has-solution'] = 'true'
        else:
            div['data-has-solution'] = 'false'

    # anchors: give the id to the enclosing numbered object when possible
    for sp in soup.select('span.anchor'):
        holder = sp.find_parent(['figure', 'div', 'li'])
        if holder is not None and holder.name in ('figure', 'div') and \
                any(c in (holder.get('class') or []) for c in ('box', 'eoce')) or \
                (holder is not None and holder.name == 'figure'):
            if not holder.get('id'):
                holder['id'] = sp['id']
                sp.decompose()
                continue
        par = sp.parent
        if par.name == 'p' and not par.get_text(strip=True):
            prev = par.find_previous_sibling()
            if prev is not None and re.match(r'h\d', prev.name):
                for s2 in par.select('span.anchor'):
                    prev.insert(0, s2.extract())
                par.decompose()
    for hd in soup.find_all(re.compile(r'^h\d$')):
        m2 = re.match(r'zzsecnum([\d.]+)zz', hd.get('id', ''))
        if m2:
            hd['id'] = 'section-' + m2.group(1)
        elif hd.get('id', '').startswith('zzexheadzz'):
            hd['id'] = 'exercises'
        if 'unnumbered' in (hd.get('class') or []):
            del hd['class']
    for d in soup.select('div.oisubfig'):
        d['class'] = ['subfig']
        im = d.find('img')
        if im is not None:
            st = im.get('style', '')
            m3 = re.search(r'width:([\d.]+%)', st)
            if m3:
                d['style'] = 'width:%s' % m3.group(1)
                im['style'] = 'width:100%'
        ps = d.find_all('p')
        if ps:
            ps[-1]['class'] = ['subfig-label']
    # captions with a typed separator line ("-----") before a photo credit
    for fc in soup.find_all('figcaption'):
        for t in fc.find_all(string=re.compile(r'[—–-]{5,}')):
            nxt = t.next_sibling
            t.replace_with(NavigableString(re.sub(r'\s*[—–-]{5,}\s*', ' ', str(t))))
            if getattr(nxt, 'name', None) == 'br':
                nxt.decompose()
    for ol in soup.find_all('ol'):
        t = ol.get('type')
        if t == 'a':
            ol['class'] = ['parts']
        elif t == 'i':
            ol['class'] = ['subparts']
    for d in soup.select('div.center'):
        d['class'] = ['center']
    for tb in soup.find_all('table'):
        # spacer rows from "\\vspace{..} \\\\" in the source come through empty
        for tr in tb.find_all('tr'):
            if not tr.get_text(strip=True) and not tr.find(['img', 'span']):
                tr.decompose()
        tb['class'] = (tb.get('class') or []) + ['oi-table']
        wrap = soup.new_tag('div', attrs={'class': 'table-scroll'})
        tb.wrap(wrap)
    # empty paragraphs left behind
    for p in soup.find_all('p'):
        if not p.get_text(strip=True) and not p.find(['img', 'span', 'a']):
            p.decompose()
    leftovers = re.findall(r'ZZ[A-Z]+\d*ZZ', str(soup))
    if leftovers:
        warn('unreplaced tokens on page %d: %s' % (cur_page, sorted(set(leftovers))))
    return str(soup)


# ------------------------------------------------------------ 10. template
CSS_FILE = 'style.css'
FOOTER = ('<p>Adapted from <em>OpenIntro Statistics</em>, Fourth Edition, by David Diez, '
          'Mine &Ccedil;etinkaya-Rundel, and Christopher Barr '
          '(<a href="https://www.openintro.org/book/os/">openintro.org/book/os</a>). '
          'This derivative is not affiliated with or endorsed by OpenIntro. '
          'Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>.</p>')


def nav(idx):
    prev_ = '<a href="%s">&larr; Previous</a>' % PAGE_FILES[idx - 1] if idx > 0 else '<span></span>'
    next_ = '<a href="%s">Next &rarr;</a>' % PAGE_FILES[idx + 1] if idx + 1 < len(PAGE_FILES) else '<span></span>'
    # the book-wide contents page sits at the repository root: <repo>/<chapter>/HTML/../../index.html
    return ('<nav class="pager">%s<span class="pager-mid"><a href="index.html">Chapter %d contents</a>'
            '<a href="../../index.html">Book contents</a></span>%s</nav>'
            % (prev_, CHNUM, next_))


def page_html(idx, title, heading, body):
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{css}">
<script>
window.MathJax = {{ loader: {{ load: ['[tex]/textmacros'] }}, tex: {{ packages: {{ '[+]': ['textmacros'] }}, inlineMath: [['\\\\(', '\\\\)']], displayMath: [['\\\\[', '\\\\]']] }} }};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
</head>
<body>
<header class="site"><span class="chapter-label">Chapter {ch}: {chtitle}</span></header>
{nav}
<main>
<h1>{heading}</h1>
{body}
</main>
{nav}
<footer>{footer}</footer>
</body>
</html>
""".format(title=html.escape(title), css=CSS_FILE, ch=CHNUM, chtitle=html.escape(CHAPTER_TITLE),
           nav=nav(idx), heading=heading, body=body, footer=FOOTER)


os.makedirs(OUT, exist_ok=True)

# index page
intro_html = postprocess(run_pandoc(intro_tex), 0)
toc = ['<ol class="toc">']
for p in pages:
    if p['num'] == 'review':
        toc.append('<li><a href="%s.html">Chapter %d exercises</a></li>' % (p['slug'], CHNUM))
    else:
        toc.append('<li><a href="%s.html"><span class="sec-num">%s</span> %s</a></li>' % (
            p['slug'], p['num'], tex_inline_to_html(p['title'])))
toc.append('</ol>')
with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(page_html(0, 'Chapter %d: %s' % (CHNUM, CHAPTER_TITLE),
                      '<span class="sec-num">Chapter %d</span> %s' % (CHNUM, html.escape(CHAPTER_TITLE)),
                      '<div class="chapter-intro">%s</div>\n<h2>Sections</h2>\n%s' % (intro_html, '\n'.join(toc))))

for idx, p in enumerate(pages, start=1):
    body = postprocess(run_pandoc(p['tex']), idx)
    if p['num'] == 'review':
        heading = 'Chapter %d exercises' % CHNUM
        title = heading
    else:
        th = tex_inline_to_html(p['title'])
        heading = '<span class="sec-num">%s</span> %s' % (p['num'], th)
        title = '%s %s' % (p['num'], re.sub(r'\\[()]', '', BeautifulSoup(th, 'html.parser').get_text()))
    with open(os.path.join(OUT, p['slug'] + '.html'), 'w', encoding='utf-8') as f:
        f.write(page_html(idx, title, heading, body))

with open(os.path.join(OUT, '.labels.json'), 'w') as f:
    json.dump({k: {'num': v['num'], 'kind': v.get('kind'), 'sub': v.get('sub'),
                   'file': PAGE_FILES[v['page']]} for k, v in labels.items()}, f, indent=0)

summary = {'pages': PAGE_FILES, 'counts': counts, 'solutions': len(solutions),
           'figures': len(FIGOUT), 'warnings': WARN}
with open(os.path.join(OUT, '.build-report.json'), 'w') as f:
    json.dump(summary, f, indent=1)
print(json.dumps(summary, indent=1))
