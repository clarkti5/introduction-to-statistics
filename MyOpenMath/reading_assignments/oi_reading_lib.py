import os, re
def _esc(x):
    # a literal dollar amount inside a Common Control string must not look like a variable
    return re.sub(r'\$(?=\d)', '&#36;', x)
ROOT = os.path.expanduser("~/mnt/openintro-statistics-master/MyOpenMath")
RA = os.path.join(ROOT, "reading_assignments")
BAR = "=" * 69
SRC = "Adapted from OpenIntro Statistics, 4th edition (CC BY-SA 3.0)."

def sel(i, arr, ans):
    return f'$questions[{i}] = {arr}\n$displayformat[{i}] = "select"\n$noshuffle[{i}] = "all"\n$answer[{i}] = {ans}\n'
def mc(i, choices, ans, shuffle=True):
    s = f'$questions[{i}] = array(' + ",".join('"%s"' % _esc(c) for c in choices) + f')\n$answer[{i}] = {ans}\n'
    return s + ("" if shuffle else f'$noshuffle[{i}] = "all"\n')
def num(i, val, tol, show=None):
    s = f'$answer[{i}] = {val}\n$abstolerance[{i}] = {tol}\n'
    return s + (f'$showanswer[{i}] = "{_esc(show)}"\n' if show else "")
def exact(i, val):
    return f'$answer[{i}] = {val}\n'

BANNER = {
 "Example": ('#eef4fa','#2a5d8f','Worked example: try it before reading on. You get three tries; then the book&rsquo;s worked solution is shown.'),
 "Reading Check": ('#eef6ee','#3a7d44','Reading check: questions on the section text. You get three tries; then the answer is shown.'),
 "Guided Practice": ('#f6f1e7','#b07d2e','Guided Practice: you get three tries; then the book&rsquo;s answer is shown.'),
}
def write(sec, fname, title, kind, about, anstypes, control, qtext, sol, images=()):
    out = os.path.join(RA, f"section_{sec}"); os.makedirs(out, exist_ok=True)
    label = re.match(r"(?:example|reading_check|guided_practice)_([\d.]+[a-z]?)", fname).group(1)
    if images:
        img = "\n".join(f'Under "Image files", upload {f} (it is in this folder),\n   set its variable name to:   {v}\n   and its description to:\n   {d}' for f, v, d in images)
    else:
        img = "No image files are needed for this question."
    t = f"MyOpenMath question: Reading {sec}, {title}\n{SRC[:-1]}\n{BAR}\n\n"
    t += ("HOW TO ADD THIS QUESTION\n1. In the question editor, set \"Question type\" to Multipart.\n"
          "2. Paste each section below into the matching box in the editor:\n   COMMON CONTROL, QUESTION TEXT, DETAILED SOLUTION.\n"
          "   (Paste QUESTION TEXT with the rich-text editor toggled OFF, so the\n   HTML is kept as written.)\n"
          f"3. {img}\n4. License: Creative Commons BY-SA (the textbook is CC BY-SA 3.0).\n"
          "5. In the Detailed solution options, show it with the answer key.\n"
          "6. In the assessment, set this question to 3 tries (see 00_assignment_setup.txt).\n")
    t += "\nABOUT THE QUESTION\n" + about.rstrip() + "\n- Uses the book's numbers (no randomization), so it matches the reading.\n\n\n"
    t += f"{BAR}\nCOMMON CONTROL\n{BAR}\n// Reading {sec}: {title} (OpenIntro Statistics 4e)\n$anstypes = \"{anstypes}\"\n\nloadlibrary(\"stats\")\n{control.rstrip()}\n\n"
    bg, bd, msg = BANNER[kind]
    if kind in ("Example", "Guided Practice"):
        src = f"{kind} {label}, OpenIntro Statistics Section {sec}. {SRC}"
    else:
        src = f"Reading check written for OpenIntro Statistics Section {sec}, using the section&rsquo;s text and numbers. {SRC}"
    t += (f"{BAR}\nQUESTION TEXT\n{BAR}\n"
          f'<p style="background:{bg}; border-left:4px solid {bd}; padding:0.4em 0.8em;"><em>{msg}</em></p>\n\n'
          + qtext.strip() + f"\n\n<p><small>{src}</small></p>\n\n")
    t += f"{BAR}\nDETAILED SOLUTION\n{BAR}\n" + sol.strip() + "\n"
    open(os.path.join(out, fname), "w").write(t)

def setup(sec, title, html, items, note="", software=True):
    out = os.path.join(RA, f"section_{sec}")
    t = f"MyOpenMath Reading Assignment: Section {sec}, {title}\n{SRC[:-1]}\n{BAR}\n\nQUESTION ORDER (book order)\n"
    for i, (lab, desc) in enumerate(items, 1):
        t += f"{i:3d}. {lab:<22s}{desc}\n"
    t += ("\n" + note.strip() + "\n" if note else "")
    t += ("\nASSESSMENT SETTINGS\n- 3 tries per question; show the answer (with the Detailed Solution)\n"
          "  after the last try. Adjust point values so Examples stay \"credit\n  for trying.\"\n"
          "- No randomization: every question uses the book's numbers.\n"
          "- Reading Checks are not from the book; they were written for this\n  assignment from the section's own text and numbers.\n\n"
          f"INTRO TEXT BLOCK (add as a text segment before question 1; replace\nSECTION_URL with wherever the Section {sec} HTML page is hosted; locally it\nis {html})\n{'-'*69}\n"
          f'<p><strong>Reading {sec}: {title}.</strong> Open the section here and read along: <a href="SECTION_URL" target="_blank">OpenIntro Statistics, Section {sec}</a>.</p>\n'
          "<p>The questions follow the section in order. <em>Examples</em> are worked examples: try each one before reading the book's solution. <em>Guided Practices</em> check your understanding, and <em>Reading Checks</em> ask about the section's text. You get three tries on each question, and then the solution or answer is shown.</p>\n"
          + ("<p>Use software (such as GeoGebra's probability calculator) for probabilities.</p>\n" if software else "") + "-"*69 + "\n")
    open(os.path.join(out, "00_assignment_setup.txt"), "w").write(t)

