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
ABOUT_CI = ("- Confidence-interval conventions as in the Chapter 5-6 exercises: z* from\n  software (within 0.01), SE to four decimal places (within 0.0001), bounds\n"
            "  within 0.001, and the fill-in interpretation (drop-down not shuffled).")
ABOUT_HYP = "- Hypotheses as in the exercises: for each of H0 and HA, a symbol drop-down\n  (p, p̂, μ, x̄), a relation drop-down (= or ≠), and the null value."
SF = ["Yes, both are at least 10","No, at least one is less than 10"]
DEC = ["Reject H₀","Do not reject H₀"]
IND = ["The data are a random sample, so the observations are independent.","The sample size is at least 30.","The sample proportion is close to 0.5.","The sample is large, so independence holds automatically."]
CHI = "- Chi-square conventions as in the exercises: expected counts to two decimal\n  places (within 0.01), contributions and X² to two decimal places (X²\n  within 0.05), p-values to four decimal places (within 0.002), from software."

# ======================= 6.1 =======================
S = "6.1"
PAY = "<p>A simple random sample of 826 payday loan borrowers was surveyed to better understand their interests around regulation and costs. 70% of the responses supported new regulations on payday lenders.</p>"
PAY2 = "<p>Do payday loan borrowers support a regulation that would require lenders to pull their credit report and evaluate their debt payments? In a random sample of 826 borrowers, 51% said they would support such a regulation.</p>"
q=Q(); a=q.mc(IND,0); s=q.num(578.2,0.5,"826 × 0.70 ≈ 578"); f=q.num(247.8,0.5,"826 × 0.30 ≈ 248"); ok=q.sel(SF,0)
q.write(S,"example_6.1_payday_normal_model.txt","Example 6.1, Payday loans: can we use a normal model?",E,
 "- Four parts, equally weighted: independence (multiple choice), the\n  success-failure counts using p̂ (nearest whole number, within 0.5), and\n  whether both are at least 10.",
 PAY+f"<p>Is it reasonable to model `hat(p) = 0.70` using a normal distribution?</p>\n\n<p>Independence:<br/>{a}</p>\n<p>Success-failure condition (use `hat(p)`; nearest whole number): support {s}, not {f}</p>\n<p>Are both at least 10? {ok}</p>",
 "<p>The data are a random sample, so the observations are independent and representative of the population of interest. We also must check the success-failure condition, which we do using `hat(p)` in place of `p` when computing a confidence interval: support `n p ~~ 826 xx 0.70 ~~ 578` and not `n(1-p) ~~ 826 xx (1 - 0.70) ~~ 248`. Since both values are at least 10, we can use the normal distribution to model `hat(p)`.</p>")

q=Q(); a=q.num("sqrt(0.7*0.3/826)",0.0001,"0.0159")
q.write(S,"guided_practice_6.2_payday_standard_error.txt","Guided Practice 6.2, Payday loans: standard error",G,"- One part (within 0.0001; key 0.0159, which the book rounds to 0.016).",
 PAY+f"<p>Estimate the standard error of `hat(p) = 0.70`. Because `p` is unknown and the standard error is for a confidence interval, use `hat(p)` in place of `p` in `SE = sqrt((p(1-p))/n)`. Round to four decimal places. {a}</p>",
 "<p>`SE = sqrt((p(1-p))/n) ~~ sqrt((0.70(1 - 0.70))/826) ~~ 0.0159`.</p>")

SUBJ = ["the proportion of all payday borrowers who support increased regulation","the proportion of the 826 sampled borrowers who support increased regulation","the sample proportion in a new sample of 826 borrowers"]
q=Q(); p=q.pe(0.70); z=q.num(1.96,0.01,"1.96"); lo=q.num(0.6688,0.001); hi=q.num(0.7312,0.001); it=q.ci(95,SUBJ,0.6688,0.7312)
q.write(S,"example_6.3_payday_95_ci.txt","Example 6.3, Payday loans: a 95% confidence interval",E,
 "- Eight parts, equally weighted: point estimate (symbol, value), z*, the\n  bounds, and the fill-in interpretation. Key (0.6688, 0.7312) with SE =\n  0.0159; the book's (0.669, 0.731) also counts.\n"+ABOUT_CI,
 PAY+f"<p>The standard error is `SE ~~ 0.0159`. Construct a 95% confidence interval for `p`, the proportion of payday borrowers who support increased regulation for payday lenders. Round to four decimal places.</p>\n\n{p}\n<p>`z^**` = {z}</p>\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n{it}",
 "<p>Using the point estimate 0.70, `z^** = 1.96` for a 95% confidence interval, and the standard error `SE ~~ 0.0159`, the confidence interval is `0.70 +- 1.96 xx 0.0159 -> (0.6688, 0.7312)`. We are 95% confident that the true proportion of payday borrowers who supported regulation at the time of the poll was between 0.669 and 0.731.</p>")

q=Q(); h=q.hyp(0.5)
q.write(S,"guided_practice_6.4_payday_hypotheses.txt","Guided Practice 6.4, Payday loans: hypotheses",G,"- Six parts, equally weighted.\n"+ABOUT_HYP,
 PAY2.split(" In a random sample")[0]+"</p>"+f"<p>Set up hypotheses to evaluate whether borrowers have a majority support or majority opposition for this type of regulation, where `p` is the proportion of all payday borrowers who support it.</p>\n\n{h}",
 "<p>`H_0: p = 0.50`. `H_A: p != 0.50`.</p>")

q=Q(); a=q.mc(IND,0); s=q.exact(413); f=q.exact(413); u=q.sel(["the null value, p₀ = 0.5","the sample proportion, p̂ = 0.51"],0); ok=q.sel(SF,0)
q.write(S,"guided_practice_6.5_payday_test_conditions.txt","Guided Practice 6.5, Payday loans: conditions for the test",G,
 "- Five parts, equally weighted: independence (multiple choice), the\n  success-failure counts (exact), which proportion they use (drop-down),\n  and whether both are at least 10.",
 PAY2+f"<p>We test `H_0: p = 0.5` against `H_A: p != 0.5`. Is it reasonable to model `hat(p) = 0.51` using a normal distribution for this hypothesis test?</p>\n\n<p>Independence:<br/>{a}</p>\n<p>Success-failure condition: successes {s}, failures {f}</p>\n<p>For a hypothesis test, these counts use {u}.</p>\n<p>Are both at least 10? {ok}</p>",
 "<p>Independence holds since the poll is based on a random sample. The success-failure condition also holds, which is checked using the null value (`p_0 = 0.5`) from `H_0`: `n p_0 = 826 xx 0.5 = 413`, `n(1 - p_0) = 826 xx 0.5 = 413`.</p>")

q=Q(); se=q.num("sqrt(0.25/826)",0.0001,"0.0174"); z=q.rng(0.57,0.59,"0.57 (0.59 with the book's SE = 0.017)"); pv=q.rng(0.5552,0.5654,"0.5654 (0.5552 with Z = 0.59)"); d=q.sel(DEC,1)
cc=q.mc(["The poll does not provide convincing evidence that a majority of payday borrowers support or oppose the regulation.","The poll provides convincing evidence that a majority support the regulation.","The poll provides convincing evidence that a majority oppose the regulation.","The poll proves exactly half of borrowers support the regulation."],0,shuffle=False)
q.write(S,"example_6.6_payday_test.txt","Example 6.6, Payday loans: evaluating the hypotheses",E,
 "- Five parts, equally weighted (the Calculate and Conclude steps; the\n  hypotheses and conditions are Guided Practices 6.4 and 6.5): SE using p0\n  (within 0.0001; key 0.0174, book 0.017), Z (accepts 0.57, from the\n  unrounded SE, through the book's 0.59), the two-sided p-value (accepts\n  0.5552 through 0.5654), the decision, and the conclusion.",
 PAY2+f"<p>We test `H_0: p = 0.5` against `H_A: p != 0.5`, and the conditions have been checked. Evaluate whether the poll provides convincing evidence that a majority of payday loan borrowers support (or oppose) the regulation. Use `alpha = 0.05` and software. Round to four decimal places, except Z (two).</p>\n\n<p>Standard error (using `p_0`): {se}</p>\n<p>Test statistic: `Z` = {z}</p>\n<p>p-value: {pv}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>The standard error in the context of a one-proportion hypothesis test is computed using the null value, `p_0`: `SE = sqrt((p_0(1 - p_0))/n) = sqrt((0.5(1 - 0.5))/826) ~~ 0.0174`. Based on the normal model, the test statistic is `Z = (0.51 - 0.50)/0.0174 ~~ 0.57` (the book, using `SE = 0.017`, gets 0.59). The p-value, represented by both tail areas together, is about 0.5654 (0.5552 with `Z = 0.59`). Because the p-value is larger than 0.05, we do not reject `H_0`. The poll does not provide convincing evidence that a majority of payday loan borrowers support or oppose regulations around credit checks and evaluation of debt payments.</p>")

ME = "<p>The margin of error for a sample proportion is `z^** sqrt((p(1-p))/n)`. To find the sample size needed for a margin of error smaller than some value, solve for `n` and <strong>always round up</strong>.</p>"
q=Q(); a=q.num(0.5,0.0001,"0.5"); n=q.exact(601)
q.write(S,"example_6.7_stadium_survey_sample_size.txt","Example 6.7, Stadium survey: how big a sample?",E,
 "- Two parts, equally weighted: the value of p to use (worst case, 0.5) and\n  the sample size (exact; 601 with z* = 1.96 or the software value).",
 ME+f"<p>A university newspaper is conducting a survey to determine what fraction of students support a $200 per year increase in fees to pay for a new football stadium. How big of a sample is required to ensure the margin of error is smaller than 0.04 using a 95% confidence level? There is no prior estimate of the proportion.</p>\n\n<p>Value of `p` to use when no estimate is available: {a}</p>\n\n<p>Required sample size: {n}</p>",
 "<p>Our goal is to find the smallest sample size `n` so that `1.96 xx sqrt((p(1-p))/n) &lt; 0.04`. There are two unknowns: `p` and `n`. It turns out that the margin of error is largest when `p` is 0.5, so we typically use this worst case value if no estimate of the proportion is available:</p>\n<p>`1.96^2 xx (0.5(1-0.5))/0.04^2 &lt; n -> 600.25 &lt; n`</p>\n<p>We would need over 600.25 participants, which means we need 601 participants or more, to ensure the sample proportion is within 0.04 of the true proportion with 95% confidence.</p>")

TIRE = ("<p>A manager is about to oversee the mass production of a new tire model, and she would like to estimate what proportion of these tires will be rejected through quality control. "
        "The quality control team failed 1.7% of tires in the first of the last three models, 6.2% of the second, and 1.3% of the third. She would like to estimate the failure rate of the new model to within about 1% with a 90% confidence level.</p>")
q=Q(); a=q.exact(453); b=q.exact(1574); c=q.exact(348)
q.write(S,"guided_practice_6.8_tire_sample_sizes.txt","Guided Practice 6.8, Tire sample sizes",G,
 "- Three parts, equally weighted (exact; z* = 1.6449, and the rounded-up\n  sizes are the same with the software value).",
 TIRE+ME+f"<p>Perform the sample size computation for each of the three failure rates separately (use `z^** = 1.6449`).</p>\n\n<p>Using `p = 0.017`: {a}</p>\n<p>Using `p = 0.062`: {b}</p>\n<p>Using `p = 0.013`: {c}</p>",
 "<p>For a 90% confidence interval, `z^** = 1.6449`, and with the estimate 0.017:</p>\n<p>`1.6449 xx sqrt((0.017(1-0.017))/n) &lt; 0.01 -> 452.15 &lt; n`</p>\n<p>For sample size calculations, we always round up, so the first tire model suggests 453 tires would be sufficient. Using 0.062 and 0.013 for `p` results in minimum sample sizes of 1574 and 348 tires, respectively.</p>")

q=Q(); a=q.mc(["Choose the old model most like the new one, or favor the estimate based on the largest earlier sample; other reasonable approaches exist.","Always choose the smallest sample size.","Always choose the average of the three sample sizes.","It doesn't matter which one is chosen."],0)
q.write(S,"example_6.9_which_tire_sample_size.txt","Example 6.9, Which tire sample size?",E,"- One multiple-choice part.",
 TIRE+f"<p>The three earlier failure rates give sample sizes of 453, 1574, and 348 tires. Which would you suggest using, and what would influence your choice?<br/>{a}</p>",
 "<p>We could examine which of the old models is most like the new model, then choose the corresponding sample size. Or if two of the previous estimates are based on small samples while the other is based on a larger sample, we might consider the value corresponding to the larger sample. There are also other reasonable approaches. Also observe that the success-failure condition would need to be checked in the final sample. For instance, if we sampled `n = 1584` tires and found a failure rate of 0.5%, the normal approximation would not be reasonable, and we would require more advanced statistical methods for creating the confidence interval.</p>")

q=Q(); a=q.exact(323)
q.write(S,"guided_practice_6.10_monthly_payday_poll_size.txt","Guided Practice 6.10, A monthly payday poll",G,"- One part (exact; 323 with z* = 1.96 or the software value).",
 PAY+ME+f"<p>Suppose we want to continually track the support of payday borrowers for regulation on lenders, with a new poll every month. A margin of error of 0.05 with 95% confidence would be acceptable. Based on the original sample, where 70% supported some form of regulation, how big should our monthly sample be? {a}</p>",
 "<p>We complete the same computations as before, except now we use 0.70 instead of 0.5 for `p`: `1.96 xx sqrt((0.70(1-0.70))/n) &lt;= 0.05 -> n >= 322.7`. A sample size of 323 or more would be reasonable. (Reminder: always round up for sample size calculations!) Given that we plan to track this poll over time, we also may want to periodically repeat these calculations to ensure that we&rsquo;re being thoughtful in our sample size recommendations in case the baseline rate fluctuates.</p>")

setup(S,"Inference for a single proportion","ch_inference_for_props/HTML/6-1-inference-for-a-single-proportion.html",
 [("Example 6.1","Payday: normal model?"),("Guided Practice 6.2","Payday: SE"),("Example 6.3","Payday: 95% CI"),("Guided Practice 6.4","Payday: hypotheses"),
  ("Guided Practice 6.5","Payday: test conditions"),("Example 6.6","Payday: evaluating the hypotheses"),("Example 6.7","Stadium survey sample size"),
  ("Guided Practice 6.8","Tire sample sizes"),("Example 6.9","Which tire sample size?"),("Guided Practice 6.10","Monthly payday poll size")],
"""All 10 items fit one reading assignment. Guided Practices 6.4 and 6.5 and
Example 6.6 together make one Prepare-Check-Calculate-Conclude test, split
the way the book splits it.""")

# ======================= 6.3 =======================
S = "6.3"
JURY_T = T([["Representation in juries","205","26","25","19","275"],["Registered voters","0.72","0.07","0.12","0.09","1.00"]],["Race","White","Black","Hispanic","Other","Total"])
JURY = "<p>A city&rsquo;s 275 jurors are compared with the racial make-up of its registered voters, to evaluate whether jurors are randomly selected:</p>\n"+JURY_T
CHIDEF = ("<p>The chi-square test statistic is `X^2 = sum (O - E)^2/E` over the categories, where `O` is an observed count and `E` the expected count. Under `H_0`, `X^2` follows a chi-square distribution with "
          "`df = k - 1` degrees of freedom for `k` categories (when every expected count is at least 5), and the p-value is the upper tail area. Use software for chi-square areas.</p>")
q=Q(); a=q.num(198,0.01,"0.72 × 275 = 198"); b=q.num(19.25,0.01,"0.07 × 275 = 19.25")
q.write(S,"example_6.22_expected_white_and_black_jurors.txt","Example 6.22, Expected numbers of White and Black jurors",E,"- Two parts, equally weighted (two decimal places, within 0.01).",
 JURY+f"<p>If the individuals are randomly selected to serve on a jury, about how many of the 275 people would we expect to be White? How many would we expect to be Black? Round to two decimal places.</p>\n\n<p>White: {a}</p>\n<p>Black: {b}</p>",
 "<p>About 72% of the population is White, so we would expect about 72% of the jurors to be White: `0.72 xx 275 = 198`. Similarly, we would expect about 7% of the jurors to be Black, which would correspond to about `0.07 xx 275 = 19.25` Black jurors.</p>")

q=Q(); a=q.num(33,0.01,"0.12 × 275 = 33"); b=q.num(24.75,0.01,"0.09 × 275 = 24.75")
q.write(S,"guided_practice_6.23_expected_hispanic_and_other_jurors.txt","Guided Practice 6.23, Expected numbers of Hispanic and other jurors",G,"- Two parts, equally weighted (two decimal places, within 0.01).",
 JURY+f"<p>Twelve percent of the population is Hispanic and 9% represent other races. How many of the 275 jurors would we expect to be Hispanic or from another race? Round to two decimal places.</p>\n\n<p>Hispanic: {a}</p>\n<p>Other: {b}</p>",
 "<p>Hispanic: `0.12 xx 275 = 33`. Other: `0.09 xx 275 = 24.75`. Together with the White (198) and Black (19.25) expected counts, these add to 275.</p>")

I_CHI = ("chiSquareDistributionWithInceasingDF.png","chidist","Three chi-square density curves with 2, 4, and 9 degrees of freedom. The df = 2 curve is highest at 0 and strongly right skewed; the df = 4 curve peaks near 2; the df = 9 curve peaks near 7 and is wider and more symmetric.")
q=Q(); a=q.sel(["The center becomes larger.","The center becomes smaller.","The center stays the same."],0); b=q.sel(["The variability increases.","The variability decreases.","The variability stays the same."],0)
c=q.sel(["It becomes more symmetric (less skewed).","It becomes more strongly skewed.","It stays the same shape."],0)
q.write(S,"guided_practice_6.24_chi_square_shape_and_df.txt","Guided Practice 6.24, How the chi-square distribution changes with df",G,"- Three parts, equally weighted (drop-downs).",
 f"<p>The figure shows three chi-square distributions, with 2, 4, and 9 degrees of freedom.</p>\n{IMG('chidist')}\n\n<p>As the degrees of freedom increase, how does the center change? {a}</p>\n<p>What about the variability (spread)? {b}</p>\n<p>How does the shape change? {c}</p>",
 "<p>(a) The center becomes larger. If we took a careful look, we could see that the mean of each distribution is equal to the distribution&rsquo;s degrees of freedom. (b) The variability increases as the degrees of freedom increases. (c) The distribution is very strongly skewed for `df = 2`, and then the distributions become more symmetric for the larger degrees of freedom `df = 4` and `df = 9`. We would see this trend continue if we examined distributions with even larger degrees of freedom.</p>",
 images=[I_CHI])

def tail(fname, title, kind, cut, df, val):
    q=Q(); a=q.num(val,0.002,f"{val}")
    q.write(S, fname, title, kind, "- One part: the upper tail area (four decimal places, within 0.002), from\n  software. The book also mentions a chi-square table; this version uses\n  software only.",
     f"<p>Use software (such as GeoGebra&rsquo;s probability calculator) to find the area of the upper tail of a chi-square distribution with {df} degrees of freedom above a cutoff of {cut}. Round to four decimal places. {a}</p>",
     f"<p>Using software, the upper tail area for a chi-square distribution with `df = {df}` above {cut} is {val}.</p>")
tail("example_6.25_chi_square_tail_df3_6.25.txt","Example 6.25, Chi-square tail area: df = 3, cutoff 6.25",E,6.25,3,0.1001)
tail("example_6.26_chi_square_tail_df2_4.3.txt","Example 6.26, Chi-square tail area: df = 2, cutoff 4.3",E,4.3,2,0.1165)
tail("example_6.27_chi_square_tail_df5_5.1.txt","Example 6.27, Chi-square tail area: df = 5, cutoff 5.1",E,5.1,5,0.4038)
tail("guided_practice_6.28_chi_square_tail_df7_11.7.txt","Guided Practice 6.28, Chi-square tail area: df = 7, cutoff 11.7",G,11.7,7,0.1109)
tail("guided_practice_6.29_chi_square_tail_df4_10.txt","Guided Practice 6.29, Chi-square tail area: df = 4, cutoff 10",G,10,4,0.0404)
tail("guided_practice_6.30_chi_square_tail_df3_9.21.txt","Guided Practice 6.30, Chi-square tail area: df = 3, cutoff 9.21",G,9.21,3,0.0266)

q=Q(); a=q.exact(4); b=q.exact(3)
q.write(S,"example_6.31_juror_categories_and_df.txt","Example 6.31, Jurors: categories and degrees of freedom",E,"- Two parts, equally weighted (exact).",
 JURY+CHIDEF+f"<p>How many categories were there in the juror example? {a}</p>\n\n<p>How many degrees of freedom should be associated with the chi-square distribution used for `X^2`? {b}</p>",
 "<p>In the jurors example, there were `k = 4` categories: White, Black, Hispanic, and other. The test statistic `X^2` should then follow a chi-square distribution with `k - 1 = 3` degrees of freedom if `H_0` is true.</p>")

q=Q(); a=q.num(0.1171,0.002,"0.1171"); d=q.sel(DEC,1)
cc=q.mc(["The data do not provide convincing evidence of racial bias in the juror selection.","The data provide convincing evidence of racial bias in the juror selection.","The data prove there is no racial bias in juror selection.","The data prove the jurors were randomly selected."],0,shuffle=False)
q.write(S,"example_6.32_juror_p_value.txt","Example 6.32, Jurors: the p-value",E,
 "- Three parts, equally weighted: the p-value (within 0.002, from\n  software), the decision, and the conclusion (not shuffled).",
 JURY+CHIDEF+f"<p>The hypotheses are `H_0`: the jurors are a random sample (no racial bias in who serves), and `H_A`: the jurors are not randomly sampled. If `H_0` is true, the test statistic `X^2 = 5.89` would be closely associated with a chi-square distribution with three degrees of freedom. Use `alpha = 0.05`.</p>\n\n<p>p-value (four decimal places): {a}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>Because larger chi-square values correspond to stronger evidence against the null hypothesis, we shade the upper tail to represent the p-value. Using statistical software, we can determine that the area is 0.1171. Generally we do not reject the null hypothesis with such a large p-value. In other words, the data do not provide convincing evidence of racial bias in the juror selection.</p>")

SP_T = T([["Observed","717","369","155","69","28","14","10","1362"],["Geometric model","743","338","154","70","32","14","12","1362"]],["Days","1","2","3","4","5","6","7+","Total"])
SP = ("<p>Daily changes in the S&amp;P500 over 10 years were labeled Up or Down, and the number of days until each positive (Up) trading day was recorded. If trading days are independent, these waiting times should follow a geometric distribution. "
      "The table shows the observed counts and the expected counts under the geometric model.</p>\n"+SP_T)
q=Q(); a=q.mc(["It is not obvious: we can't tell by looking whether the deviations are due to chance, so we need a test (a chi-square test).","Yes: the counts for 1 and 2 days clearly show the model is wrong.","Yes: every observed count differs from its expected count, so the model is wrong.","No: the counts match exactly."],0)
q.write(S,"example_6.33_sp500_deviations.txt","Example 6.33, S&P500 waiting times: can we tell by looking?",E,"- One multiple-choice part.",
 SP+f"<p>Do you notice any unusually large deviations between the observed and expected counts? Can you tell if these deviations are due to chance just by looking?<br/>{a}</p>",
 "<p>It is not obvious whether differences in the observed counts and the expected counts from the geometric distribution are significantly different. That is, it is not clear whether these deviations might be due to chance or whether they are so strong that the data provide convincing evidence against the null hypothesis. However, we can perform a chi-square test using these counts.</p>")

O=[717,369,155,69,28,14,10]; Ex=[743,338,154,70,32,14,12]
q=Q(); cs=[q.num(round((o-e)**2/e,4),0.01,f"({o} - {e})²/{e} ≈ {(o-e)**2/e:.2f}") for o,e in zip(O,Ex)]; x=q.num(4.6071,0.05,"4.61")
q.write(S,"guided_practice_6.34_sp500_chi_square_statistic.txt","Guided Practice 6.34, S&P500: the chi-square statistic",G,
 "- Eight parts, equally weighted: each category's contribution (O - E)²/E\n  (two decimal places, within 0.01; goodness-of-fit questions ask for\n  each contribution, as in the exercises) and X² (within 0.05).\n"+CHI,
 SP+CHIDEF+"<p>Compute each category&rsquo;s contribution `(O - E)^2/E` (two decimal places), then the chi-square test statistic, `X^2`.</p>\n"+T([["Contribution"]+cs],["Days","1","2","3","4","5","6","7+"])+f"\n<p>`X^2` = {x}</p>",
 "<p>`X^2 = (717 - 743)^2/743 + (369 - 338)^2/338 + cdots + (10 - 12)^2/12`</p>\n"+T([["Contribution"]+[f"{(o-e)**2/e:.2f}" for o,e in zip(O,Ex)]],["Days","1","2","3","4","5","6","7+"])+"\n<p>`X^2 = 0.91 + 2.84 + 0.01 + 0.01 + 0.50 + 0.00 + 0.33 ~~ 4.61`</p>")

q=Q(); a=q.exact(7); b=q.exact(6)
q.write(S,"guided_practice_6.35_sp500_degrees_of_freedom.txt","Guided Practice 6.35, S&P500: degrees of freedom",G,"- Two parts, equally weighted (exact).",
 SP+CHIDEF+f"<p>Because the expected counts are all at least 5, we can safely apply the chi-square distribution to `X^2`. How many degrees of freedom should we use?</p>\n\n<p>Number of groups, `k`: {a}</p>\n<p>Degrees of freedom: {b}</p>",
 "<p>There are `k = 7` groups, so we use `df = k - 1 = 6`.</p>")

q=Q(); a=q.num(0.5947,0.002,"0.5947"); d=q.sel(DEC,1)
cc=q.mc(["We do not have sufficient evidence to reject the notion that the waiting times follow a geometric distribution, i.e. that trading days are independent.","The data provide strong evidence that trading days are not independent.","The data prove that trading days are independent.","The data prove the market is due for an up day after several down days."],0,shuffle=False)
q.write(S,"example_6.36_sp500_p_value.txt","Example 6.36, S&P500: the p-value",E,
 "- Three parts, equally weighted: the p-value (within 0.002; software gives\n  0.5947 for X² = 4.61, the book 0.5951), the decision, and the conclusion.",
 SP+CHIDEF+f"<p>`H_0`: the waiting times follow the geometric model (trading days are independent). `H_A`: they do not. The chi-square test statistic is `X^2 = 4.61` with `df = 6`. Use `alpha = 0.05`.</p>\n\n<p>p-value (four decimal places): {a}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>Using software, the upper tail area of a chi-square distribution with `df = 6` above 4.61 is about 0.595. Ultimately, we do not have sufficient evidence to reject the notion that the wait times follow a geometric distribution for the last 10 years of data for the S&amp;P500, i.e. we cannot reject the notion that trading days are independent.</p>")

q=Q(); a=q.mc(["It suggests the market is not \"due\" for an Up day after several Down days; any dependence between days is very weak.","It proves the market always goes up after a down day.","It shows stock prices can be predicted from previous days.","It means the market will go down tomorrow."],0)
q.write(S,"example_6.37_why_independence_matters.txt","Example 6.37, Why not rejecting independence matters",E,"- One multiple-choice part.",
 f"<p>In Example 6.36, we did not reject the null hypothesis that S&amp;P500 trading days are independent during the last 10 years of data. Why is this so important?<br/>{a}</p>",
 "<p>It may be tempting to think the market is &ldquo;due&rdquo; for an Up day if there have been several consecutive days where it has been down. However, we haven&rsquo;t found strong evidence that there&rsquo;s any such property where the market is &ldquo;due&rdquo; for a correction. At the very least, the analysis suggests any dependence between days is very weak.</p>")

setup(S,"Testing for goodness of fit using chi-square","ch_inference_for_props/HTML/6-3-testing-for-goodness-of-fit-using-chi-square.html",
 [("Example 6.22","Expected White and Black jurors"),("Guided Practice 6.23","Expected Hispanic and other jurors"),("Guided Practice 6.24","Chi-square shape and df"),
  ("Example 6.25","Tail area: df 3, 6.25"),("Example 6.26","Tail area: df 2, 4.3"),("Example 6.27","Tail area: df 5, 5.1"),("Guided Practice 6.28","Tail area: df 7, 11.7"),
  ("Guided Practice 6.29","Tail area: df 4, 10"),("Guided Practice 6.30","Tail area: df 3, 9.21"),("Example 6.31","Jurors: categories and df"),("Example 6.32","Jurors: p-value"),
  ("Example 6.33","S&P500: can we tell by looking?"),("Guided Practice 6.34","S&P500: X² with contributions"),("Guided Practice 6.35","S&P500: df"),("Example 6.36","S&P500: p-value"),
  ("Example 6.37","Why independence matters")],
"""This section has 16 items, but six are quick chi-square tail areas
(6.25-6.30). Suggested CORE assignment of 11:

  CORE:  Example 6.22, GP 6.23, GP 6.24, Example 6.25, GP 6.29,
         Example 6.31, Example 6.32, GP 6.34, GP 6.35, Example 6.36,
         Example 6.37
  EXTRA: Example 6.26, Example 6.27, GP 6.28, GP 6.30, Example 6.33

Chi-square areas use software (the book also mentions its table). Image:
chiSquareDistributionWithInceasingDF.png (GP 6.24), in this folder.""")

# ======================= 6.4 =======================
S = "6.4"
IPOD_T = T([["Disclose problem","2","23","36","61"],["Hide problem","71","50","37","158"],["Total","73","73","73","219"]],["","General","Positive Assumption","Negative Assumption","Total"])
IPOD = ("<p>Researchers recruited 219 participants to sell a used iPod that was known to have frozen twice in the past. Scripted buyers ended the conversation with one of three questions: "
        "<em>General</em>: &ldquo;What can you tell me about it?&rdquo;; <em>Positive Assumption</em>: &ldquo;It doesn&rsquo;t have any problems, does it?&rdquo;; <em>Negative Assumption</em>: &ldquo;What problems does it have?&rdquo; "
        "The response is whether the seller disclosed the freezing problem.</p>\n"+IPOD_T)
CHI2 = ("<p>For a two-way table, the expected count for a cell is `(text(row total) xx text(column total))/(text(table total))`. The chi-square statistic is `X^2 = sum (O - E)^2/E` over all cells, with "
        "`df = (text(number of rows) - 1) xx (text(number of columns) - 1)`. Use software for chi-square areas.</p>")
q=Q(); a=q.num(20.33,0.01,"0.2785 × 73 ≈ 20.33")
q.write(S,"example_6.38_expected_disclosures_general.txt","Example 6.38, iPod sellers: expected disclosures in the General group",E,"- One part (two decimal places, within 0.01).",
 IPOD+f"<p>The proportion of all sellers who disclosed the freezing problem is `61/219 ~~ 0.2785`. If there really is no difference among the questions and 27.85% of sellers were going to disclose the problem no matter the question, how many of the 73 people in the General group would we expect to disclose it? Round to two decimal places. {a}</p>",
 "<p>We would predict that `0.2785 xx 73 ~~ 20.33` sellers would disclose the problem. Obviously we observed fewer than this, though it is not yet clear if that is due to chance variation or whether that is because the questions vary in how effective they are at getting to the truth.</p>")

q=Q(); a=q.num(52.67,0.01,"(1 - 0.2785) × 73 ≈ 52.67")
q.write(S,"guided_practice_6.39_expected_hiders_positive.txt","Guided Practice 6.39, iPod sellers: expected hiders in the Positive Assumption group",G,"- One part (two decimal places, within 0.01).",
 IPOD+f"<p>If the questions were actually equally effective, meaning about 27.85% of respondents would disclose the freezing issue regardless of the question, about how many sellers would we expect to <em>hide</em> the problem in the Positive Assumption group? Round to two decimal places. {a}</p>",
 "<p>We would expect `(1 - 0.2785) xx 73 ~~ 52.67`. It is okay that this result, like the result from Example 6.38, is a fraction.</p>")

q=Q(); a=q.num(0,0.002,"0.0000 (about 0.000000002)"); d=q.sel(DEC,0)
cc=q.mc(["The data provide convincing evidence that the question asked affects a seller's likelihood to tell the truth about problems with the iPod.","The data do not provide convincing evidence that the question matters.","The data prove that every seller lies.","The data prove the Negative Assumption question always works."],0,shuffle=False)
q.write(S,"example_6.40_ipod_p_value_and_conclusion.txt","Example 6.40, iPod sellers: p-value and conclusion",E,
 "- Three parts, equally weighted: the p-value (four decimal places, so\n  0.0000; within 0.002), the decision, and the conclusion.",
 IPOD+CHI2+f"<p>`H_0`: the question asked is independent of whether the seller discloses the problem. `H_A`: they are not independent. The test statistic is `X^2 = 40.13` with `df = 2`. Find the p-value and draw a conclusion using `alpha = 0.05`.</p>\n\n<p>p-value (four decimal places): {a}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>Using a computer, we can compute a very precise value for the tail area above `X^2 = 40.13` for a chi-square distribution with 2 degrees of freedom: about 0.000000002, which is 0.0000 to four decimal places. Using a significance level of `alpha = 0.05`, the null hypothesis is rejected since the p-value is smaller. That is, the data provide convincing evidence that the question asked did affect a seller&rsquo;s likelihood to tell the truth about problems with the iPod.</p>")

DIAB_T = T([["lifestyle","109","125","234"],["met","120","112","232"],["rosi","90","143","233"],["Total","319","380","699"]],["","Failure","Success","Total"])
DIAB = ("<p>An experiment evaluated three treatments for Type 2 Diabetes in patients aged 10-17 who were being treated with metformin: continued treatment with metformin (<em>met</em>), metformin combined with rosiglitazone (<em>rosi</em>), "
        "or a <em>lifestyle</em> intervention program. Each patient&rsquo;s primary outcome was either lack of glycemic control (failure) or not (success).</p>\n"+DIAB_T)
q=Q(); a=q.mc(["H₀: there is no difference in the effectiveness of the three treatments. Hₐ: there is some difference in effectiveness between the three treatments.","H₀: rosi is the most effective. Hₐ: lifestyle is the most effective.","H₀: all three treatments fail. Hₐ: all three treatments succeed.","H₀: there is some difference. Hₐ: there is no difference."],0)
q.write(S,"example_6.41_diabetes_hypotheses.txt","Example 6.41, Diabetes treatments: hypotheses",E,"- One multiple-choice part.",
 DIAB+f"<p>What are appropriate hypotheses for a test of whether the treatments differ in effectiveness?<br/>{a}</p>",
 "<p>`H_0`: There is no difference in the effectiveness of the three treatments. `H_A`: There is some difference in effectiveness between the three treatments, e.g. perhaps the rosi treatment performed better than lifestyle.</p>")

rt=[234,232,233]; ct=[319,380]; ex=[[r*c/699 for c in ct] for r in rt]
q=Q(); cells=[[q.num(round(ex[i][j],4),0.01,f"{rt[i]} × {ct[j]}/699 ≈ {ex[i][j]:.2f}") for j in range(2)] for i in range(3)]
q.write(S,"guided_practice_6.42_diabetes_expected_counts.txt","Guided Practice 6.42, Diabetes treatments: expected counts",G,
 "- Six parts, equally weighted: the expected count in each cell (two\n  decimal places, within 0.01; the book rounds to one decimal place). The\n  table has 6 cells, so there is one version (fully blank).",
 DIAB+CHI2+"<p>Compute the expected count for each of the six cells. Round to two decimal places.</p>\n"+T([["lifestyle"]+cells[0],["met"]+cells[1],["rosi"]+cells[2]],["Expected","Failure","Success"]),
 "<p>The expected count for row one / column one is found by multiplying the row one total (234) and column one total (319), then dividing by the table total (699): `(234 xx 319)/699 ~~ 106.79`. Similarly for the second column and the first row: `(234 xx 380)/699 ~~ 127.21`.</p>\n"+T([["lifestyle",f"{ex[0][0]:.2f}",f"{ex[0][1]:.2f}"],["met",f"{ex[1][0]:.2f}",f"{ex[1][1]:.2f}"],["rosi",f"{ex[2][0]:.2f}",f"{ex[2][1]:.2f}"]],["Expected","Failure","Success"]))

q=Q(); a=q.num(8.1645,0.05,"8.16")
q.write(S,"guided_practice_6.43_diabetes_chi_square_statistic.txt","Guided Practice 6.43, Diabetes treatments: the chi-square statistic",G,
 "- One part (two decimal places, within 0.05, so a student who adds rounded\n  contributions is not marked wrong). As in the exercises, independence\n  tests do not ask for each cell's contribution.",
 DIAB+CHI2+"<p>The expected counts are lifestyle 106.79 and 127.21, met 105.88 and 126.12, and rosi 106.33 and 126.67 (failure, success). Compute the chi-square test statistic. Round to two decimal places. "+a+"</p>",
 "<p>For each cell, compute `(text(obs) - text(exp))^2/text(exp)`. For instance, the first row and first column: `(109 - 106.79)^2/106.79 ~~ 0.05`. Adding the results of each cell gives the chi-square test statistic: `X^2 = 0.05 + cdots + 2.11 ~~ 8.16`.</p>")

q=Q(); a=q.exact(2); b=q.num(0.0169,0.002,"0.0169 (the book: 0.017)"); d=q.sel(DEC,0)
cc=q.mc(["At least one of the treatments is more or less effective than the others at treating Type 2 Diabetes for glycemic control.","All three treatments are equally effective.","The rosi treatment is proven to be the best.","The data do not provide convincing evidence of any difference."],0,shuffle=False)
q.write(S,"guided_practice_6.44_diabetes_p_value_and_conclusion.txt","Guided Practice 6.44, Diabetes treatments: evaluating the test",G,
 "- Four parts, equally weighted: df (exact), the p-value (within 0.002),\n  the decision, and the conclusion.",
 DIAB+CHI2+f"<p>The test statistic is `X^2 = 8.16`. Evaluate whether to reject the null hypothesis (no difference among the treatments) using a significance level of 0.05.</p>\n\n<p>Degrees of freedom: {a}</p>\n<p>p-value (four decimal places): {b}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>Because there are 3 rows and 2 columns, the degrees of freedom for the test is `df = (3 - 1) xx (2 - 1) = 2`. Using a computer, we can identify the p-value as about 0.017. That is, we reject the null hypothesis because the p-value is less than 0.05, and we conclude that at least one of the treatments is more or less effective than the others at treating Type 2 Diabetes for glycemic control.</p>")

setup(S,"Testing for independence in two-way tables","ch_inference_for_props/HTML/6-4-testing-for-independence-in-two-way-tables.html",
 [("Example 6.38","iPod: expected disclosures"),("Guided Practice 6.39","iPod: expected hiders"),("Example 6.40","iPod: p-value and conclusion"),("Example 6.41","Diabetes: hypotheses"),
  ("Guided Practice 6.42","Diabetes: expected counts"),("Guided Practice 6.43","Diabetes: X²"),("Guided Practice 6.44","Diabetes: evaluating the test")],
"""All 7 items fit one reading assignment. Expected counts are to two decimal
places; as in the exercises, independence tests do not ask for each
cell's contribution.""")
print("done")
