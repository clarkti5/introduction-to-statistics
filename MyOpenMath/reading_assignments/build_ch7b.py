import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oi_reading_lib import setup
from oi_q import Q
E, G = "Example", "Guided Practice"
def T(rows, head=None):
    s = '<table style="border-collapse:collapse; margin:0.5em auto;">\n'
    if head: s += "<tr>" + "".join(f'<th style="padding:0.2em 0.7em;">{h}</th>' for h in head) + "</tr>\n"
    for r in rows: s += "<tr>" + "".join(f'<td style="padding:0.2em 0.7em; text-align:center;">{c}</td>' for c in r) + "</tr>\n"
    return s + "</table>"
def IMG(v): return f'<p style="text-align:center;">${v}</p>'
DEC = ["Reject H₀","Do not reject H₀"]
TSOFT = "<p>Use software (such as GeoGebra&rsquo;s probability calculator) for the `t`- and `F`-distributions.</p>"
ABOUT_T = ("- t-distribution conventions as in the Chapter 7 exercises: t* from software\n  (within 0.01), SE to four decimal places, T to two decimal places (within\n"
           "  0.01), two-sided p-values to four decimal places (within 0.002).")
ABOUT_HYP2 = ("- Two-sample hypotheses as in the Chapter 6-7 exercises: symbol drop-downs\n  with numbered groups (p₁ − p₂, p̂₁ − p̂₂, μ₁ − μ₂, x̄₁ − x̄₂); the Question\n"
              "  Text says which group is 1 and which is 2.")
TWO_SE = "<p>For two independent samples, `SE = sqrt(s_1^2/n_1 + s_2^2/n_2)`, and the `t`-distribution uses `df` = the smaller of `n_1 - 1` and `n_2 - 1`.</p>"

# ======================= 7.3 =======================
S = "7.3"
I_ESC = ("stemCellTherapyForHearts.png","esc","Two histograms of the change in heart pumping function. Embryonic stem cell group (9 sheep): values from about -5% to 15%. Control group (9 sheep): values from about -10% to 2%. Neither shows clear outliers.")
ESC = ("<p>Does treatment using embryonic stem cells (ESCs) help improve heart function following a heart attack? Sheep that had a heart attack were randomly assigned to the ESC or control group, and the change in their hearts&rsquo; pumping capacity (percent) was measured.</p>\n"
       + T([["ESCs","9","3.50","5.17"],["control","9","&minus;4.33","2.76"]],["","`n`","`bar(x)`","`s`"]))
q=Q(); a=q.mc(["The sheep were randomized into the groups, so independence within and between groups is satisfied.","Both groups have at least 30 sheep.","The two groups have the same sample size.","The ESC group is more variable."],0)
b=q.sel(["Yes: neither histogram shows clear outliers","No: the ESC group is more variable, so normality fails","No: the samples are too small for any inference"],0); c=q.sel(["Yes","No"],0)
q.write(S,"example_7.21_stem_cells_conditions.txt","Example 7.21, Stem cells in sheep: can we use the t-distribution?",E,
 "- Three parts, equally weighted: independence (multiple choice),\n  normality (drop-down with the reasoning built in), and the decision.",
 ESC+IMG("esc")+f"\n<p>Can the `t`-distribution be used to make inference using the point estimate `bar(x)_(esc) - bar(x)_(control) = 7.83`? (With samples under 30, check for clear outliers.)</p>\n\n<p>Independence:<br/>{a}</p>\n<p>Normality: {b}</p>\n<p>Can we use the `t`-distribution? {c}</p>",
 "<p>First, we check for independence. Because the sheep were randomized into the groups, independence within and between groups is satisfied. The histograms do not reveal any clear outliers in either group. (The ESC group does look a bit more variable, but this is not the same as having clear outliers.) With both conditions met, we can use the `t`-distribution to model the difference of sample means.</p>",
 images=[I_ESC])

SUBJ_E = ["the average change in heart pumping function due to ESCs, for sheep like those in the study","the difference in sample means for these 18 sheep","the change in heart pumping function for 95% of sheep"]
q=Q(); se=q.num("sqrt(5.17^2/9+2.76^2/9)",0.0001,"0.9535 → sqrt(5.17²/9 + 2.76²/9) ≈ 1.9535".split(" → ")[1]); df=q.exact(8); t=q.num(2.3060,0.01,"2.3060")
lo=q.num(3.3252,0.001); hi=q.num(12.3348,0.001); it=q.ci(95,SUBJ_E,3.3252,12.3348)
q.write(S,"example_7.22_stem_cells_95_ci.txt","Example 7.22, Stem cells in sheep: a 95% confidence interval",E,
 "- Eight parts, equally weighted: SE, df, t*, the bounds, and the fill-in\n  interpretation. Key (3.3252, 12.3348); the book's (3.32, 12.34) also\n  counts.\n"+ABOUT_T,
 ESC+TWO_SE+TSOFT+f"<p>Calculate a 95% confidence interval for the effect of ESCs on the change in heart pumping capacity, using the point estimate `bar(x)_(esc) - bar(x)_(control) = 7.83`. Round to four decimal places.</p>\n\n<p>`SE` = {se}</p>\n<p>`df` = {df}</p>\n<p>`t^**` = {t}</p>\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n{it}",
 "<p>`SE = sqrt(5.17^2/9 + 2.76^2/9) ~~ 1.95`. Using `df = 8`, the critical value is `t^**_(8) ~~ 2.31` for a 95% confidence interval. The interval is `7.83 +- 2.306 xx 1.9535 -> (3.3252, 12.3348)`. We are 95% confident that embryonic stem cells improve the heart&rsquo;s pumping function in sheep that have suffered a heart attack by 3.32% to 12.34%.</p>")

BIRTH = ("<p>The <code>ncbirths</code> data set is a random sample of 150 cases of mothers and their newborns in North Carolina over a year. Summary statistics of birth weight (pounds):</p>\n"
         + T([["mean","6.78","7.18"],["st. dev.","1.43","1.60"],["samp. size","50","100"]],["","smoker","nonsmoker"]))
q=Q(); h=q.hyp(0,0.0001,None,2,True)
q.write(S,"example_7.23_birth_weight_hypotheses.txt","Example 7.23, Smoking and birth weight: hypotheses",E,"- Six parts, equally weighted.\n"+ABOUT_HYP2,
 BIRTH+f"<p>Set up appropriate hypotheses to evaluate whether there is a relationship between a mother smoking and average birth weight. Let group 1 be non-smoking mothers and group 2 be mothers who smoked.</p>\n\n{h}",
 "<p>The null hypothesis represents the case of no difference between the groups: there is no difference in average birth weight for newborns from mothers who did and did not smoke, `mu_1 - mu_2 = 0`. The alternative: there is some difference, `mu_1 - mu_2 != 0`.</p>")

q=Q(); p=q.pe(0.40,0.0001,None,3,True); se=q.rng(0.2579,0.26,"sqrt(1.60²/100 + 1.43²/50) ≈ 0.2579")
q.write(S,"guided_practice_7.24_birth_weight_estimate_and_se.txt","Guided Practice 7.24, Smoking and birth weight: point estimate and SE",G,
 "- Three parts, equally weighted: the point estimate (symbol x̄₁ − x̄₂, value)\n  and SE (accepts 0.2579 and the book's 0.26).",
 BIRTH+TWO_SE+f"<p>Let group 1 be non-smoking mothers and group 2 be mothers who smoked. What is the point estimate of the population difference, and what is its standard error? Round to four decimal places.</p>\n\n{p}\n<p>`SE` = {se}</p>",
 "<p>(a) The difference in sample means is an appropriate point estimate: `bar(x)_1 - bar(x)_2 = 7.18 - 6.78 = 0.40`. (b) `SE = sqrt(s_1^2/n_1 + s_2^2/n_2) = sqrt(1.60^2/100 + 1.43^2/50) ~~ 0.26`.</p>")

q=Q(); t=q.rng(1.54,1.55,"0.40/0.26 ≈ 1.54 (1.55 with SE = 0.2579)"); df=q.exact(49); pv=q.rng(0.1273,0.135,"0.1273 to 0.1300 with software (the book: 0.135)"); d=q.sel(DEC,1)
cc=q.mc(["There is insufficient evidence to say there is a difference in average birth weight between newborns of North Carolina mothers who did and did not smoke.","There is strong evidence that smoking lowers average birth weight.","There is strong evidence that smoking raises average birth weight.","The data prove smoking has no effect on birth weight."],0,shuffle=False)
q.write(S,"example_7.25_birth_weight_test.txt","Example 7.25, Smoking and birth weight: the test",E,
 "- Five parts, equally weighted: T (accepts 1.54, from SE = 0.26, and\n  1.55), df, the p-value (accepts 0.1273 through the book's 0.135), the\n  decision, and the conclusion.\n"+ABOUT_T,
 BIRTH+TWO_SE+TSOFT+f"<p>Complete the test of `H_0: mu_1 - mu_2 = 0` against `H_A: mu_1 - mu_2 != 0` (group 1 non-smoking, group 2 smoking), using `bar(x)_1 - bar(x)_2 = 0.40`, `SE = 0.26`, and `alpha = 0.05`. Round to four decimal places, except T (two).</p>\n\n<p>`T` = {t}</p>\n<p>`df` = {df}</p>\n<p>p-value: {pv}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>`T = (0.40 - 0)/0.26 ~~ 1.54`. We&rsquo;ll use the smaller of `n_1 - 1 = 99` and `n_2 - 1 = 49` as the degrees of freedom: `df = 49`. Using software, the one tail area is about 0.065; doubling gives the p-value, about 0.13. The p-value is larger than the significance value, 0.05, so we do not reject the null hypothesis. There is insufficient evidence to say there is a difference in average birth weight of newborns from North Carolina mothers who did smoke during pregnancy and newborns from North Carolina mothers who did not smoke during pregnancy.</p>")

q=Q(); a=q.mc(["There may be a difference that we did not detect; if so, we made a Type 2 Error.","We made a Type 1 Error.","Smoking must be harmless.","The test was done incorrectly."],0)
q.write(S,"guided_practice_7.26_failing_to_reject.txt","Guided Practice 7.26, How could we fail to reject?",G,"- One multiple-choice part.",
 f"<p>Much research suggests smoking is harmful during pregnancy, yet in Example 7.25 we failed to reject `H_0` of no difference in average birth weight. How could this happen?<br/>{a}</p>",
 "<p>It is possible that there is a difference but we did not detect it. If there is a difference, we made a Type 2 Error.</p>")

q=Q(); a=q.mc(["Collect more data: larger samples give a better chance of detecting a difference if one exists.","Use a smaller significance level.","Collect less data.","Use a one-sided test after seeing the data."],0)
q.write(S,"guided_practice_7.27_more_likely_to_detect.txt","Guided Practice 7.27, How to detect a difference",G,"- One multiple-choice part.",
 f"<p>If we made a Type 2 Error in the birth weight study and there is a difference, what could we have done differently in data collection to be more likely to detect it?<br/>{a}</p>",
 "<p>We could have collected more data. If the sample sizes are larger, we tend to have a better shot at finding a difference if one exists. In fact, this is exactly what we would find if we examined a larger data set!</p>")

EXAM = ("<p>A teacher gave two versions of an exam, A and B, shuffling the exams before handing them out so each student was randomly given a version. Summary statistics of the scores:</p>\n"
        + T([["A","30","79.4","14","45","100"],["B","27","74.1","20","32","100"]],["Version","`n`","`bar(x)`","`s`","min","max"]))
q=Q(); h=q.hyp(0,0.0001,None,2,True)
q.write(S,"guided_practice_7.28_exam_versions_hypotheses.txt","Guided Practice 7.28, Two exam versions: hypotheses",G,"- Six parts, equally weighted.\n"+ABOUT_HYP2,
 EXAM+f"<p>Construct hypotheses to evaluate whether the observed difference in sample means, `bar(x)_A - bar(x)_B = 5.3`, is due to chance. Let group 1 be version A and group 2 be version B.</p>\n\n{h}",
 "<p>`H_0`: the exams are equally difficult, on average: `mu_1 - mu_2 = 0`. `H_A`: one exam was more difficult than the other, on average: `mu_1 - mu_2 != 0`.</p>")

q=Q(); a=q.mc(["The exams were shuffled, so the version was randomly assigned and independence within and between groups is satisfied.","The two groups have similar sizes.","Each group has at least 30 students.","The exams were graded by the same teacher."],0)
b=q.sel(["No: the data are roughly symmetric and the min/max values show no outliers of concern","Yes: the minimum scores are outliers","Yes: the maximum scores of 100 are outliers"],0)
q.write(S,"guided_practice_7.29_exam_versions_conditions.txt","Guided Practice 7.29, Two exam versions: conditions",G,"- Two parts, equally weighted: independence (multiple choice) and outliers\n  (drop-down with the reasoning built in).",
 EXAM+f"<p>To evaluate the hypotheses using the `t`-distribution, we must first verify conditions.</p>\n\n<p>Does it seem reasonable that the scores are independent?<br/>{a}</p>\n\n<p>Any concerns about outliers? {b}</p>",
 "<p>(a) Since the exams were shuffled, the &ldquo;treatment&rdquo; in this case was randomly assigned, so independence within and between groups is satisfied. (b) The summary statistics suggest the data are roughly symmetric about the mean, and the min/max values don&rsquo;t suggest any outliers of concern.</p>")

q=Q(); pv=q.num(0.2612,0.002,"0.2606 from T = 1.15 (0.2618 unrounded; the book: 0.26)"); d=q.sel(DEC,1)
cc=q.mc(["The data do not convincingly show that one exam version is more difficult than the other, so the teacher should not add points to the Version B scores.","The data show version B was more difficult, so the teacher should add points to version B.","The data show version A was more difficult.","The data prove the versions are equally difficult."],0,shuffle=False)
q.write(S,"example_7.30_exam_versions_p_value.txt","Example 7.30, Two exam versions: the p-value and conclusion",E,
 "- Three parts, equally weighted: the p-value (within 0.002), the decision\n  at alpha = 0.01, and the conclusion.\n"+ABOUT_T,
 EXAM+TSOFT+f"<p>For `H_0: mu_1 - mu_2 = 0` versus `H_A: mu_1 - mu_2 != 0` (group 1 version A, group 2 version B), the test statistic is `T = 1.15` with `df = 26`. The teacher chose `alpha = 0.01`. Identify the p-value and provide a conclusion. Round to four decimal places.</p>\n\n<p>p-value: {pv}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>Using software, we can find the one-tail area (about 0.13) and then double this value to get the two-tail area, which is the p-value: about 0.26. Since the p-value is larger than `alpha = 0.01`, we do not reject the null hypothesis. That is, the data do not convincingly show that one exam version is more difficult than the other, and the teacher should not be convinced that she should add points to the Version B exam scores.</p>")

setup(S,"Difference of two means","ch_inference_for_means/HTML/7-3-difference-of-two-means.html",
 [("Example 7.21","Stem cells: conditions"),("Example 7.22","Stem cells: 95% CI"),("Example 7.23","Birth weight: hypotheses"),("Guided Practice 7.24","Birth weight: estimate and SE"),
  ("Example 7.25","Birth weight: the test"),("Guided Practice 7.26","How could we fail to reject?"),("Guided Practice 7.27","How to detect a difference"),
  ("Guided Practice 7.28","Exam versions: hypotheses"),("Guided Practice 7.29","Exam versions: conditions"),("Example 7.30","Exam versions: p-value")],
 "All 10 items fit one reading assignment. Example 7.23, GP 7.24, and\nExample 7.25 make one Prepare-Check-Calculate-Conclude test, split the way\nthe book splits it (as do GP 7.28, GP 7.29, and Example 7.30).")

# ======================= 7.4 =======================
S = "7.4"
BP = ("<p>A pharmaceutical company has developed a new drug for lowering blood pressure and is preparing a clinical trial. They recruit people who are taking a particular standard blood pressure medication; people in the control group will continue to take their current medication. "
      "Previous studies suggest the standard deviation of patients&rsquo; systolic blood pressures will be about 12 mmHg, with a roughly symmetric distribution.</p>")
POWER = "<p>The <em>power</em> of a test is the probability of rejecting `H_0` when the alternative is true. For large samples, the difference in sample means is approximately normal, so we can use the normal distribution (with software) in place of the `t`-distribution.</p>"
q=Q(); h=q.hyp(0,0.0001,None,2,True)
q.write(S,"example_7.31_blood_pressure_hypotheses.txt","Example 7.31, A blood pressure trial: hypotheses",E,"- Six parts, equally weighted.\n"+ABOUT_HYP2,
 BP+f"<p>Write down the hypotheses for a two-sided hypothesis test in this context. Let group 1 be the treatment (new drug) group and group 2 be the control group.</p>\n\n{h}",
 "<p>Generally, clinical trials use a two-sided alternative hypothesis: `H_0`: The new drug performs exactly as well as the standard medication, `mu_1 - mu_2 = 0`. `H_A`: The new drug&rsquo;s performance differs from the standard medication, `mu_1 - mu_2 != 0`.</p>")

q=Q(); se=q.rng(1.6971,1.70,"sqrt(12²/100 + 12²/100) ≈ 1.6971")
q.write(S,"example_7.32_blood_pressure_se.txt","Example 7.32, A blood pressure trial: the standard error",E,"- One part (four decimal places; accepts 1.6971 and the book's 1.70).",
 BP+TWO_SE.replace(", and the `t`-distribution uses `df` = the smaller of `n_1 - 1` and `n_2 - 1`","")+f"<p>If we had 100 patients per group, what would be the approximate standard error for `bar(x)_(trmt) - bar(x)_(ctrl)`? Round to four decimal places. {se}</p>",
 "<p>`SE = sqrt(s_(trmt)^2/n_(trmt) + s_(ctrl)^2/n_(ctrl)) = sqrt(12^2/100 + 12^2/100) ~~ 1.70`. This may be an imperfect estimate, since the standard deviation estimate we used may not be perfectly correct for this group of patients. However, it is sufficient for our purposes.</p>")

q=Q(); a=q.mc(["Approximately normal, with mean 0 and standard deviation (standard error) about 1.70","Approximately normal, with mean −3 and standard deviation 1.70","Strongly right skewed, with mean 0","A t-distribution with 2 degrees of freedom"],0)
q.write(S,"example_7.33_blood_pressure_null_distribution.txt","Example 7.33, A blood pressure trial: the null distribution",E,"- One multiple-choice part.",
 BP+f"<p>With 100 patients per group, the standard error of `bar(x)_(trmt) - bar(x)_(ctrl)` is about 1.70 and the degrees of freedom are greater than 30. What does the null distribution of `bar(x)_(trmt) - bar(x)_(ctrl)` look like?<br/>{a}</p>",
 "<p>The degrees of freedom are greater than 30, so the distribution of `bar(x)_(trmt) - bar(x)_(ctrl)` will be approximately normal. The standard deviation of this distribution (the standard error) would be about 1.70, and under the null hypothesis, its mean would be 0.</p>")

q=Q(); lo=q.rng(-3.3262,-3.332,"-1.96 × 1.70 ≈ -3.332"); hi=q.rng(3.3262,3.332,"1.96 × 1.70 ≈ 3.332")
q.write(S,"example_7.34_blood_pressure_rejection_regions.txt","Example 7.34, A blood pressure trial: rejection regions",E,
 "- Two parts, equally weighted: the boundaries (accepts ±3.3262, from the\n  unrounded SE and z*, through the book's ±3.332).",
 BP+f"<p>The null distribution of `bar(x)_(trmt) - bar(x)_(ctrl)` is approximately normal with mean 0 and standard error about 1.70. For `alpha = 0.05`, we would reject `H_0` if the difference is in the lower 2.5% or upper 2.5% tail. Find the boundaries of the rejection regions (three decimal places).</p>\n\n<p>Reject `H_0` if the difference is smaller than {lo} or larger than {hi}.</p>",
 "<p>Lower 2.5%: for the normal model, this is 1.96 standard errors below 0, so any difference smaller than `-1.96 xx 1.70 = -3.332` mmHg. Upper 2.5%: any difference larger than `1.96 xx 1.70 = 3.332` mmHg.</p>")

q=Q(); z=q.rng(-0.19,-0.20,"(-3.332 - (-3))/1.70 ≈ -0.20"); pw=q.rng(0.4207,0.4238,"about 0.42")
q.write(S,"example_7.35_blood_pressure_power_n100.txt","Example 7.35, A blood pressure trial: power with 100 per group",E,
 "- Two parts, equally weighted: Z (accepts -0.19 through the book's -0.20)\n  and the power (accepts 0.4207, from Z = -0.20, through 0.4238).",
 BP+POWER+f"<p>Suppose we use 100 patients per group (`SE ~~ 1.70`; reject `H_0` if the difference is below &minus;3.332 or above 3.332), and the new drug actually reduces blood pressure by an additional 3 mmHg relative to the standard medication. Then `bar(x)_(trmt) - bar(x)_(ctrl)` is approximately normal with mean &minus;3 and standard deviation 1.70. What is the probability that we detect a drop, i.e. that the difference falls below &minus;3.332? Round Z to two decimal places and the probability to four.</p>\n\n<p>`Z` = {z}</p>\n<p>Power: {pw}</p>",
 "<p>Before we even do any calculations, notice that if `bar(x)_(trmt) - bar(x)_(ctrl) = -3` mmHg, there wouldn&rsquo;t even be sufficient evidence to reject `H_0`. That&rsquo;s not a good sign. We need the probability that `x &lt; -3.332` for a normal distribution with mean &minus;3 and standard deviation 1.7: `Z = (-3.332 - (-3))/1.7 ~~ -0.20 -> 0.42`. The power for the test is about 42% when `mu_(trmt) - mu_(ctrl) = -3` and each group has a sample size of 100.</p>")

q=Q(); se=q.rng(0.7589,0.76,"sqrt(12²/500 + 12²/500) ≈ 0.7589"); c=q.rng(1.4875,1.49,"1.96 × 0.76 ≈ 1.49"); z=q.num(1.99,0.01,"(-1.49 - (-3))/0.76 ≈ 1.99"); pw=q.rng(0.9767,0.9769,"about 0.977")
q.write(S,"guided_practice_7.36_blood_pressure_power_n500.txt","Guided Practice 7.36, A blood pressure trial: power with 500 per group",G,
 "- Four parts, equally weighted: SE (accepts 0.7589 and the book's 0.76),\n  the rejection boundary (1.4875 to 1.49), Z (within 0.01), and the power\n  (0.9767 to 0.9769).",
 BP+POWER+f"<p>Calculate the power to detect a change of &minus;3 mmHg when using a sample size of 500 per group, with `alpha = 0.05`. Round to four decimal places, except Z (two).</p>\n\n<p>Standard error: {se}</p>\n<p>The rejection regions are below `-c` and above `c`, where `c` = {c}</p>\n<p>If `mu_(trmt) - mu_(ctrl) = -3`, the Z-score of the boundary `-c` is `Z` = {z}</p>\n<p>Power (probability of rejecting `H_0`): {pw}</p>",
 "<p>(a) The standard error is `SE = sqrt(12^2/500 + 12^2/500) ~~ 0.76`. (b) & (c) The rejection regions are the areas outside `+-0.76 xx 1.96 = +-1.49`. (d) The alternative distribution, where `mu_(trmt) - mu_(ctrl) = -3`, is normal with mean &minus;3 and standard deviation 0.76. We compute the Z-score and find the tail area: `Z = (-1.49 - (-3))/0.76 ~~ 1.99 -> 0.977`. With 500 patients per group, we would be about 97.7% sure (or more) that we&rsquo;d detect any effects that are at least 3 mmHg in size.</p>")

q=Q(); z=q.num(0.84,0.01,"0.84 (software: 0.8416)"); m=q.num(2.8,0.01,"0.84 + 1.96 = 2.8"); n=q.rng(251,252,"251 (252 with software z-values)")
q.write(S,"example_7.37_blood_pressure_sample_size_80_power.txt","Example 7.37, A blood pressure trial: sample size for 80% power",E,
 "- Three parts, equally weighted: the Z-score for 80% (within 0.01), the\n  number of standard errors between the centers (within 0.01), and n per\n  group (251 with the book's 0.84 and 1.96; 252 with software values;\n  both accepted).",
 BP+POWER+f"<p>What sample size per group will lead to a power of 80% for detecting a 3 mmHg difference, using `alpha = 0.05`? The rejection region extends `1.96 xx SE` from the center of the null distribution, and for 80% power the alternative distribution&rsquo;s center must be another `Z xx SE` beyond that, where `Z` cuts off a lower tail of 80%.</p>\n\n<p>`Z` for a lower tail of 80% (two decimal places): {z}</p>\n<p>The centers must be `Z + 1.96 =` {m} standard errors apart.</p>\n<p>Solve `3 = (Z + 1.96) xx sqrt(12^2/n + 12^2/n)` for `n`, rounding up: {n} patients per group</p>",
 "<p>For a moderately large sample size per group, the Z-score for a lower tail of 80% would be about `Z = 0.84`. The rejection region extends `1.96 xx SE` from the center of the null distribution, so the target distance between the centers is `0.84 xx SE + 1.96 xx SE = 2.8 xx SE`. We want this distance to equal the minimum effect size of interest, 3 mmHg:</p>\n<p>`3 = 2.8 xx sqrt(12^2/n + 12^2/n) -> n = 2.8^2/3^2 xx (12^2 + 12^2) = 250.88`</p>\n<p>We should target 251 patients per group in order to achieve 80% power at the 0.05 significance level for this context.</p>")

q=Q(); z=q.num(1.28,0.01,"1.2816"); c=q.num(2.58,0.01,"2.5758"); m=q.num(3.86,0.01,"1.28 + 2.58 = 3.86")
q.write(S,"guided_practice_7.38_power_90_alpha_01.txt","Guided Practice 7.38, Separation for 90% power at alpha = 0.01",G,"- Three parts, equally weighted (within 0.01).",
 POWER+f"<p>Suppose the targeted power was 90% and we were using `alpha = 0.01`. How many standard errors should separate the centers of the null and alternative distributions, where the alternative distribution is centered at the minimum effect size of interest? Use software; round to two decimal places.</p>\n\n<p>`Z` with 90% of the distribution below it: {z}</p>\n<p>Rejection-region cutoff for `alpha = 0.01` (in standard errors): {c}</p>\n<p>Number of standard errors between the centers: {m}</p>",
 "<p>First, find the Z-score such that 90% of the distribution is below it: `Z = 1.28`. Next, find the cutoffs for the rejection regions: `+-2.58`. Then the difference in centers should be about `1.28 xx SE + 2.58 xx SE = 3.86 xx SE`.</p>")

q=Q(); a=q.mc(["Any risk to patients in the study, the cost of enrolling more patients, and the downside of not detecting an effect of interest","Only the significance level","Only the sample mean","Whatever gives the smallest p-value"],0)
q.write(S,"guided_practice_7.39_choosing_power.txt","Guided Practice 7.39, What should the power be?",G,"- One multiple-choice part (the book says answers will vary; the key is its list).",
 f"<p>What are some considerations that are important in determining what the power should be for an experiment?<br/>{a}</p>",
 "<p>Answers will vary, but here are a few important considerations: whether there is any risk to patients in the study; the cost of enrolling more patients; the potential downside of not detecting an effect of interest.</p>")

setup(S,"Power calculations for a difference of means","ch_inference_for_means/HTML/7-4-power-calculations-for-a-difference-of-means.html",
 [("Example 7.31","Blood pressure trial: hypotheses"),("Example 7.32","SE with 100 per group"),("Example 7.33","The null distribution"),("Example 7.34","Rejection regions"),
  ("Example 7.35","Power with 100 per group"),("Guided Practice 7.36","Power with 500 per group"),("Example 7.37","Sample size for 80% power"),
  ("Guided Practice 7.38","Separation for 90% power, alpha 0.01"),("Guided Practice 7.39","What should the power be?")],
 "All 9 items fit one reading assignment; they build one running example.\nWhere the book rounds SE, z*, or Z, answers accept the range from the\nbook's value to the unrounded software value.")

# ======================= 7.5 =======================
S = "7.5"
I_TOY = ("toyANOVA.png","toy","Side-by-side dot plots of six groups. Groups I, II, and III: widely scattered values from about -1 to 4.5 with similar centers. Groups IV, V, and VI: tightly clustered values, with group V centered noticeably higher (around 2.2) than IV and VI.")
I_BOX = ("classDataSBSBoxPlot.png","lectures","Side-by-side box plots of midterm scores for lectures A, B, and C: roughly symmetric, similar spreads, medians near 73, 72, and 81, no noticeable outliers.")
BB = ("<p>The <code>bat18</code> data set has 429 Major League Baseball players from 2018, each with at least 100 at bats. On-base percentage (OBP) is roughly the fraction of times a player gets on base or hits a home run. Players are grouped by position: outfield (OF), infield (IF), and catcher (C).</p>\n"
      + T([["Sample size (`n_i`)","160","205","64"],["Sample mean (`bar(x)_i`)","0.320","0.318","0.302"],["Sample SD (`s_i`)","0.043","0.038","0.038"]],["","OF","IF","C"]))
LEC = ("<p>A statistics department runs three lectures (A, B, and C) of an introductory statistics course in the same semester. First midterm scores:</p>\n"
       + T([["`n_i`","58","55","51"],["`bar(x)_i`","75.1","72.0","78.9"],["`s_i`","13.9","13.8","13.1"]],["Class `i`","A","B","C"]))
q=Q(); a=q.mc(["H₀: the average score is identical in all lectures (μ_A = μ_B = μ_C). Hₐ: the average score varies by class.","H₀: the average scores all differ. Hₐ: they are all equal.","H₀: μ_A = μ_B. Hₐ: μ_B = μ_C.","H₀: the sample means are equal. Hₐ: the sample means differ."],0)
q.write(S,"example_7.40_three_lectures_hypotheses.txt","Example 7.40, Three lectures: hypotheses",E,"- One multiple-choice part.",
 "<p>A statistics department runs three lectures (A, B, and C) of an introductory statistics course. We might like to determine whether there are statistically significant differences in first exam scores in these three classes.</p>"+f"<p>Which hypotheses are appropriate?<br/>{a}</p>",
 "<p>`H_0`: The average score is identical in all lectures. Any observed difference is due to chance. Notationally, `mu_A = mu_B = mu_C`. `H_A`: The average score varies by class. We would reject the null hypothesis in favor of the alternative hypothesis if there were larger differences among the class averages than what we might expect from chance alone.</p>")

q=Q(); a=q.sel(["No, it is hard to tell: the data within each group are very volatile relative to differences in the centers","Yes, the differences are clearly real"],0); b=q.sel(["Yes, the differences appear real: they are large relative to the variability within each group","No, they appear to be due to chance"],0); c=q.sel(["group V","group IV","group VI"],0)
q.write(S,"example_7.41_toy_anova_by_eye.txt","Example 7.41, Can we see the differences by eye?",E,"- Three parts, equally weighted (drop-downs).",
 IMG("toy")+f"\n<p>Compare groups I, II, and III. Can you visually determine if the differences in the group centers are due to chance or not? {a}</p>\n<p>Now compare groups IV, V, and VI. Do these differences appear to be due to chance? {b}</p>\n<p>Which group appears to have the highest mean among IV, V, and VI? {c}</p>",
 "<p>Any real difference in the means of groups I, II, and III is difficult to discern, because the data within each group are very volatile relative to any differences in the average outcome. On the other hand, it appears there are differences in the centers of groups IV, V, and VI. For instance, group V appears to have a higher mean than that of the other two groups. The differences in the groups&rsquo; centers are noticeable because those differences are large relative to the variability in the individual observations within each group.</p>",
 images=[I_TOY])

q=Q(); a=q.mc(["H₀: the average on-base percentage is equal across the three positions. Hₐ: the average on-base percentage varies across some (or all) groups.","H₀: the average on-base percentage differs across all three positions. Hₐ: it is equal.","H₀: outfielders have the highest on-base percentage. Hₐ: catchers do.","H₀: the sample means are equal. Hₐ: they differ."],0)
q.write(S,"guided_practice_7.42_baseball_hypotheses.txt","Guided Practice 7.42, Baseball positions: hypotheses in plain language",G,"- One multiple-choice part.",
 BB+f"<p>The null hypothesis under consideration is `mu_(OF) = mu_(IF) = mu_(C)`. Which states the null and alternative hypotheses in plain language?<br/>{a}</p>",
 "<p>`H_0`: The average on-base percentage is equal across the three positions. `H_A`: The average on-base percentage varies across some (or all) groups.</p>")

q=Q(); a=q.num(0.320,0.0001,"0.320")
q.write(S,"example_7.43_outfielder_point_estimate.txt","Example 7.43, A point estimate for outfielders",E,"- One part (exact, within 0.0001).",
 BB+f"<p>What would be an appropriate point estimate of the on-base percentage by outfielders, `mu_(OF)`? {a}</p>",
 "<p>A good estimate of the on-base percentage by outfielders would be the sample average of OBP for just those players whose position is outfield: `bar(x)_(OF) = 0.320`.</p>")

q=Q(); a=q.mc(["Picking the groups to compare after inspecting the data (data snooping) inflates the Type 1 Error rate.","The catcher sample is too small for any test.","The difference between catchers and outfielders is too small to test.","A two-sample test can never be used with three groups in the data."],0)
q.write(S,"example_7.44_data_snooping.txt","Example 7.44, Why not just test catchers vs. outfielders?",E,"- One multiple-choice part.",
 BB+f"<p>The largest difference between the sample means is between the catcher and the outfielder positions. Why might it be inappropriate to run the test by simply estimating whether the difference of `mu_(C)` and `mu_(OF)` is statistically significant at a 0.05 significance level?<br/>{a}</p>",
 "<p>The primary issue here is that we are inspecting the data before picking the groups that will be compared. It is inappropriate to examine all data by eye (informal testing) and only afterwards decide which parts to formally test. This is called data snooping or data fishing. Naturally, we would pick the groups with the large differences for the formal test, and this would lead to an inflation in the Type 1 Error rate.</p>\n<p>For example, suppose all students in a large elementary school are randomly assigned to 20 classrooms. Any differences between the classes at the start of the year are completely due to chance, but with so many groups we will probably observe a few that look rather different. If we select only these classes and perform a formal test, we will probably wrongly conclude that the assignment wasn&rsquo;t random.</p>")

ANOVA_F = "<p>ANOVA uses the test statistic `F = (MSG)/(MSE)`, where the mean square between groups (MSG) has `df_G = k - 1` and the mean square error (MSE) has `df_E = n - k`, for `k` groups and `n` total observations. The p-value is the upper tail area of the `F`-distribution.</p>"
q=Q(); a=q.exact(2); b=q.exact(426); c=q.num(5.08,0.01,"0.00803/0.00158 ≈ 5.08")
q.write(S,"guided_practice_7.45_baseball_df_and_f.txt","Guided Practice 7.45, Baseball positions: degrees of freedom and F",G,"- Three parts, equally weighted: the two df (exact) and F (within 0.01, so\n  5.08 and the book's 5.077 count).",
 BB+ANOVA_F+f"<p>For the baseball data, `MSG = 0.00803` and `MSE = 0.00158`. Identify the degrees of freedom associated with MSG and MSE and compute the `F` statistic (two decimal places).</p>\n\n<p>`df_G` = {a}</p>\n<p>`df_E` = {b}</p>\n<p>`F` = {c}</p>",
 "<p>There are `k = 3` groups, so `df_G = k - 1 = 2`. There are `n = n_1 + n_2 + n_3 = 429` total observations, so `df_E = n - k = 426`. Then `F = (MSG)/(MSE) = 0.00803/0.00158 ~~ 5.08`. (`F = 5.077` was computed by using values for MSG and MSE that were not rounded.)</p>")

q=Q(); d=q.sel(DEC,0)
cc=q.mc(["The data provide strong evidence that the average on-base percentage varies by player's primary field position.","The data do not provide strong evidence of any difference.","The data prove outfielders have the highest on-base percentage.","The data prove all three positions are different from each other."],0,shuffle=False)
q.write(S,"example_7.46_baseball_anova_conclusion.txt","Example 7.46, Baseball positions: the ANOVA conclusion",E,"- Two parts, equally weighted: the decision and the conclusion.",
 BB+f"<p>The ANOVA `F` statistic is about 5.077 with `df_G = 2` and `df_E = 426`, and the p-value is about 0.0066. Does this provide strong evidence against the null hypothesis, at `alpha = 0.05`?</p>\n\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>The p-value is smaller than 0.05, indicating the evidence is strong enough to reject the null hypothesis at a significance level of 0.05. That is, the data provide strong evidence that the average on-base percentage varies by player&rsquo;s primary field position.</p>")

q=Q(); a=q.sel(["Reasonable: no reason (such as a star TA for only part of a class) to doubt independence was evident","Not reasonable: students in the same lecture are never independent"],0)
b=q.sel(["Yes: the box plots look roughly symmetric with no noticeable outliers","No: there are clear outliers"],0); c=q.sel(["Yes: the box plots and SDs (13.9, 13.8, 13.1) show approximately equal variability","No: the variability differs a lot between lectures"],0)
q.write(S,"example_7.47_lecture_anova_conditions.txt","Example 7.47, Three lectures: ANOVA conditions",E,"- Three parts, equally weighted: one drop-down per ANOVA condition, with\n  the reasoning built in.",
 LEC+IMG("lectures")+f"\n<p>ANOVA requires independence, approximately normal data within each group, and constant variance across groups. Do you see any deviations from these conditions?</p>\n\n<p>Independence: {a}</p>\n<p>Approximately normal: {b}</p>\n<p>Constant variance: {c}</p>",
 "<p>In this case (like many others) it is difficult to check independence in a rigorous way. Instead, the best we can do is use common sense to consider reasons the assumption of independence may not hold. For instance, the independence assumption may not be reasonable if there is a star teaching assistant that only half of the students may access; such a scenario would divide a class into two subgroups. No such situations were evident for these particular data, and we believe that independence is acceptable. The distributions in the side-by-side box plot appear to be roughly symmetric and show no noticeable outliers. The box plots show approximately equal variability, which can be verified in the summary statistics, supporting the constant variance assumption.</p>",
 images=[I_BOX])

AOV = T([["lecture","2","1290.11","645.06","3.48","0.0330"],["Residuals","161","29810.13","185.16","",""]],["","Df","Sum Sq","Mean Sq","F value","Pr(&gt;F)"])+"<p style=\"text-align:center;\">`s_(pooled) = 13.61` on `df = 161`</p>"
q=Q(); d=q.sel(DEC,0)
cc=q.mc(["The differences in the average midterm scores are not due to chance alone: at least one lecture's average differs from the others.","All three lectures have exactly the same average.","Lecture C's average is proven to be the highest.","There is no evidence of any difference."],0,shuffle=False)
q.write(S,"guided_practice_7.48_lecture_anova_conclusion.txt","Guided Practice 7.48, Three lectures: what should we conclude?",G,"- Two parts, equally weighted: the decision and the conclusion.",
 LEC+f"<p>ANOVA was conducted for the midterm data:</p>\n{AOV}\n<p>What should we conclude, using `alpha = 0.05`?</p>\n\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>The p-value of the test is 0.0330, less than the default significance level of 0.05. Therefore, we reject the null hypothesis and conclude that the difference in the average midterm scores are not due to chance.</p>")

YN = ["Yes, strong evidence of a difference","No, not strong evidence of a difference"]
q=Q(); al=q.num(0.0167,0.0001,"0.05/3 ≈ 0.0167")
t1=q.num(1.21,0.01,"3.1/2.56 ≈ 1.21"); p1=q.num(0.2280,0.002,"0.2280"); r1=q.sel(YN,1)
t2=q.num(1.45,0.01,"3.8/2.61 ≈ 1.45"); p2=q.num(0.1478,0.002,"0.1478 (the book: 0.1462)"); r2=q.sel(YN,1)
t3=q.num(2.61,0.01,"6.9/2.65 ≈ 2.61 (the book: 2.60)"); p3=q.num(0.0100,0.002,"0.0100 (the book: 0.0102)"); r3=q.sel(YN,0)
q.write(S,"example_7.49_lecture_bonferroni_comparisons.txt","Example 7.49, Three lectures: pairwise comparisons with Bonferroni",E,
 "- Ten parts, equally weighted: the Bonferroni significance level (within\n  0.0001), then for each pair T (within 0.01; the book's 1.46 and 2.60 are\n  within 0.01 of the keys), the two-sided p-value on df = 161 (within\n  0.002), and whether there is strong evidence of a difference.\n"+ABOUT_T,
 LEC+f"<p>The ANOVA found strong evidence of differences among the three lectures, with `s_(pooled) = 13.61` on `df = 161`. Complete the three possible pairwise comparisons using the Bonferroni correction, `alpha^** = alpha/K` with `alpha = 0.05` and `K = 3` comparisons. For each pair, `SE = sqrt(s_(pooled)^2/n_1 + s_(pooled)^2/n_2)` and the `t`-distribution uses `df = 161`. Round to four decimal places, except T (two).</p>\n\n<p>`alpha^**` = {al}</p>\n"
 + T([["A vs. B (3.1, SE 2.56)",t1,p1,r1],["A vs. C (3.8, SE 2.61)",t2,p2,r2],["B vs. C (6.9, SE 2.65)",t3,p3,r3]],["Pair (difference, SE)","T","p-value","Strong evidence at `alpha^**`?"]),
 "<p>We use a modified significance level of `alpha^** = 0.05/3 ~~ 0.0167` and the pooled estimate of the standard deviation, `s_(pooled) = 13.61` on `df = 161`.</p>\n<p><strong>A versus B:</strong> `bar(x)_A - bar(x)_B = 75.1 - 72 = 3.1` and `SE = sqrt(13.61^2/58 + 13.61^2/55) ~~ 2.56`, so `T ~~ 1.21` and the two-sided p-value is about 0.228, larger than `alpha^**`: not strong evidence of a difference.</p>\n<p><strong>A versus C:</strong> the difference and standard error are 3.8 and 2.61, so `T ~~ 1.46` and the p-value is about 0.146: not strong evidence of a difference.</p>\n<p><strong>B versus C:</strong> the difference and standard error are 6.9 and 2.65, so `T ~~ 2.60` and the p-value is about 0.010, smaller than `alpha^**`. Here we find strong evidence of a difference in the means of lectures B and C.</p>")

setup(S,"Comparing many means with ANOVA","ch_inference_for_means/HTML/7-5-comparing-many-means-with-anova.html",
 [("Example 7.40","Three lectures: hypotheses"),("Example 7.41","Differences by eye"),("Guided Practice 7.42","Baseball: hypotheses"),("Example 7.43","Outfielder point estimate"),
  ("Example 7.44","Data snooping"),("Guided Practice 7.45","Baseball: df and F"),("Example 7.46","Baseball: ANOVA conclusion"),("Example 7.47","Lectures: ANOVA conditions"),
  ("Guided Practice 7.48","Lectures: ANOVA conclusion"),("Example 7.49","Lectures: Bonferroni comparisons")],
 "All 10 items fit one reading assignment. Images: toyANOVA.png (Example\n7.41) and classDataSBSBoxPlot.png (Example 7.47), in this folder.")
print("done")
