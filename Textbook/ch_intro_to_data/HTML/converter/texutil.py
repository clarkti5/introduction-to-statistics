"""Small LaTeX-source utilities: comment stripping, brace matching,
macro and environment substitution that respect nesting."""
import re


def strip_comments(s):
    """Remove TeX comments with TeX semantics: a line that is only a comment
    disappears entirely (no paragraph break), and `%` at the end of text eats
    the newline so the next line joins this one."""
    out = []
    join_next = False
    for line in s.split('\n'):
        if join_next:
            line = line.lstrip()
        m = re.search(r'(?<!\\)%', line)
        if m:
            before = line[:m.start()]
            if re.search(r'\\[A-Za-z]+$', before):
                before += ' '  # the comment ended a control word
            if before.strip() == '':
                # pure comment line: drop it, keep any pending join
                continue
            if join_next and out:
                out[-1] += before
            else:
                out.append(before)
            join_next = True
            continue
        if join_next and out:
            out[-1] += line
        else:
            out.append(line)
        join_next = False
    return '\n'.join(out)


def match_brace(s, i):
    """s[i] == '{'; return index just past the matching '}'."""
    depth = 0
    j = i
    n = len(s)
    while j < n:
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    raise ValueError('Unbalanced brace starting at %d: %r' % (i, s[i:i + 80]))


def match_bracket(s, i):
    """s[i] == '['; return index just past the matching ']' (braces skipped)."""
    j = i + 1
    n = len(s)
    while j < n:
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            j = match_brace(s, j)
            continue
        if c == ']':
            return j + 1
        j += 1
    raise ValueError('Unbalanced bracket at %d' % i)


def _skip_ws(s, k):
    while k < len(s) and s[k] in ' \t\n':
        k += 1
    return k


def parse_args(s, i, spec):
    """Parse arguments starting at s[i] according to spec, a string of
    'o' (optional [..]) and 'm' (mandatory {..}) letters.
    Returns (list_of_args, end_index). Missing optionals are None."""
    args = []
    j = i
    for kind in spec:
        k = _skip_ws(s, j) if kind == 'm' else j
        if kind == 'o':
            # allow whitespace (but not a blank line) before an optional arg
            k2 = k
            while k2 < len(s) and s[k2] in ' \t':
                k2 += 1
            if k2 < len(s) and s[k2] == '\n':
                k2 += 1
                while k2 < len(s) and s[k2] in ' \t':
                    k2 += 1
            if k2 < len(s) and s[k2] == '[':
                e = match_bracket(s, k2)
                args.append(s[k2 + 1:e - 1])
                j = e
            else:
                args.append(None)
            continue
        if k < len(s) and s[k] == '{':
            e = match_brace(s, k)
            args.append(s[k + 1:e - 1])
            j = e
        elif k < len(s) and s[k] == '\\':
            m = re.match(r'\\[A-Za-z]+|\\.', s[k:])
            args.append(m.group())
            j = k + len(m.group())
        else:
            args.append(s[k] if k < len(s) else '')
            j = k + 1
    return args, j


def sub_macros(s, table):
    """Replace macros in document order. table maps name -> (spec, fn), where
    fn(args) returns replacement text. Arguments are processed recursively
    before fn sees them, so nested macros are handled."""
    names = sorted(table, key=len, reverse=True)
    pat = re.compile(r'\\(' + '|'.join(re.escape(n) for n in names) + r')(?![A-Za-z])')
    out = []
    pos = 0
    while True:
        m = pat.search(s, pos)
        if not m:
            out.append(s[pos:])
            break
        out.append(s[pos:m.start()])
        name = m.group(1)
        spec, fn = table[name]
        args, end = parse_args(s, m.end(), spec)
        args = [None if a is None else sub_macros(a, table) for a in args]
        out.append(fn(*args))
        pos = end
    return ''.join(out)


def sub_envs(s, table):
    """Replace environments in document order. table maps env name ->
    (spec, fn) where spec describes arguments after \\begin{name} and
    fn(body, *args) returns replacement text. Handles nesting of the same
    environment; bodies are processed recursively."""
    names = sorted(table, key=len, reverse=True)
    begin_pat = re.compile(r'\\begin\{(' + '|'.join(re.escape(n) for n in names) + r')\}')
    out = []
    pos = 0
    while True:
        m = begin_pat.search(s, pos)
        if not m:
            out.append(s[pos:])
            break
        out.append(s[pos:m.start()])
        name = m.group(1)
        spec, fn = table[name]
        args, body_start = parse_args(s, m.end(), spec)
        # find matching \end{name}
        tok = re.compile(r'\\(begin|end)\{' + re.escape(name) + r'\}')
        depth = 1
        k = body_start
        while True:
            t = tok.search(s, k)
            if not t:
                raise ValueError('No \\end{%s} for env at %d' % (name, m.start()))
            depth += 1 if t.group(1) == 'begin' else -1
            k = t.end()
            if depth == 0:
                break
        body = s[body_start:t.start()]
        body = sub_envs(body, table)
        out.append(fn(body, *args))
        pos = t.end()
    return ''.join(out)
