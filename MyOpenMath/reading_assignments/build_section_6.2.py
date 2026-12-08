import os, re, sys
ROOT = os.path.expanduser("~/mnt/openintro-statistics-master/MyOpenMath")
OUT = os.path.join(ROOT, "reading_assignments", "section_6.2")
os.makedirs(OUT, exist_ok=True)

# reuse the shaded normal-curve block from Exercise 6.24
src = open(os.path.join(ROOT, "questions", "exercise_6.24_sleep_deprivation_ca_vs_or_part_ii.txt")).read()
m = re.search(r"(\$scurve = 'initPicture.*?\$scurve = showasciisvg\([^\n]*\))", src, re.S)
CURVE = m.group(1)

SRC_NOTE = "Adapted from OpenIntro Statistics, 4th edition (CC BY-SA 3.0)."
SY = '$sy = array("p₁ − p₂","p̂₁ − p̂₂","μ₁ − μ₂","x̄₁ − x̄₂")'
RELS = '$rels = array("=","≠")'

def sel(i, arr, ans, shuffle=False):
    s = f'$questions[{i}] = {arr}\n$displayformat[{i}] = "select"\n'
    if not shuffle: s += f'$noshuffle[{i}] = "all"\n'
    return s + f'$answer[{i}] = {ans}\n'
def mc(i, choices, ans, shuffle=True):
    arr = "array(" + ",".join('"%s"' % c for c in choices) + ")"
    s = f'$questions[{i}] = {arr}\n$answer[{i}] = {ans}\n'
    if not shuffle: s += f'$noshuffle[{i}] = "all"\n'
    return s
def num(i, val, tol, show=None):
    s = f'$answer[{i}] = {val}\n$abstolerance[{i}] = {tol}\n'
    if show: s += f'$showanswer[{i}] = "{show}"\n'
    return s

def banner(kind, tries):
    if kind == "Example":
        return ('<p style="background:#eef4fa; border-left:4px solid #2a5d8f; padding:0.4em 0.8em;"><em>Worked example: '
                'try it before reading on. You get three tries; then the book&rsquo;s worked solution is shown.</em></p>\n\n')
    return ('<p style="background:#f6f1e7; border-left:4px solid #b07d2e; padding:0.4em 0.8em;"><em>Guided Practice: '
            'you get three tries; then the book&rsquo;s answer is shown.</em></p>\n\n')

HOWTO = """HOW TO ADD THIS QUESTION
1. In the question editor, set "Question type" to Multipart.
2. Paste each section below into the matching box in the editor:
   COMMON CONTROL, QUESTION TEXT, DETAILED SOLUTION.
   (Paste QUESTION TEXT with the rich-text editor toggled OFF, so the
   HTML is kept as written.)
3. {img}
4. License: Creative Commons BY-SA (the textbook is CC BY-SA 3.0).
5. In the Detailed solution options, show it with the answer key.
6. In the assessment, set this question to {tries} {trieword} (see 00_assignment_setup.txt).
"""
BAR = "=" * 69
def write(fname, title, kind, about, anstypes, control, qtext, sol, img="No image files are needed for this question."):
    tries = 3
    label = re.match(r"(?:example|guided_practice)_([\d.]+)", fname).group(1)
    txt = f"MyOpenMath question: Reading 6.2, {title}\n{SRC_NOTE[:-1].replace('Adapted from','Adapted from')}\n{BAR}\n\n"
    txt += HOWTO.format(img=img, tries=tries, trieword="try" if tries == 1 else "tries")
    txt += "\nABOUT THE QUESTION\n" + about.rstrip() + "\n- Uses the book's numbers (no randomization), so it matches the reading.\n\n\n"
    txt += f"{BAR}\nCOMMON CONTROL\n{BAR}\n// Reading 6.2: {title} (OpenIntro Statistics 4e)\n$anstypes = \"{anstypes}\"\n\nloadlibrary(\"stats\")\n" + control.rstrip() + "\n\n"
    txt += f"{BAR}\nQUESTION TEXT\n{BAR}\n" + banner(kind, tries) + qtext.strip() + \
           f"\n\n<p><small>{kind} {label}, OpenIntro Statistics Section 6.2. {SRC_NOTE}</small></p>\n\n"
    txt += f"{BAR}\nDETAILED SOLUTION\n{BAR}\n" + sol.strip() + "\n"
    open(os.path.join(OUT, fname), "w").write(txt)

CPR_TABLE = """<table style="border-collapse:collapse; margin:0.5em auto;">
<tr><th></th><th style="padding:0.2em 0.8em;">Survived</th><th style="padding:0.2em 0.8em;">Died</th><th style="padding:0.2em 0.8em;">Total</th></tr>
<tr><td>Control</td><td style="text-align:center;">11</td><td style="text-align:center;">39</td><td style="text-align:center;">50</td></tr>
<tr><td>Treatment</td><td style="text-align:center;">14</td><td style="text-align:center;">26</td><td style="text-align:center;">40</td></tr>
<tr><td>Total</td><td style="text-align:center;">25</td><td style="text-align:center;">65</td><td style="text-align:center;">90</td></tr>
</table>"""
CPR_INTRO = ("<p>We consider an experiment for patients who underwent cardiopulmonary resuscitation (CPR) for a heart attack and were subsequently admitted to a hospital. "
             "These patients were randomly divided into a treatment group, where they received a blood thinner, or the control group, where they did not receive a blood thinner. "
             "The outcome variable of interest was whether the patients survived for at least 24 hours.</p>\n" + CPR_TABLE)
MAMMO_TABLE = """<table style="border-collapse:collapse; margin:0.5em auto;">
<tr><th></th><th colspan="2" style="padding:0.2em 0.8em;">Death from breast cancer?</th></tr>
<tr><th></th><th style="padding:0.2em 0.8em;">Yes</th><th style="padding:0.2em 0.8em;">No</th></tr>
<tr><td>Mammogram</td><td style="text-align:center;">500</td><td style="text-align:center;">44,425</td></tr>
<tr><td>Control</td><td style="text-align:center;">505</td><td style="text-align:center;">44,405</td></tr>
</table>"""
MAMMO_INTRO = ("<p>A 30-year study was conducted with nearly 90,000 female participants. During a 5-year screening period, each woman was randomized to one of two groups: "
               "in the first group, women received regular mammograms to screen for breast cancer, and in the second group, women received regular non-mammogram breast cancer exams. "
               "No intervention was made during the following 25 years of the study, and we consider death resulting from breast cancer over the full 30-year period.</p>\n" + MAMMO_TABLE)
DEC = 'array("Reject H₀","Do not reject H₀")'

# ---------------- Example 6.11 ----------------
write("example_6.11_cpr_check_conditions.txt", "Example 6.11, CPR study: checking conditions", "Example",
"""- Four parts, equally weighted (the book's Check step): independence
  (multiple choice), the smallest of the four counts, whether the
  success-failure condition holds, and whether a normal model is
  reasonable.""",
"choices,number,choices,choices",
mc(0, ["The patients were randomly assigned to the two groups, so the observations are independent.",
       "Each group has at least 30 patients, so the observations are independent.",
       "Survival is a categorical variable, so the observations are independent.",
       "The two groups have different sizes, so the observations are not independent."], 0)
+ "$answer[1] = 11\n"
+ sel(2, 'array("Yes, all four counts are at least 10","No, at least one count is less than 10")', 0)
+ sel(3, 'array("Yes, the difference in sample proportions can be modeled with a normal distribution","No, a normal model is not reasonable for these data")', 0),
CPR_INTRO + """
<p>Check whether we can model the difference in sample proportions using the normal distribution.</p>

<p>Is the independence condition met?<br/>[AB0]</p>

<p>Smallest of the four counts (survived and died in each group): [AB1]</p>

<p>Is the success-failure condition met? [AB2]</p>

<p>Can we use a normal model? [AB3]</p>""",
"""<p>We first check for independence: since this is a randomized experiment, this condition is satisfied.</p>
<p>Next, we check the success-failure condition for each group. We have at least 10 successes and 10 failures in each experiment arm (11, 14, 39, 26; the smallest is 11), so this condition is also satisfied.</p>
<p>With both conditions satisfied, the difference in sample proportions can be reasonably modeled using a normal distribution for these data.</p>""")

# ---------------- Example 6.12 ----------------
ctl = SY + "\n" + sel(0, "$sy", 1) + """$p1 = 14/40
$p2 = 11/50
$diff = $p1 - $p2
$se = sqrt($p1*(1-$p1)/40 + $p2*(1-$p2)/50)
$zs = invnormalcdf(0.95,8)
$lo = $diff - $zs*$se
$hi = $diff + $zs*$se
$dse = prettyreal($se,4,"")
$dzs = prettyreal($zs,4,"")
$dlo = prettyreal($lo,4,"")
$dhi = prettyreal($hi,4,"")
""" + num(1, "$diff", 0.0001, "`0.35 - 0.22 = 0.13`") + num(2, "$se", 0.0001, "$dse") + num(3, "$zs", 0.01, "$dzs") \
 + num(4, "$lo", 0.0015, "$dlo") + num(5, "$hi", 0.0015, "$dhi") + "$answer[6] = 90\n" \
 + sel(7, 'array("the difference in 24-hour survival rates (blood thinner minus no blood thinner) for all patients like those in the study","the difference in survival rates for the 90 patients in this study","the difference in sample proportions in a new study of the same size")', 0) \
 + num(8, "$lo", 0.0015, "$dlo") + num(9, "$hi", 0.0015, "$dhi") \
 + mc(10, ["Because 0 is in the interval, we do not have enough information to say whether blood thinners help or harm these patients.",
           "Because the point estimate is positive, blood thinners improve survival for these patients.",
           "Because 0 is in the interval, the data show that blood thinners have no effect on survival.",
           "Because most of the interval is above 0, there is strong evidence that blood thinners improve survival."], 0)
write("example_6.12_cpr_90_confidence_interval.txt", "Example 6.12, CPR study: 90% confidence interval", "Example",
"""- Eleven parts, equally weighted: the point estimate (symbol drop-down,
  then its value), the standard error, z*, the bounds, the
  fill-in-the-blank interpretation ("We are __% confident that
  [drop-down] is between __ and __"), and what the interval says about
  blood thinners (multiple choice).
- Group 1 = treatment (blood thinner), group 2 = control, matching the
  book's p_t - p_c.
- SE within 0.0001, z* within 0.01, bounds within 0.0015 (slightly wider
  than usual: the book rounds SE to 0.095 and gets (-0.026, 0.286); the
  key, with software values, is (-0.0271, 0.2871)).""",
"choices,number,number,number,number,number,number,choices,number,number,choices",
ctl,
CPR_INTRO + """
<p>Create and interpret a 90% confidence interval for the difference in survival rates in the CPR study. Let group 1 be the treatment group and group 2 be the control group. Round to four decimal places.</p>

<p>Point estimate: [AB0] = [AB1]</p>

<p>Standard error: `SE` = [AB2]</p>

<p>Critical value: `z^**` = [AB3]</p>

<p>Confidence interval: ( [AB4] , [AB5] )</p>

<p>Interpretation: We are [AB6]% confident that [AB7] is between [AB8] and [AB9].</p>

<p>What does the interval tell us about blood thinners?<br/>[AB10]</p>""",
"""<p>We use `p_1` for the survival rate in the treatment group and `p_2` for the control group: `hat(p)_1 - hat(p)_2 = 14/40 - 11/50 = 0.35 - 0.22 = 0.13`.</p>
<p>As with the one-sample proportion case, we use the sample estimates of each proportion in the standard error formula in the confidence interval context:</p>
<p>`SE ~~ sqrt((0.35(1 - 0.35))/40 + (0.22(1 - 0.22))/50) ~~ $dse`</p>
<p>For a 90% confidence interval, we use `z^** = $dzs`:</p>
<p>`0.13 +- $dzs xx $dse -> ($dlo, $dhi)`</p>
<p>We are 90% confident that blood thinners change the 24-hour survival rate by somewhere between $dlo and $dhi (about &minus;2.7 to +28.7 percentage points) for patients who are like those in the study. Because 0 is contained in the interval, we do not have enough information to say whether blood thinners help or harm heart attack patients who have been admitted after they have undergone CPR.</p>""")

# ---------------- Guided Practice 6.13 ----------------
ctl = SY + "\n" + sel(0, "$sy", 1) + """$n1 = 12933
$n2 = 12938
$p1 = 145/$n1
$p2 = 200/$n2
$diff = $p1 - $p2
$se = sqrt($p1*(1-$p1)/$n1 + $p2*(1-$p2)/$n2)
$zs = invnormalcdf(0.975,8)
$lo = $diff - $zs*$se
$hi = $diff + $zs*$se
$dp1 = prettyreal($p1,5,"")
$dp2 = prettyreal($p2,5,"")
$ddiff = prettyreal($diff,5,"")
$dse = prettyreal($se,5,"")
$dzs = prettyreal($zs,4,"")
$dlo = prettyreal($lo,5,"")
$dhi = prettyreal($hi,5,"")
""" + num(1, "$diff", 0.00006, "`$dp1 - $dp2 ~~ $ddiff`") + num(2, "$se", 0.00003, "$dse") + num(3, "$zs", 0.01, "$dzs") \
 + num(4, "$lo", 0.0002, "$dlo") + num(5, "$hi", 0.0002, "$dhi") + "$answer[6] = 95\n" \
 + sel(7, 'array("the difference in 5-year heart attack rates (fish oil minus placebo) for all patients like those in the study","the difference in heart attack rates for the 25,871 patients in this study","the difference in sample proportions in a new study of the same size")', 0) \
 + num(8, "$lo", 0.0002, "$dlo") + num(9, "$hi", 0.0002, "$dhi") \
 + mc(10, ["Because the interval is entirely below 0, the data provide strong evidence that fish oil reduces heart attacks for patients like those in the study.",
           "Because the interval is entirely below 0, fish oil increases heart attacks for patients like those in the study.",
           "Because the interval is so close to 0, the data show fish oil has no effect.",
           "We cannot draw a conclusion about cause, because this was an observational study."], 0)
write("guided_practice_6.13_fish_oil_confidence_interval.txt", "Guided Practice 6.13, Fish oil: 95% confidence interval", "Guided Practice",
"""- Eleven parts, equally weighted: point estimate (symbol drop-down,
  value), SE, z*, the bounds, the fill-in-the-blank interpretation, and
  what the interval says about fish oil (multiple choice). The book's
  answer also checks conditions, but the prompt asks only for the
  interval and its interpretation, so Check is in the solution only.
- Group 1 = fish oil, group 2 = placebo.
- The proportions are small, so the question asks for FIVE decimal
  places. Point estimate within 0.00006, SE within 0.00003 (book:
  0.00145; software: 0.00143), bounds within 0.0002 (book: (-0.0071,
  -0.0015)).""",
"choices,number,number,number,number,number,number,choices,number,number,choices",
ctl,
"""<p>A 5-year experiment was conducted to evaluate the effectiveness of fish oils on reducing cardiovascular events, where each subject was randomized into one of two treatment groups. We&rsquo;ll consider heart attack outcomes in these patients:</p>
<table style="border-collapse:collapse; margin:0.5em auto;">
<tr><th></th><th style="padding:0.2em 0.8em;">heart attack</th><th style="padding:0.2em 0.8em;">no event</th><th style="padding:0.2em 0.8em;">Total</th></tr>
<tr><td>fish oil</td><td style="text-align:center;">145</td><td style="text-align:center;">12,788</td><td style="text-align:center;">12,933</td></tr>
<tr><td>placebo</td><td style="text-align:center;">200</td><td style="text-align:center;">12,738</td><td style="text-align:center;">12,938</td></tr>
</table>
<p>Create a 95% confidence interval for the effect of fish oils on heart attacks for patients who are well-represented by those in the study, and interpret the interval in the context of the study. Let group 1 be fish oil and group 2 be placebo. Because these proportions are small, round to <strong>five</strong> decimal places (except `z^**`, four).</p>

<p>Point estimate: [AB0] = [AB1]</p>

<p>Standard error: `SE` = [AB2]</p>

<p>Critical value: `z^**` = [AB3]</p>

<p>Confidence interval: ( [AB4] , [AB5] )</p>

<p>Interpretation: We are [AB6]% confident that [AB7] is between [AB8] and [AB9].</p>

<p>What does the interval tell us about fish oil?<br/>[AB10]</p>""",
"""<p>Because the patients were randomized, the subjects are independent, both within and between the two groups. The success-failure condition is also met for both groups, as all counts are at least 10. This satisfies the conditions necessary to model the difference in proportions using a normal distribution.</p>
<p>Compute the sample proportions (`hat(p)_1 = $dp1`, `hat(p)_2 = $dp2`), the point estimate of the difference (`$dp1 - $dp2 ~~ $ddiff`), and the standard error:</p>
<p>`SE = sqrt((hat(p)_1(1 - hat(p)_1))/12933 + (hat(p)_2(1 - hat(p)_2))/12938) ~~ $dse`</p>
<p>Next, plug the values into the general formula for a confidence interval, with `z^** = $dzs` for 95% confidence:</p>
<p>`$ddiff +- $dzs xx $dse -> ($dlo, $dhi)`</p>
<p>We are 95% confident that fish oils decrease heart attacks by about 0.15 to 0.70 percentage points (off a baseline of about 1.55%) over a 5-year period for subjects who are similar to those in the study. Because the interval is entirely below 0, the data provide strong evidence that fish oil supplements reduce heart attacks in patients like those in the study.</p>""")

# ---------------- Guided Practice 6.14 ----------------
write("guided_practice_6.14_mammogram_experiment_or_observational.txt", "Guided Practice 6.14, Mammogram study: experiment or observational study?", "Guided Practice",
"""- Two parts, equally weighted: experiment or observational study
  (drop-down), and whether causal conclusions are possible (multiple
  choice). The second part comes from the last sentence of the book's
  answer.""",
"choices,choices",
sel(0, 'array("An experiment","An observational study")', 0)
+ mc(1, ["Yes, because the women were randomly assigned to the two groups.",
         "No, because it is an observational study.",
         "No, because other factors could change over 30 years.",
         "Yes, because the sample is very large."], 0),
MAMMO_INTRO + """
<p>Is this study an experiment or an observational study? [AB0]</p>

<p>Will we be able to make causal conclusions based on this study?<br/>[AB1]</p>""",
"""<p>This is an experiment. Patients were randomized to receive mammograms or a standard breast cancer exam. We will be able to make causal conclusions based on this study.</p>""")

# ---------------- Guided Practice 6.15 ----------------
hyp = lambda nullv: SY + "\n" + RELS + "\n" + sel(0, "$sy", 0) + sel(1, "$rels", 0) + f"$answer[2] = {nullv}\n" + sel(3, "$sy", 0) + sel(4, "$rels", 1) + f"$answer[5] = {nullv}\n"
write("guided_practice_6.15_mammogram_hypotheses.txt", "Guided Practice 6.15, Mammogram study: hypotheses", "Guided Practice",
"""- Six parts, equally weighted (the Prepare step only): H0 and HA, each
  a symbol drop-down, a relation drop-down (= or ≠) and the null value.
- Group 1 = mammogram, group 2 = control.""",
"choices,choices,number,choices,choices,number",
hyp(0),
MAMMO_INTRO + """
<p>Set up hypotheses to test whether there was a difference in breast cancer deaths in the mammogram and control groups. Let group 1 be the mammogram group and group 2 be the control group.</p>

<p>`H_0`: [AB0] [AB1] [AB2]</p>
<p>`H_A`: [AB3] [AB4] [AB5]</p>""",
"""<p>`H_0`: the breast cancer death rate for patients screened using mammograms is the same as the breast cancer death rate for patients in the control, `p_1 - p_2 = 0`.</p>
<p>`H_A`: the breast cancer death rate for patients screened using mammograms is different than the breast cancer death rate for patients in the control, `p_1 - p_2 != 0`.</p>""")

# ---------------- Example 6.16 ----------------
ctl = """$n1 = 44925
$n2 = 44910
$pp = 1005/($n1 + $n2)
$dpp = prettyreal($pp,4,"")
$e11 = $n1*$pp
$e12 = $n1*(1-$pp)
$e21 = $n2*$pp
$e22 = $n2*(1-$pp)
$de11 = prettyreal($e11,2,"")
$de12 = prettyreal($e12,2,"")
$de21 = prettyreal($e21,2,"")
$de22 = prettyreal($e22,2,"")
""" + mc(0, ["The women were randomized, so the observations can be treated as independent, both within and between groups.",
             "The study has nearly 90,000 participants, so independence holds automatically.",
             "The study lasted 30 years, so the observations are independent.",
             "Breast cancer death is rare, so the observations are independent."], 0) \
 + num(1, "$pp", 0.0001, "`1005/89835 ~~ $dpp`") \
 + num(2, "$e11", 1, "$de11") + num(3, "$e12", 1, "$de12") + num(4, "$e21", 1, "$de21") + num(5, "$e22", 1, "$de22") \
 + sel(6, 'array("Yes, all four are at least 10","No, at least one is less than 10")', 0) \
 + sel(7, 'array("Yes, the difference in proportions can be modeled with a normal distribution","No, a normal model is not reasonable")', 0)
write("example_6.16_mammogram_pooled_conditions.txt", "Example 6.16, Mammogram study: checking conditions with the pooled proportion", "Example",
"""- Eight parts, equally weighted (the Check step): independence
  (multiple choice), the pooled proportion, the four expected
  successes and failures (labeled only "successes" and "failures"),
  whether success-failure holds, and whether a normal model is
  reasonable.
- Pooled proportion within 0.0001. The counts are asked to two decimal
  places but accepted within 1, since the book multiplies by the
  rounded 0.0112 (503 vs. 502.58 unrounded).""",
"choices,number,number,number,number,number,choices,choices",
ctl,
MAMMO_INTRO + """
<p>Because the null hypothesis is that the two death rates are equal, we check the success-failure condition using the <em>pooled proportion</em>, our best estimate of the common rate if `H_0` is true. Let group 1 be the mammogram group and group 2 be the control group. Is it reasonable to model the difference in proportions using a normal distribution in this study? Round the pooled proportion to four decimal places and the counts to two.</p>

<p>Is the independence condition met?<br/>[AB0]</p>

<p>Pooled proportion: `hat(p)_(pool)` = [AB1]</p>

<p>Group 1 (mammogram), successes: [AB2] &nbsp; failures: [AB3]</p>

<p>Group 2 (control), successes: [AB4] &nbsp; failures: [AB5]</p>

<p>Is the success-failure condition met? [AB6]</p>

<p>Can we use a normal model? [AB7]</p>""",
"""<p>Because the patients are randomized, they can be treated as independent, both within and between groups. We also must check the success-failure condition for each group. Under the null hypothesis, the proportions `p_1` and `p_2` are equal, so we check the success-failure condition with our best estimate of these values under `H_0`, the pooled proportion from the two samples:</p>
<p>`hat(p)_(pool) = (500 + 505)/(500 + 44425 + 505 + 44405) ~~ $dpp`</p>
<p>Group 1: `$n1 xx $dpp ~~ $de11` and `$n1 xx (1 - $dpp) ~~ $de12`. Group 2: `$n2 xx $dpp ~~ $de21` and `$n2 xx (1 - $dpp) ~~ $de22`. (The book rounds these to 503, 44,422, 503 and 44,407.)</p>
<p>The success-failure condition is satisfied since all values are at least 10. With both conditions satisfied, we can safely model the difference in proportions using a normal distribution.</p>""")

# ---------------- Example 6.17 ----------------
ctl = SY + "\n" + sel(0, "$sy", 1) + """$n1 = 44925
$n2 = 44910
$p1 = 500/$n1
$p2 = 505/$n2
$diff = $p1 - $p2
$pp = 1005/($n1 + $n2)
$se = sqrt($pp*(1-$pp)*(1/$n1 + 1/$n2))
$dp1 = prettyreal($p1,5,"")
$dp2 = prettyreal($p2,5,"")
$ddiff = prettyreal($diff,5,"")
$dse = prettyreal($se,5,"")
""" + num(1, "$diff", 0.00001, "`$dp1 - $dp2 ~~ $ddiff`") + num(2, "$se", 0.00001, "$dse")
write("example_6.17_mammogram_point_estimate_and_se.txt", "Example 6.17, Mammogram study: point estimate and pooled standard error", "Example",
"""- Three parts, equally weighted: the point estimate (symbol drop-down,
  then its value) and the standard error using the pooled proportion.
- The values are tiny, so the question asks for FIVE decimal places
  (the book reports -0.00012 and 0.00070); each is accepted within
  0.00001.""",
"choices,number,number",
ctl,
MAMMO_INTRO + """
<p>Let group 1 be the mammogram group and group 2 be the control group. Compute the point estimate of the difference in breast cancer death rates in the two groups, and use the pooled proportion `hat(p)_(pool) = 0.0112` to calculate the standard error. Because these numbers are very small, round to <strong>five</strong> decimal places.</p>

<p>Point estimate: [AB0] = [AB1]</p>

<p>Standard error (pooled): `SE` = [AB2]</p>""",
"""<p>The point estimate of the difference in breast cancer death rates is</p>
<p>`hat(p)_1 - hat(p)_2 = 500/(500 + 44425) - 505/(505 + 44405) ~~ $dp1 - $dp2 ~~ $ddiff`</p>
<p>The breast cancer death rate in the mammogram group was 0.012 percentage points less than in the control group. Next, the standard error is calculated <em>using the pooled proportion</em>, `hat(p)_(pool)`:</p>
<p>`SE = sqrt((hat(p)_(pool)(1 - hat(p)_(pool)))/n_1 + (hat(p)_(pool)(1 - hat(p)_(pool)))/n_2) ~~ $dse`</p>""")

# ---------------- Example 6.18 ----------------
ctl = """$z = -0.00012/0.0007
$pv = 2*normalcdf(-abs($z),10)
$dz = prettyreal($z,2,"")
$dpv = prettyreal($pv,4,"")
$az = abs($z)
$zm = $az
if ($zm > 3.5) {
  $zm = 3.5
}
$nzm = -$zm
$daz = prettyreal($az,2,"")
""" + num(0, "$z", 0.01, "`(-0.00012 - 0)/0.00070 ~~ $dz`") + num(1, "$pv", 0.002, "$dpv") \
 + sel(2, DEC, 1) \
 + mc(3, ["The data do not provide strong evidence of a difference in breast cancer death rates; the observed difference is reasonably explained by chance.",
          "The data provide strong evidence that mammograms reduce breast cancer deaths.",
          "The data provide strong evidence that mammograms increase breast cancer deaths.",
          "The data prove that mammograms and regular exams have exactly the same death rate."], 0, shuffle=False) \
 + "\n" + CURVE
write("example_6.18_mammogram_p_value_and_conclusion.txt", "Example 6.18, Mammogram study: test statistic, p-value and conclusion", "Example",
"""- Four parts, equally weighted (the Calculate and Conclude steps): Z,
  the two-sided p-value, the decision, and the conclusion in context
  (not shuffled).
- Z within 0.01 (key -0.17). p-value within 0.002: the key uses
  software with the given rounded values (0.8639); the book's 0.8650
  (from Z = -0.17) is also accepted.
- The Detailed Solution draws the shaded normal curve with the same
  code as the Chapter 6 exercises.""",
"number,number,choices,choices",
ctl,
"""<p>In the mammogram study (group 1 = mammogram, group 2 = control), we are testing `H_0: p_1 - p_2 = 0` against `H_A: p_1 - p_2 != 0`. Using the point estimate `hat(p)_1 - hat(p)_2 = -0.00012` and standard error `SE = 0.00070`, calculate a p-value for the hypothesis test and write a conclusion. Use `alpha = 0.05`. Round the test statistic to two decimal places and the p-value to four.</p>

<p>Test statistic: `Z` = [AB0]</p>

<p>p-value: [AB1]</p>

<p>Decision: [AB2]</p>

<p>Which conclusion is correct?<br/>[AB3]</p>""",
"""<p>Just like in past tests, we first compute a test statistic and draw a picture:</p>
<p>`Z = (text(point estimate) - text(null value))/(SE) = (-0.00012 - 0)/0.00070 ~~ $dz`</p>
<p style="text-align:center;">$scurve</p>
<p>Using software, the lower tail area is about 0.43; we double it to get the p-value, $dpv. Because this p-value is larger than 0.05, we do not reject the null hypothesis. That is, the difference in breast cancer death rates is reasonably explained by chance, and we do not observe benefits or harm from mammograms relative to a regular breast exam.</p>""")

# ---------------- Guided Practice 6.19 ----------------
write("guided_practice_6.19_quadcopter_hypotheses.txt", "Guided Practice 6.19, Quadcopter blades: hypotheses with a nonzero null value", "Guided Practice",
"""- Six parts, equally weighted (the Prepare step only): H0 and HA, each
  a symbol drop-down, a relation drop-down (= or ≠) and the null value
  (0.03 here, not 0).
- Group 1 = the new (higher-quality) blades, group 2 = the current
  (standard-quality) blades. Two-sided, as in the book and your course.""",
"choices,choices,number,choices,choices,number",
hyp(0.03),
"""<p>A quadcopter company is considering a new manufacturer for rotor blades. The new manufacturer would be more expensive, but they claim their higher-quality blades are more reliable, with 3% more blades passing inspection than their competitor. Set up appropriate hypotheses for the test. Let group 1 be the new manufacturer&rsquo;s higher-quality blades and group 2 be the current, standard-quality blades. Write the null value as a proportion (not a percent).</p>

<p>`H_0`: [AB0] [AB1] [AB2]</p>
<p>`H_A`: [AB3] [AB4] [AB5]</p>""",
"""<p>`H_0`: The higher-quality blades will pass inspection 3% more frequently than the standard-quality blades: `p_1 - p_2 = 0.03`.</p>
<p>`H_A`: The higher-quality blades will pass inspection some amount different than 3% more often than the standard-quality blades: `p_1 - p_2 != 0.03`.</p>""")

# ---------------- Example 6.20 ----------------
ctl = SY + "\n" + sel(0, "$sy", 1) + """$p1 = 958/1000
$p2 = 899/1000
$diff = $p1 - $p2
$se = sqrt($p1*(1-$p1)/1000 + $p2*(1-$p2)/1000)
$z = ($diff - 0.03)/$se
$pv = 2*(1 - normalcdf(abs($z),10))
$dse = prettyreal($se,4,"")
$dz = prettyreal($z,2,"")
$dpv = prettyreal($pv,4,"")
$az = abs($z)
$zm = $az
if ($zm > 3.5) {
  $zm = 3.5
}
$nzm = -$zm
$daz = prettyreal($az,2,"")
""" + num(1, "$diff", 0.0001, "`0.958 - 0.899 = 0.059`") \
 + mc(2, ["The two sample proportions, because the null value is 0.03, not 0.",
          "The pooled proportion, because this is a hypothesis test.",
          "The pooled proportion, because both samples have 1000 blades.",
          "The null value, 0.03, in place of each proportion."], 0) \
 + num(3, "$se", 0.0001, "$dse") + num(4, "$z", 0.01, "`(0.059 - 0.03)/$dse ~~ $dz`") + num(5, "$pv", 0.002, "$dpv") \
 + sel(6, DEC, 0) \
 + mc(7, ["The data do not provide strong evidence that the difference in pass rates is different from 3 percentage points.",
          "The data provide strong evidence that the difference is not 3 percentage points; since the point estimate is above 0.03, the higher-quality blades pass inspection more than 3 percentage points more often, exceeding the company's claim.",
          "The data provide strong evidence that the difference is not 3 percentage points; since the point estimate is above 0.03, the higher-quality blades pass inspection less than 3 percentage points more often, falling short of the company's claim.",
          "The data prove that the higher-quality blades pass inspection exactly 3 percentage points more often."], 1, shuffle=False) \
 + "\n" + CURVE.replace('line([\' . (0) . \',0],[\' . (0) . \',-0.015]);text([\' . (0) . \',-0.015],"\' . "0" . \'","below");', 'line([\' . (0) . \',0],[\' . (0) . \',-0.015]);text([\' . (0) . \',-0.015],"\' . "0" . \'","below");')
write("example_6.20_quadcopter_test_nonzero_null.txt", "Example 6.20, Quadcopter blades: test with a nonzero null value", "Example",
"""- Eight parts, equally weighted: the point estimate (symbol drop-down,
  value), which proportions go in the SE (multiple choice: the key
  teaching point, since the null value is not 0), the SE, Z, the
  two-sided p-value, the decision, and the conclusion (not shuffled;
  the direction follows the sign of the point estimate minus 0.03).
- SE within 0.0001, Z within 0.01 (key 2.53; the book's 2.54 is
  accepted), p-value within 0.002 (key 0.0113; book 0.012).
- The Detailed Solution's curve is drawn on the Z scale (centered at 0)
  with the same code as the Chapter 6 exercises.""",
"choices,number,choices,number,number,number,choices,choices",
ctl,
"""<p>A quadcopter company is considering a new manufacturer for rotor blades, which claims its higher-quality blades pass inspection 3% more often than the current supplier&rsquo;s (Guided Practice 6.19), so we test `H_0: p_1 - p_2 = 0.03` against `H_A: p_1 - p_2 != 0.03`, with group 1 = the higher-quality blades and group 2 = the current blades.</p>
<p>The quality control engineer collects a sample of blades, examining 1000 blades from each company, and she finds that 899 blades pass inspection from the current supplier and 958 pass inspection from the prospective supplier. Using these data, evaluate the hypotheses with a significance level of 5%. We assume the blades are independent, and the success-failure condition holds for each sample. Round to four decimal places, except the test statistic (two).</p>

<p>Point estimate: [AB0] = [AB1]</p>

<p>Which proportions should be used in the standard error?<br/>[AB2]</p>

<p>Standard error: `SE` = [AB3]</p>

<p>Test statistic: `Z` = [AB4]</p>

<p>p-value: [AB5]</p>

<p>Decision: [AB6]</p>

<p>Which conclusion is correct?<br/>[AB7]</p>""",
"""<p>First, we check the conditions. The sample is not necessarily random, so to proceed we must assume the blades are all independent; for this sample we will suppose this assumption is reasonable, but the engineer would be more knowledgeable as to whether this assumption is appropriate. The success-failure condition also holds for each sample. Thus, the difference in sample proportions, `0.958 - 0.899 = 0.059`, can be said to come from a nearly normal distribution.</p>
<p>The standard error is computed using the two sample proportions, since we do not use a pooled proportion for this context:</p>
<p>`SE = sqrt((0.958(1 - 0.958))/1000 + (0.899(1 - 0.899))/1000) ~~ $dse`</p>
<p>In this hypothesis test, because the null is that `p_1 - p_2 = 0.03`, the sample proportions were used for the standard error calculation rather than a pooled proportion.</p>
<p>Next, we compute the test statistic and use it to find the p-value:</p>
<p>`Z = (text(point estimate) - text(null value))/(SE) = (0.059 - 0.03)/$dse ~~ $dz`</p>
<p style="text-align:center;">$scurve</p>
<p>Using software, the right tail area is about 0.006, and we double it to get the p-value, $dpv. We reject the null hypothesis because $dpv is less than 0.05. Since we observed a larger-than-3% increase in blades that pass inspection, we have statistically significant evidence that the higher-quality blades pass inspection <em>more than</em> 3% as often as the currently used blades, exceeding the company&rsquo;s claims.</p>""")

# ---------------- Guided Practice 6.21 ----------------
write("guided_practice_6.21_why_variances_add.txt", "Guided Practice 6.21, Why the squared standard errors add", "Guided Practice",
"""- Two parts, equally weighted, both multiple choice (the book's answer
  is an explanation, so it is auto-graded this way): what SE² measures
  (drop-down), and why SE² for p̂₁ − p̂₂ is a sum (multiple choice).
- Prerequisite: Section 3.4 (variance of a sum or difference of random
  variables). With three tries, the second part has five choices.""",
"choices,choices",
sel(0, 'array("variance","mean","standard deviation","margin of error")', 0)
+ mc(1, ["For independent random variables X and Y, the variance of X − Y is the variance of X plus the variance of Y: variances add even when the variables are subtracted.",
         "Because the two sample sizes are added together in the formula.",
         "Because p̂₁ − p̂₂ is always positive.",
         "The variance of X − Y is the variance of X minus the variance of Y, but the result is squared, so the minus sign disappears.",
         "Because the standard errors of the two groups are always equal."], 0),
"""<p><em>Prerequisite: Section 3.4.</em> The standard error of the difference of two sample proportions can be rewritten in a different way:</p>
<p style="text-align:center;">`SE_(hat(p)_1 - hat(p)_2)^2 = SE_(hat(p)_1)^2 + SE_(hat(p)_2)^2`</p>
<p>Explain where this formula comes from using the formula for the variability of the sum of two random variables.</p>

<p>The standard error squared represents the [AB0] of the estimate.</p>

<p>Why do the squared standard errors add, even though we are subtracting the proportions?<br/>[AB1]</p>""",
"""<p>The standard error squared represents the variance of the estimate. If `X` and `Y` are two independent random variables with variances `sigma_x^2` and `sigma_y^2`, then the variance of `X - Y` is `sigma_x^2 + sigma_y^2`. Likewise, the variance corresponding to `hat(p)_1 - hat(p)_2` is `sigma_(hat(p)_1)^2 + sigma_(hat(p)_2)^2`. Because `sigma_(hat(p)_1)^2` and `sigma_(hat(p)_2)^2` are just another way of writing `SE_(hat(p)_1)^2` and `SE_(hat(p)_2)^2`, the variance associated with `hat(p)_1 - hat(p)_2` may be written as `SE_(hat(p)_1)^2 + SE_(hat(p)_2)^2`.</p>""")
print("ok", sorted(os.listdir(OUT)))
