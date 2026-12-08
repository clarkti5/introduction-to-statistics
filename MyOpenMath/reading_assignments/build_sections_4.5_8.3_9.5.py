import os, re
ROOT = os.path.expanduser("~/mnt/openintro-statistics-master/MyOpenMath")
RA = os.path.join(ROOT, "reading_assignments")
BAR = "=" * 69
SRC = "Adapted from OpenIntro Statistics, 4th edition (CC BY-SA 3.0)."

def sel(i, arr, ans):
    return f'$questions[{i}] = {arr}\n$displayformat[{i}] = "select"\n$noshuffle[{i}] = "all"\n$answer[{i}] = {ans}\n'
def mc(i, choices, ans, shuffle=True):
    s = f'$questions[{i}] = array(' + ",".join('"%s"' % c for c in choices) + f')\n$answer[{i}] = {ans}\n'
    return s + ("" if shuffle else f'$noshuffle[{i}] = "all"\n')
def num(i, val, tol, show=None):
    s = f'$answer[{i}] = {val}\n$abstolerance[{i}] = {tol}\n'
    return s + (f'$showanswer[{i}] = "{show}"\n' if show else "")
def exact(i, val):
    return f'$answer[{i}] = {val}\n'

BANNER = {
 "Example": ('#eef4fa','#2a5d8f','Worked example: try it before reading on. You get three tries; then the book&rsquo;s worked solution is shown.'),
 "Reading Check": ('#eef6ee','#3a7d44','Reading check: questions on the section text. You get three tries; then the answer is shown.'),
}
def write(sec, fname, title, kind, about, anstypes, control, qtext, sol, images=()):
    out = os.path.join(RA, f"section_{sec}"); os.makedirs(out, exist_ok=True)
    label = re.match(r"(?:example|reading_check)_([\d.]+[a-z]?)", fname).group(1)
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
    if kind == "Example":
        src = f"Example {label}, OpenIntro Statistics Section {sec}. {SRC}"
    else:
        src = f"Reading check written for OpenIntro Statistics Section {sec}, using the section&rsquo;s text and numbers. {SRC}"
    t += (f"{BAR}\nQUESTION TEXT\n{BAR}\n"
          f'<p style="background:{bg}; border-left:4px solid {bd}; padding:0.4em 0.8em;"><em>{msg}</em></p>\n\n'
          + qtext.strip() + f"\n\n<p><small>{src}</small></p>\n\n")
    t += f"{BAR}\nDETAILED SOLUTION\n{BAR}\n" + sol.strip() + "\n"
    open(os.path.join(out, fname), "w").write(t)

def setup(sec, title, html, items, note=""):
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
          "<p>The questions follow the section in order. <em>Examples</em> are worked examples: try each one before reading the book's solution. <em>Reading Checks</em> ask about the section's text. You get three tries on each question, and then the solution or answer is shown.</p>\n"
          "<p>Use software (such as GeoGebra's probability calculator) for probabilities.</p>\n" + "-"*69 + "\n")
    open(os.path.join(out, "00_assignment_setup.txt"), "w").write(t)

# =================== 4.5 Poisson ===================
AMI_IMG = ("amiIncidencesOver100Days.png", "ami",
  "Histogram of AMI events by day in NYC over 365 days. Horizontal axis 0 to 11 events; frequencies about 14 at 1, 50 at 2, 69 at 3, 82 at 4, 54 at 5, 43 at 6, 23 at 7, 17 at 8, 6 at 9, 6 at 10, and 1 at 11.")
write("4.5", "example_4.50_ami_daily_counts.txt", "Example 4.50, Heart attacks in NYC: the distribution of daily counts", "Example",
"""- Three parts, equally weighted: the histogram's shape (drop-down), an
  estimate of the mean from the histogram (accepted within 0.5 of the
  sample mean, 4.38), and the closest standard deviation (drop-down).""",
"choices,number,choices",
sel(0, 'array("unimodal and skewed to the right","unimodal and symmetric","unimodal and skewed to the left","bimodal")', 0)
+ num(1, 4.38, 0.5, "4.38 (the historical average is 4.4)")
+ sel(2, 'array("about 0.5","about 2","about 4.4","about 8")', 1),
"""<p>There are about 8 million individuals in New York City. How many individuals might we expect to be hospitalized for acute myocardial infarction (AMI), i.e. a heart attack, each day? According to historical records, the average number is about 4.4 individuals. However, we would also like to know the approximate distribution of counts. The histogram below shows the number of AMI occurrences on each of 365 days in NYC.</p>
<p style="text-align:center;">$ami</p>

<p>Describe the shape of the distribution: [AB0]</p>

<p>Estimate the mean number of AMI events per day from the histogram (one decimal place): [AB1]</p>

<p>Which value is closest to the standard deviation of the daily counts? [AB2]</p>""",
"""<p>A histogram of the number of occurrences of AMI on 365 days for NYC is shown above. The sample mean (4.38) is similar to the historical average of 4.4. The sample standard deviation is about 2, and the histogram indicates that about 70% of the data fall between 2.4 and 6.4. The distribution&rsquo;s shape is unimodal and skewed to the right.</p>""",
images=[AMI_IMG])

write("4.5", "reading_check_4.5a_poisson_mean_sd_probabilities.txt", "Reading Check 4.5a, Poisson model for daily heart attacks", "Reading Check",
"""- Four parts, equally weighted: the mean and standard deviation of a
  Poisson distribution with rate 4.4, and two probabilities from the
  Poisson formula (or software). All within 0.0001.""",
"number,number,number,number",
"""$lam = 4.4
$sd = sqrt($lam)
$p4 = $lam^4*exp(-$lam)/24
$p0 = exp(-$lam)
$dsd = prettyreal($sd,4,"")
$dp4 = prettyreal($p4,4,"")
$dp0 = prettyreal($p0,4,"")
""" + num(0, "$lam", 0.0001) + num(1, "$sd", 0.0001, "`sqrt(4.4) ~~ $dsd`") + num(2, "$p4", 0.0001, "$dp4") + num(3, "$p0", 0.0001, "$dp0"),
"""<p>The section models the number of AMI (heart attack) hospitalizations per day in New York City with a Poisson distribution with rate `lambda = 4.4`. Recall that if the number of events follows a Poisson distribution with rate `lambda`, then</p>
<p style="text-align:center;">`P(text(observe ) k text( events)) = (lambda^k e^(-lambda))/(k!)`</p>
<p>and the mean and standard deviation are `lambda` and `sqrt(lambda)`. Use the formula or software. Round to four decimal places.</p>

<p>Mean number of AMI events per day: [AB0]</p>

<p>Standard deviation: [AB1]</p>

<p>Probability of exactly 4 AMI events in a day: [AB2]</p>

<p>Probability of no AMI events in a day: [AB3]</p>""",
"""<p>The mean is `lambda = 4.4`, and the standard deviation is `sqrt(lambda) = sqrt(4.4) ~~ $dsd`, close to the sample standard deviation of about 2 in Example 4.50.</p>
<p>`P(4) = (4.4^4 e^(-4.4))/(4!) ~~ $dp4`</p>
<p>`P(0) = (4.4^0 e^(-4.4))/(0!) = e^(-4.4) ~~ $dp0`</p>""")

write("4.5", "reading_check_4.5b_when_to_use_poisson.txt", "Reading Check 4.5b, When a Poisson model is reasonable", "Reading Check",
"""- Two parts, equally weighted, both multiple choice, from the section's
  guidelines: which situation fits a Poisson model (number of events,
  large population, independent events), and how to handle a rate that
  changes over time (the weddings discussion).""",
"choices,choices",
mc(0, ["The number of people in a large state who are struck by lightning each day",
       "The number of heads in 10 flips of a coin",
       "The heights of adult men in a large city",
       "The number of shoppers who arrive at a store each hour, when nearly all shoppers arrive in carloads of 2 to 4 people"], 0)
+ mc(1, ["Allow a different rate for different times, such as a higher rate on weekends than on weekdays.",
         "It cannot be used, because a Poisson model requires the same rate every day.",
         "Use a normal distribution instead, because the number of weddings is large.",
         "Count only weekday weddings, so the rate is constant."], 0),
"""<p>The section gives simple guidelines: a random variable may follow a Poisson distribution if we are looking for the number of events, the population that generates such events is large, and the events occur independently of each other.</p>

<p>Which situation is best modeled with a Poisson distribution?<br/>[AB0]</p>

<p>Weddings are much more common on Saturdays and Sundays, so wedding days are not really independent of the day of the week. According to the section, how could a Poisson model still be used for the number of weddings per day?<br/>[AB1]</p>""",
"""<p>The number of lightning strikes on people each day is a count of events in a large population, and the strikes happen independently, so a Poisson model is reasonable. The coin flips have a fixed number of trials (binomial), heights are not counts of events, and shoppers arriving in carloads are not independent of each other.</p>
<p>Even when events are not really independent &ndash; for instance, Saturdays and Sundays are especially popular for weddings &ndash; a Poisson model may sometimes still be reasonable if we allow it to have a different rate for different times. In the wedding example, the rate would be modeled as higher on weekends than on weekdays.</p>""")

setup("4.5", "Poisson distribution", "ch_distributions/HTML/4-5-poisson-distribution.html",
 [("Example 4.50", "Heart attacks in NYC: shape, center, spread"),
  ("Reading Check 4.5a", "Poisson mean, SD and probabilities (rate 4.4)"),
  ("Reading Check 4.5b", "When a Poisson model is reasonable")],
 "The section has one Example and no Guided Practices, so two Reading\nChecks were written from its text.")

# =================== 8.3 Outliers ===================
OUT_IMG = ("outlierPlots.png", "outliers",
  "Six scatterplots, numbered (1) to (6), each with a least squares line and a residual plot below it. Every data set has at least one outlier.")
ch = 'array("Little influence on the line","Strong influence on the line")'
write("8.3", "example_8.17_six_outlier_plots.txt", "Example 8.17, Six outlier plots: how much do the outliers influence the line?", "Example",
"""- Six parts, equally weighted: one drop-down per plot (little influence
  or strong influence on the least squares line). Influential: (3),
  (4), (5), as the section says just after the example.""",
"choices,choices,choices,choices,choices,choices",
sel(0, ch, 0) + sel(1, ch, 0) + sel(2, ch, 1) + sel(3, ch, 1) + sel(4, ch, 1) + sel(5, ch, 0),
"""<p>There are six plots shown below along with the least squares line and residual plots. For each scatterplot and residual plot pair, identify the outliers and decide how much they influence the least squares line. Recall that an outlier is any point that doesn&rsquo;t appear to belong with the vast majority of the other points.</p>
<p style="text-align:center;">$outliers</p>

<p>Plot (1): [AB0]</p>
<p>Plot (2): [AB1]</p>
<p>Plot (3): [AB2]</p>
<p>Plot (4): [AB3]</p>
<p>Plot (5): [AB4]</p>
<p>Plot (6): [AB5]</p>""",
"""<ol>
<li>There is one outlier far from the other points, though it only appears to slightly influence the line.</li>
<li>There is one outlier on the right, though it is quite close to the least squares line, which suggests it wasn&rsquo;t very influential.</li>
<li>There is one point far away from the cloud, and this outlier appears to pull the least squares line up on the right; examine how the line around the primary cloud doesn&rsquo;t appear to fit very well.</li>
<li>There is a primary cloud and then a small secondary cloud of four outliers. The secondary cloud appears to be influencing the line somewhat strongly, making the least square line fit poorly almost everywhere. There might be an interesting explanation for the dual clouds, which is something that could be investigated.</li>
<li>There is no obvious trend in the main cloud of points and the outlier on the right appears to largely control the slope of the least squares line.</li>
<li>There is one outlier far from the cloud. However, it falls quite close to the least squares line and does not appear to be very influential.</li>
</ol>""",
images=[OUT_IMG])

write("8.3", "reading_check_8.3_leverage_and_influence.txt", "Reading Check 8.3, Leverage, influential points, and removing outliers", "Reading Check",
"""- Four parts, equally weighted, all multiple choice: the definitions of
  high leverage and influential points, which plots in Example 8.17
  have high leverage without being influential ((2) and (6)), and the
  section's advice on removing outliers.
- Uses the same image as Example 8.17.""",
"choices,choices,choices,choices",
mc(0, ["It falls horizontally far from the center of the cloud of points.",
       "It falls vertically far from the least squares line.",
       "It has the largest residual in the data set.",
       "It lies close to the least squares line."], 0)
+ mc(1, ["Had we fitted the line without it, the point would have been unusually far from the least squares line.",
         "It has a large residual.",
         "It is the point with the largest x-value.",
         "Removing it would not change the least squares line."], 0)
+ mc(2, ["(2) and (6)", "(1) and (6)", "(3) and (5)", "(1) and (2)"], 0, shuffle=False)
+ mc(3, ["Don't remove outliers without a very good reason: models that ignore exceptional (and interesting) cases often perform poorly.",
         "Always remove influential points before fitting the final line.",
         "Remove any point whose residual is larger than 2.",
         "Remove points with high leverage, since they distort the slope."], 0),
"""<p>The six plots from Example 8.17 are shown again below.</p>
<p style="text-align:center;">$outliers</p>

<p>A point has <em>high leverage</em> when:<br/>[AB0]</p>

<p>A point is usually called <em>influential</em> when:<br/>[AB1]</p>

<p>Which two plots have an outlier with high leverage that is <em>not</em> influential?<br/>[AB2]</p>

<p>What does the section advise about removing outliers?<br/>[AB3]</p>""",
"""<p>Points that fall horizontally away from the center of the cloud tend to pull harder on the line, so we call them points with high leverage. If one of these high leverage points does appear to actually invoke its influence on the slope of the line &ndash; as in cases (3), (4), and (5) of Example 8.17 &ndash; then we call it an influential point. Usually we can say a point is influential if, had we fitted the line without it, the influential point would have been unusually far from the least squares line.</p>
<p>In plots (2) and (6), the outlier is horizontally far from the rest of the data (high leverage), but it falls close to the line, so it is not influential. In plot (1), the outlier is near the middle horizontally, so it does not have high leverage.</p>
<p>It is tempting to remove outliers. Don&rsquo;t do this without a very good reason. Models that ignore exceptional (and interesting) cases often perform poorly.</p>""",
images=[OUT_IMG])

setup("8.3", "Types of outliers in linear regression", "ch_regr_simple_linear/HTML/8-3-types-of-outliers-in-linear-regression.html",
 [("Example 8.17", "Six outlier plots: little or strong influence?"),
  ("Reading Check 8.3", "Leverage, influence, removing outliers")],
 "The section has one Example and no Guided Practices, so a Reading\nCheck was written from its text. Both questions use outlierPlots.png.")

# =================== 9.5 Logistic regression ===================
LOGIT_IMG = ("logitTransformationFigureHoriz.png", "logit",
  "The logistic curve: p sub i (vertical axis, 0 to 1) against logit(p sub i) (horizontal axis, -6 to 6). Marked points: (-5, 0.007), (-4, 0.018), (-3, 0.05), (-2, 0.12), (-1, 0.27), (0, 0.5), (1, 0.73), (2, 0.88), (3, 0.95), (4, 0.982), (5, 0.993), (6, 0.998).")
RESUME = ("<p>In a study of job application callback rates, researchers sent fake resumes to job postings in Boston and Chicago. "
          "Every resume characteristic (years of experience, honors, military experience, email address, and so on) was randomly assigned, "
          "and each resume was randomly given a first name that would usually be interpreted as belonging to a Black or White, male or female applicant. "
          "The response is whether the employer called back.</p>")
rows = [("(Intercept)","-2.7162","0.1551","-17.51","&lt;0.0001"),("job_city: <em>Chicago</em>","-0.4364","0.1141","-3.83","0.0001"),
        ("years_experience","0.0206","0.0102","2.02","0.0430"),("honors","0.7634","0.1852","4.12","&lt;0.0001"),
        ("military","-0.3443","0.2157","-1.60","0.1105"),("email_address","0.2221","0.1130","1.97","0.0494"),
        ("race: <em>white</em>","0.4429","0.1080","4.10","&lt;0.0001"),("sex: <em>male</em>","-0.1959","0.1352","-1.45","0.1473")]
TABLE = ('<table style="border-collapse:collapse; margin:0.5em auto;">\n<tr><th></th><th style="padding:0.2em 0.8em;">Estimate</th><th style="padding:0.2em 0.8em;">Std. Error</th><th style="padding:0.2em 0.8em;">z value</th><th style="padding:0.2em 0.8em;">Pr(&gt;|z|)</th></tr>\n'
         + "\n".join("<tr><td>%s</td>" % r[0] + "".join('<td style="text-align:right; padding:0.2em 0.8em;">%s</td>' % c for c in r[1:]) + "</tr>" for r in rows)
         + "\n</table>\n<p style=\"text-align:center;\"><small>Logistic regression model for the callback data, after variable selection using AIC (Figure 9.24).</small></p>")

write("9.5", "example_9.29_logistic_honors_only.txt", "Example 9.29, Resume callbacks: a model with honors only", "Example",
"""- Three parts, equally weighted: the probability of a callback without
  honors, the value of the right side with honors, and the probability
  with honors.
- Probabilities within 0.001 (key 0.0759 and 0.1634; the book gives
  0.076 and 0.163); the logit value within 0.0001.""",
"number,number,number",
"""$a = -2.4998
$b = 0.8668
$p0 = exp($a)/(1 + exp($a))
$l1 = $a + $b
$p1 = exp($l1)/(1 + exp($l1))
$dp0 = prettyreal($p0,4,"")
$dp1 = prettyreal($p1,4,"")
$dl1 = prettyreal($l1,4,"")
""" + num(0, "$p0", 0.001, "$dp0") + num(1, "$l1", 0.0001, "$dl1") + num(2, "$p1", 0.001, "$dp1"),
RESUME + """
<p>We start by fitting a logistic regression model with a single predictor, <code>honors</code>, which indicates whether the applicant had any type of honors listed on their resume, such as employee of the month (1 = honors listed, 0 = not). Statistical software gives the model</p>
<p style="text-align:center;">`log_e(p_i/(1 - p_i)) = -2.4998 + 0.8668 xx text(honors)`</p>
<p>To convert a value on the logistic scale back to a probability, use `p_i = e^(text(value))/(1 + e^(text(value)))`. The graph below shows the relationship.</p>
<p style="text-align:center;">$logit</p>
<p>Round to four decimal places.</p>

<p>If a resume does not list any honors, what is the probability it resulted in a callback? [AB0]</p>

<p>If the resume does list honors, what is the value of the right side of the model equation? [AB1]</p>

<p>What is the probability of a callback for a resume that lists honors? [AB2]</p>""",
"""<p>If a randomly chosen resume does not list honors, then <code>honors</code> takes value 0 and the right side of the model equation equals &minus;2.4998. Solving for `p_i`: `e^(-2.4998)/(1 + e^(-2.4998)) ~~ $dp0`. Just as we labeled a fitted value of `y_i` with a &ldquo;hat&rdquo; in regression, we do the same for this probability: `hat(p)_i ~~ $dp0`.</p>
<p>If the resume had listed some honors, then the right side of the model equation is `-2.4998 + 0.8668 xx 1 = $dl1`, which corresponds to a probability `hat(p)_i = e^($dl1)/(1 + e^($dl1)) ~~ $dp1`.</p>
<p>Notice that we could locate &minus;2.4998 and &minus;1.6330 on the horizontal axis of the graph to estimate the probabilities before formally calculating them.</p>""",
images=[LOGIT_IMG])

write("9.5", "example_9.30_is_race_a_meaningful_factor.txt", "Example 9.30, Resume callbacks: was race a meaningful factor?", "Example",
"""- Three parts, equally weighted: whether race is statistically
  significant (drop-down), which group had the higher callback rate
  with everything else held constant (drop-down), and whether a causal
  conclusion is justified (multiple choice; from the section's text
  on the experimental design).""",
"choices,choices,choices",
sel(0, 'array("Yes, the p-value is very small (less than 0.0001)","No, the p-value is larger than 0.05")', 0)
+ sel(1, 'array("Applicants whose first name implied they were White","Applicants whose first name implied they were Black","Neither; the callback rates were about the same")', 0)
+ mc(2, ["Yes: the names (and every other resume characteristic) were randomly assigned, so this experiment supports a causal conclusion.",
         "No: a regression model can never support a causal conclusion.",
         "No: the study only included jobs in two cities.",
         "Yes: the sample size was large."], 0),
RESUME + "\n" + TABLE + """
<p>The <code>race</code> variable had taken only two levels: black and white. Based on the model results, was race a meaningful factor for whether a prospective employer would call back? Use `alpha = 0.05`.</p>

<p>Is race statistically significant? [AB0]</p>

<p>Holding the other variables constant, which applicants had the higher callback rate? [AB1]</p>

<p>Can we conclude that the perceived race of the applicant <em>caused</em> the difference in callback rates?<br/>[AB2]</p>""",
"""<p>We see that the p-value for this coefficient is very small (very nearly zero), which implies that race played a statistically significant role in whether a candidate received a callback. Additionally, we see that the coefficient shown corresponds to the level of white, and it is positive. This positive coefficient reflects a positive gain in callback rate for resumes where the candidate&rsquo;s first name implied they were White. The data provide very strong evidence of racism by prospective employers that favors resumes where the first name is typically interpreted to be White.</p>
<p>All of the attributes listed on each resume were randomly assigned, so due to the experimental nature of this study, we can infer causation between these variables and the callback rate when the variable is statistically significant.</p>""")

ctl = """$w = -2.7162 - 0.4364*1 + 0.0206*14 + 0.7634*0 - 0.3443*0 + 0.2221*1 + 0.4429*1 - 0.1959*1
$p = exp($w)/(1 + exp($w))
$dw = prettyreal($w,4,"")
$dp = prettyreal($p,4,"")
""" + exact(0, 1) + exact(1, 14) + exact(2, 0) + exact(3, 0) + exact(4, 1) + exact(5, 1) + exact(6, 1) \
    + num(7, "$w", 0.001, "$dw") + num(8, "$p", 0.0005, "$dp")
write("9.5", "example_9.31_callback_probability_white_male.txt", "Example 9.31, Resume callbacks: probability for one applicant", "Example",
"""- Nine parts, equally weighted: the value of each of the seven
  predictors for this applicant (exact), the right side of the model
  equation, and the probability.
- The book's right side is -2.3955; adding the coefficients gives
  -2.3951, so it is accepted within 0.001. Probability within 0.0005
  (key 0.0835, as in the book).""",
"number,number,number,number,number,number,number,number,number",
ctl,
RESUME + "\n" + TABLE + """
<p>Use the model to estimate the probability of receiving a callback for a job in Chicago where the candidate lists 14 years experience, no honors, no military experience, includes an email address, and has a first name that implies they are a White male.</p>
<p>First fill in the value of each predictor for this candidate (indicator variables are 1 if the characteristic is present and 0 otherwise):</p>

<p>job_city: Chicago = [AB0] &nbsp; years_experience = [AB1] &nbsp; honors = [AB2] &nbsp; military = [AB3]</p>
<p>email_address = [AB4] &nbsp; race: white = [AB5] &nbsp; sex: male = [AB6]</p>

<p>Value of the right side of the model equation, `log_e(p/(1 - p))` (four decimal places): [AB7]</p>

<p>Probability of a callback (four decimal places): [AB8]</p>""",
"""<p>We start by writing out the equation using the coefficients from the model, then add in the corresponding values of each variable for this individual:</p>
<p>`log_e(p/(1 - p)) = -2.7162 - 0.4364 xx 1 + 0.0206 xx 14 + 0.7634 xx 0 - 0.3443 xx 0 + 0.2221 xx 1 + 0.4429 xx 1 - 0.1959 xx 1 ~~ $dw`</p>
<p>We can now back-solve for `p`: `p = e^($dw)/(1 + e^($dw)) ~~ $dp`. The chance such an individual will receive a callback is about 8.35%.</p>""")

ctl = """$w = -2.7162 - 0.4364 + 0.0206*14 + 0.2221 - 0.1959
$p = exp($w)/(1 + exp($w))
$ww = $w + 0.4429
$pw = exp($ww)/(1 + exp($ww))
$dw = prettyreal($w,4,"")
$dp = prettyreal($p,4,"")
""" + num(0, "$w", 0.001, "$dw") + num(1, "$p", 0.0005, "$dp") + exact(2, 12) + exact(3, 18) + num(4, 50, 1.5, "50 (18 is 50% more than 12)")
write("9.5", "example_9.32_callback_probability_black_male.txt", "Example 9.32, Resume callbacks: comparing applicants perceived as White and Black", "Example",
"""- Five parts, equally weighted: the right side of the model equation
  and the probability for the applicant perceived as Black (otherwise
  the same as Example 9.31), the average number of applications needed
  for one callback for each applicant (whole numbers: 12 and 18), and
  how many percent more applications the second applicant needs
  (50, accepted within 1.5 so 51 from unrounded values counts).
- Right side within 0.001 (key -2.8380), probability within 0.0005
  (key 0.0553, as in the book).""",
"number,number,number,number,number",
ctl,
RESUME + "\n" + TABLE + """
<p>In Example 9.31, the model gave a callback probability of 0.0835 for a job in Chicago where the candidate lists 14 years experience, no honors, no military experience, includes an email address, and has a first name that implies they are a White male. Compute the probability of a callback for an individual with a name commonly inferred to be from a Black male but who otherwise has the same characteristics. Round to four decimal places.</p>

<p>Value of the right side of the model equation: [AB0]</p>

<p>Probability of a callback: [AB1]</p>

<p>On average, about how many jobs would each applicant need to apply to in order to receive one callback? (Use 1 divided by the probability, rounded to the nearest whole number.)</p>
<p>Applicant perceived as White (probability 0.0835): [AB2] &nbsp; Applicant perceived as Black: [AB3]</p>

<p>Using your whole numbers, the applicant perceived as Black needs to apply to about [AB4]% more employers.</p>""",
"""<p>We complete the same steps as in Example 9.31, where the only difference is that the indicator variable `text(race)_(text(white))` takes the value 0:</p>
<p>`log_e(p/(1 - p)) = -2.7162 - 0.4364 + 0.0206 xx 14 + 0.2221 + 0.4429 xx 0 - 0.1959 ~~ $dw`, so `p = e^($dw)/(1 + e^($dw)) ~~ $dp`.</p>
<p>In practical terms, an individual perceived as White based on their first name would need to apply to `1/0.0835 ~~ 12` jobs on average to receive a callback, while an individual perceived as Black based on their first name would need to apply to `1/0.0553 ~~ 18` jobs on average to receive a callback. That is, applicants who are perceived as Black need to apply to 50% more employers to receive a callback than someone who is perceived as White based on their first name for jobs like those in the study.</p>""")

write("9.5", "example_9.33_discrimination_in_groups_of_different_sizes.txt", "Example 9.33, Discrimination between groups of different sizes", "Example",
"""- Seven parts, equally weighted, following the book's solution: for
  100 men, the number of women among the 500 reviewers, how many are
  biased, and the percent of reviewers who are biased; the same three
  for 100 women; then who experiences more discrimination (drop-down).
- Counts exact; percents within 0.01.""",
"number,number,number,number,number,number,choices",
exact(0, 100) + exact(1, 10) + num(2, 2, 0.01) + exact(3, 400) + exact(4, 40) + num(5, 8, 0.01)
+ sel(6, 'array("Women","Men","Neither; both experience the same amount of discrimination")', 0),
"""<p>Let&rsquo;s consider a sex-imbalanced company that consists of 20% women and 80% men, and we&rsquo;ll suppose that the company is very large, consisting of perhaps 20,000 employees. Suppose when someone goes up for promotion at this company, 5 of their colleagues are randomly chosen to provide feedback on their work.</p>
<p>Now let&rsquo;s imagine that 10% of the people in the company are prejudiced against the other sex. That is, 10% of men are prejudiced against women, and similarly, 10% of women are prejudiced against men.</p>
<p>Who is discriminated against more at the company, men or women?</p>

<p>Suppose 100 men have gone up for promotion, so 500 colleagues are chosen to give feedback.<br/>
About how many of these 500 colleagues are women? [AB0]<br/>
About how many of those women are biased against the man they are reviewing? [AB1]<br/>
What percent of the 500 colleagues are biased against the men? [AB2]%</p>

<p>Now suppose 100 women have gone up for promotion, again with 500 colleagues giving feedback.<br/>
About how many of these 500 colleagues are men? [AB3]<br/>
About how many of those men are biased against the woman they are reviewing? [AB4]<br/>
What percent of the 500 colleagues are biased against the women? [AB5]%</p>

<p>Who is discriminated against more? [AB6]</p>""",
"""<p>Let&rsquo;s suppose we took 100 men who have gone up for promotion in the past few years. For these men, `5 xx 100 = 500` random colleagues will be tapped for their feedback, of which about 20% will be women (100 women). Of these 100 women, 10 are expected to be biased against the man they are reviewing. Then, of the 500 colleagues reviewing them, men will experience discrimination by about 2% of their colleagues when they go up for promotion.</p>
<p>Let&rsquo;s do a similar calculation for 100 women who have gone up for promotion in the last few years. They will also have 500 random colleagues providing feedback, of which about 400 (80%) will be men. Of these 400 men, about 40 (10%) hold a bias against women. Of the 500 colleagues providing feedback on the promotion packet for these women, 8% of the colleagues hold a bias against the women.</p>
<p>Even when each group has the same degree of prejudice against the other, the smaller group experiences the negative effects more frequently.</p>""")

setup("9.5", "Introduction to logistic regression", "ch_regr_mult_and_log/HTML/9-5-introduction-to-logistic-regression.html",
 [("Example 9.29", "Honors-only model: callback probabilities"),
  ("Example 9.30", "Was race a meaningful factor?"),
  ("Example 9.31", "Callback probability, applicant perceived as White"),
  ("Example 9.32", "Same applicant perceived as Black; 12 vs. 18"),
  ("Example 9.33", "Discrimination between groups of different sizes")],
 "The section has five Examples and no Guided Practices; all five are\nconverted. Only 9.29 needs an image (logitTransformationFigureHoriz.png).")
print("done")
