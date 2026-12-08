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
TSOFT = "<p>Use software (such as GeoGebra&rsquo;s probability calculator) for areas and cutoffs of the `t`-distribution.</p>"
ABOUT_T = ("- t-distribution conventions as in the Chapter 7 exercises: t* from software\n  (four decimal places, within 0.01, so a t-table value counts), SE to four\n"
           "  decimal places, T to two decimal places (within 0.01), two-sided p-values\n  to four decimal places (within 0.002).")
ABOUT_HYP = "- Hypotheses as in the exercises: for each of H0 and HA, a symbol drop-down\n  (p, p̂, μ, x̄), a relation drop-down (= or ≠), and the null value."

S = "7.1"
I_OUT = ("outliers_and_ss_condition.png","samples","Two histograms. Sample 1 (n = 15): values from 0 to 7 with a small gap between 5 and 6 and three observations between 6 and 7. Sample 2 (n = 50): most values between 0 and 5, with one extreme outlier near 22.")
YN = ["Yes, the condition is met","No, the condition is not met"]
q=Q(); a=q.sel(YN,0); b=q.sel(YN,0); c=q.sel(YN,1)
r=q.mc(["Sample 2 has an extreme outlier (about 5 times further from the center than the next observation), and even with n ≥ 30 such an extreme outlier breaks the normality condition.","Sample 2 is larger than 30, so normality always fails.","Sample 2 is right skewed, and any skew breaks the condition.","Sample 2 has fewer than 30 observations."],0)
q.write(S,"example_7.1_independence_and_normality.txt","Example 7.1, Independence and normality in two samples",E,
 "- Four parts, equally weighted: three drop-downs and the reason for\n  sample 2 (multiple choice).",
 "<p>To use the `t`-distribution for a sample mean, we need <strong>independence</strong> (e.g. a simple random sample) and <strong>normality</strong>. The rule of thumb: when `n &lt; 30`, check for clear outliers; when `n >= 30`, check for particularly extreme outliers.</p>\n<p>The plots below come from simple random samples from different populations, with sample sizes `n_1 = 15` and `n_2 = 50`.</p>\n"+IMG("samples")+f"\n\n<p>Is the independence condition met for both samples? {a}</p>\n<p>Is the normality condition met for sample 1? {b}</p>\n<p>Is the normality condition met for sample 2? {c}</p>\n<p>Why?<br/>{r}</p>",
 "<p>Each sample is from a simple random sample of its respective population, so the independence condition is satisfied. The first sample has fewer than 30 observations, so we are watching for any clear outliers. None are present; while there is a small gap in the histogram between 5 and 6, this gap is small and 20% of the observations in this small sample are represented in that far right bar of the histogram, so we can hardly call these clear outliers. With no clear outliers, the normality condition is reasonably met.</p>\n<p>The second sample has a sample size greater than 30 and includes an outlier that appears to be roughly 5 times further from the center of the distribution than the next furthest observation. This is an example of a particularly extreme outlier, so the normality condition would not be satisfied.</p>",
 images=[I_OUT])

def tarea(fname,title,kind,text,val,sol,extra=None):
    q=Q(); a=q.num(val,0.0001,f"{val}")
    parts=f"<p>{text} Round to four decimal places. {a}</p>"
    if extra: parts += "\n\n" + extra(q)
    q.write(S,fname,title,kind,"- The tail area from software (four decimal places, within 0.0001)."+("\n- Plus a comparison with the normal distribution (drop-down)." if extra else ""),TSOFT+parts,sol)
tarea("example_7.2_t18_below_minus_2.10.txt","Example 7.2, A t-distribution with 18 df: below -2.10",E,"What proportion of the `t`-distribution with 18 degrees of freedom falls below &minus;2.10?",0.0250,
 "<p>Just like a normal probability problem, we first draw the picture and shade the area below &minus;2.10. Using statistical software, we can obtain a precise value: 0.0250.</p>")
tarea("example_7.3_t20_above_1.65.txt","Example 7.3, A t-distribution with 20 df: above 1.65",E,"What proportion of the `t`-distribution with 20 degrees of freedom falls above 1.65?",0.0573,
 "<p>With a normal distribution, this would correspond to about 0.05, so we should expect the `t`-distribution to give us a value in this neighborhood. Using statistical software: 0.0573.</p>",
 extra=lambda q: f"<p>Compared with the normal distribution&rsquo;s area above 1.65 (about 0.05), this area is {q.sel(['slightly larger','much smaller','exactly the same'],0)}.</p>")
tarea("example_7.4_t2_beyond_3.txt","Example 7.4, A t-distribution with 2 df: more than 3 units from the mean",E,"What proportion of the `t`-distribution with 2 degrees of freedom falls more than 3 units from the mean (above or below)?",0.0955,
 "<p>With so few degrees of freedom, the `t`-distribution will give a more notably different value than the normal distribution. Under a normal distribution, the area would be about 0.003 using the 68-95-99.7 rule. For a `t`-distribution with `df = 2`, the area in both tails beyond 3 units totals 0.0955. This area is dramatically different than what we obtain from the normal distribution.</p>",
 extra=lambda q: f"<p>Compared with the normal distribution&rsquo;s area beyond 3 standard deviations (about 0.003), this area is {q.sel(['much larger','much smaller','about the same'],0)}.</p>")
q=Q(); a=q.num(0.9553,0.0001,"1 - 0.0447 = 0.9553")
q.write(S,"guided_practice_7.5_t19_above_minus_1.79.txt","Guided Practice 7.5, A t-distribution with 19 df: above -1.79",G,"- One part (four decimal places, within 0.0001).",
 TSOFT+f"<p>What proportion of the `t`-distribution with 19 degrees of freedom falls above &minus;1.79 units? Round to four decimal places. {a}</p>",
 "<p>We want to find the shaded area above &minus;1.79. The lower tail area has an area of 0.0447, so the upper area would have an area of `1 - 0.0447 = 0.9553`.</p>")

DOLPH = ("<p>A sample of 19 Risso&rsquo;s dolphins from the Taiji area in Japan was used to study the mercury content of dolphin muscle (in micrograms of mercury per wet gram of muscle, `mu`g/wet g). The observations are a simple random sample.</p>\n"
         + T([["19","4.4","2.3","1.7","9.2"]],["`n`","`bar(x)`","`s`","minimum","maximum"]))
q=Q(); a=q.mc(["The observations are a simple random sample, so independence is reasonable.","The sample size is at least 30.","The mean is larger than the standard deviation.","Dolphins are always independent."],0)
b=q.num(2.09,0.01,"(9.2 - 4.4)/2.3 ≈ 2.09"); c=q.sel(["Yes: there are no clear outliers, since all observations are within 2.5 standard deviations of the mean","No: the maximum is a clear outlier"],0)
q.write(S,"example_7.6_dolphin_conditions.txt","Example 7.6, Dolphin mercury: conditions",E,
 "- Three parts, equally weighted: independence (multiple choice), how many\n  SDs the maximum is above the mean (within 0.01), and normality\n  (drop-down).",
 DOLPH+f"<p>Are the independence and normality conditions satisfied for this data set? (With `n &lt; 30`, check for clear outliers.)</p>\n\n<p>Independence:<br/>{a}</p>\n<p>How many standard deviations above the mean is the maximum, 9.2? (two decimal places) {b}</p>\n<p>Normality: {c}</p>",
 "<p>The observations are a simple random sample, therefore independence is reasonable. The maximum is `(9.2 - 4.4)/2.3 ~~ 2.09` standard deviations above the mean, and the minimum is about 1.17 below it. The summary statistics do not suggest any clear outliers, since all observations are within 2.5 standard deviations of the mean. Based on this evidence, the normality condition seems reasonable.</p>")

q=Q(); a=q.rng(0.5277,0.528,"2.3/sqrt(19) ≈ 0.5277")
q.write(S,"example_7.7_dolphin_standard_error.txt","Example 7.7, Dolphin mercury: standard error",E,"- One part (four decimal places; accepts 0.5277 and the book's 0.528).",
 DOLPH+f"<p>Compute the standard error, `SE = s/sqrt(n)`, for the average mercury content in the `n = 19` dolphins. Round to four decimal places. {a}</p>",
 "<p>We plug in `s` and `n` into the formula: `SE = s/sqrt(n) = 2.3/sqrt(19) ~~ 0.5277`.</p>")

q=Q(); a=q.exact(18); b=q.num(2.1009,0.01,"2.1009")
q.write(S,"example_7.8_dolphin_df_and_t_star.txt","Example 7.8, Dolphin mercury: df and t*",E,"- Two parts, equally weighted: df (exact) and t* (within 0.01).",
 DOLPH+TSOFT+f"<p>When `n = 19`, what is the appropriate degrees of freedom? Find `t^**_(df)` for this degrees of freedom and a confidence level of 95%.</p>\n\n<p>`df` = {a}</p>\n<p>`t^**` (four decimal places) = {b}</p>",
 "<p>The degrees of freedom is easy to calculate: `df = n - 1 = 18`. Using statistical software, we find the cutoff where the upper tail is equal to 2.5%: `t^**_(18) ~~ 2.10`. The area below &minus;2.10 will also be equal to 2.5%. That is, 95% of the `t`-distribution with `df = 18` lies within 2.10 units of 0.</p>")

SUBJ_D = ["the average mercury content of muscles in all Risso's dolphins","the average mercury content of the 19 dolphins in the sample","the mercury content of 95% of Risso's dolphins"]
q=Q(); p=q.pe(4.4,0.0001,None,3); lo=q.rng(3.2914,3.29,"3.2914"); hi=q.rng(5.5086,5.51,"5.5086"); it=q.ci(95,SUBJ_D,3.2914,5.5086,0.0015,3.29,5.51)
q.write(S,"example_7.9_dolphin_95_ci.txt","Example 7.9, Dolphin mercury: a 95% confidence interval",E,
 "- Seven parts, equally weighted: the point estimate (symbol x̄, value), the\n  bounds, and the fill-in interpretation. Bounds accept the software\n  value (3.2914, 5.5086) through the book's (3.29, 5.51).\n"+ABOUT_T,
 DOLPH+f"<p>With `SE ~~ 0.5277` and `t^**_(18) ~~ 2.1009`, compute and interpret the 95% confidence interval `bar(x) +- t^**_(df) xx SE` for the average mercury content in Risso&rsquo;s dolphins. Round to four decimal places.</p>\n\n{p}\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n{it}",
 "<p>We can construct the confidence interval as `bar(x) +- t^**_(18) xx SE -> 4.4 +- 2.1009 xx 0.5277 -> (3.2914, 5.5086)` (the book, with `t^** = 2.10` and `SE = 0.528`, reports (3.29, 5.51)). We are 95% confident the average mercury content of muscles in Risso&rsquo;s dolphins is between 3.29 and 5.51 `mu`g/wet gram, which is considered extremely high.</p>")

FISH = "<p>Based on a sample of 15 croaker white fish (Pacific), the FDA reports a sample mean and standard deviation of 0.287 and 0.069 ppm (parts per million) of mercury. The 15 observations ranged from 0.18 to 0.41 ppm. Assume the observations are independent.</p>"
q=Q(); a=q.sel(["No: with n < 30, we check for clear outliers, and all observations are within 2 standard deviations of the mean","Yes: the sample is smaller than 30, so normality fails","Yes: the maximum, 0.41, is a clear outlier"],0)
q.write(S,"guided_practice_7.10_croaker_normality.txt","Guided Practice 7.10, Croaker fish: any objections to normality?",G,"- One drop-down part with the reasoning built in.",
 FISH+f"<p>Based on the summary statistics, do you have any objections to the normality condition? {a}</p>",
 "<p>The sample size is under 30, so we check for obvious outliers: since all observations are within 2 standard deviations of the mean (`(0.41 - 0.287)/0.069 ~~ 1.78` and `(0.287 - 0.18)/0.069 ~~ 1.55`), there are no such clear outliers.</p>")

q=Q(); a=q.num(0.0178,0.0001,"0.069/sqrt(15) ≈ 0.0178"); b=q.exact(14); c=q.num(1.7613,0.01,"1.7613")
q.write(S,"example_7.11_croaker_se_df_t_star.txt","Example 7.11, Croaker fish: SE, df, and t*",E,"- Three parts, equally weighted: SE (within 0.0001), df (exact), t* (within\n  0.01).",
 FISH+TSOFT+f"<p>Estimate the standard error of `bar(x) = 0.287` ppm. To create a 90% confidence interval for the average mercury content, identify the degrees of freedom and `t^**_(df)`. Round to four decimal places.</p>\n\n<p>`SE` = {a}</p>\n<p>`df` = {b}</p>\n<p>`t^**` = {c}</p>",
 "<p>The standard error: `SE = 0.069/sqrt(15) ~~ 0.0178`. Degrees of freedom: `df = n - 1 = 14`. Since the goal is a 90% confidence interval, we choose `t^**_(14)` so that the two-tail area is 0.1: `t^**_(14) ~~ 1.7613` (the book: 1.76).</p>")

SUBJ_F = ["the average mercury content of all croaker white fish (Pacific)","the average mercury content of the 15 fish in the sample","the mercury content of 90% of croaker white fish"]
q=Q(); lo=q.num(0.2556,0.001); hi=q.num(0.3184,0.001); it=q.ci(90,SUBJ_F,0.2556,0.3184)
q.write(S,"guided_practice_7.12_croaker_90_ci.txt","Guided Practice 7.12, Croaker fish: a 90% confidence interval",G,
 "- Six parts, equally weighted: the bounds and the fill-in interpretation.\n  Key (0.2556, 0.3184); the book's (0.256, 0.318) also counts.\n"+ABOUT_T,
 FISH+f"<p>With `SE ~~ 0.0178`, `df = 14`, and `t^**_(14) ~~ 1.7613`, compute a 90% confidence interval for the average mercury content of croaker white fish (Pacific). Round to four decimal places.</p>\n\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n{it}",
 "<p>`bar(x) +- t^**_(14) xx SE -> 0.287 +- 1.7613 xx 0.0178 -> (0.2556, 0.3184)`. We are 90% confident that the average mercury content of croaker white fish (Pacific) is between 0.256 and 0.318 ppm.</p>")

q=Q(); a=q.sel(["No","Yes"],0); b=q.mc(["A confidence interval gives plausible values for the population mean, not for individual observations.","Only 10% of the fish were measured.","The interval should be wider.","The interval describes the sample, not the population."],0)
q.write(S,"guided_practice_7.13_croaker_ci_and_individuals.txt","Guided Practice 7.13, Do 90% of fish fall in the interval?",G,"- Two parts, equally weighted: yes/no (drop-down) and the reason (multiple\n  choice).",
 FISH+f"<p>The 90% confidence interval is 0.256 ppm to 0.318 ppm. Can we say that 90% of croaker white fish (Pacific) have mercury levels between 0.256 and 0.318 ppm? {a}</p>\n\n<p>Why?<br/>{b}</p>",
 "<p>No, a confidence interval only provides a range of plausible values for a population parameter, in this case the population mean. It does not describe what we might observe for individual observations.</p>")

RACE = ("<p>Is the typical US runner getting faster or slower over time? The Cherry Blossom Race is a 10-mile race in Washington, DC each spring. The average time for all runners who finished in 2006 was 93.29 minutes. "
        "We use data from a simple random sample of 100 participants in the 2017 race to determine whether runners are getting faster or slower, versus the other possibility that there has been no change.</p>")
q=Q(); h=q.hyp(93.29,0.001,None,2)
q.write(S,"guided_practice_7.14_cherry_blossom_hypotheses.txt","Guided Practice 7.14, Cherry Blossom Race: hypotheses",G,"- Six parts, equally weighted.\n"+ABOUT_HYP,
 RACE+f"<p>What are appropriate hypotheses for this context? Use `mu` for the average 10-mile run time of all 2017 runners.</p>\n\n{h}",
 "<p>`H_0`: The average 10-mile run time was the same for 2006 and 2017: `mu = 93.29` minutes. `H_A`: The average 10-mile run time for 2017 was different than that of 2006: `mu != 93.29` minutes.</p>")

I_RUN = ("run17SampTimeHistogram.png","runtimes","Histogram of run times (minutes) for the 100 sampled 2017 Cherry Blossom runners: roughly symmetric and bell shaped from about 50 to 140 minutes, centered near 95, with no outliers of concern.")
q=Q(); a=q.sel(["Yes: with n = 100, we only worry about particularly extreme outliers, and there are none","No: the histogram has outliers","No: the sample size is too small"],0)
q.write(S,"guided_practice_7.15_cherry_blossom_normality.txt","Guided Practice 7.15, Cherry Blossom Race: normality",G,"- One drop-down part with the reasoning built in.",
 RACE+f"<p>The data come from a simple random sample of all participants, so the observations are independent. Should we be worried about the normality condition? Here is a histogram of the sampled run times.</p>\n{IMG('runtimes')}\n\n<p>Can we move forward? {a}</p>",
 "<p>With a sample of 100, we should only be concerned if there are particularly extreme outliers. The histogram of the data doesn&rsquo;t show any outliers of concern (and arguably, no outliers at all).</p>",images=[I_RUN])

q=Q(); se=q.rng(1.698,1.70,"16.98/sqrt(100) = 1.6980"); df=q.exact(99); t=q.num(2.37,0.01,"(97.32 - 93.29)/1.698 ≈ 2.37"); pv=q.num(0.0196,0.002,"0.0196 (the book: 0.02)"); d=q.sel(DEC,0)
cc=q.mc(["The data do not provide strong evidence that the 2017 average run time differs from 2006.","The data provide strong evidence that the average run time differs; since x̄ = 97.32 is above 93.29, runners were slower on average in 2017 than in 2006.","The data provide strong evidence that the average run time differs; since x̄ = 97.32 is above 93.29, runners were faster on average in 2017 than in 2006.","The data prove every 2017 runner was slower."],1,shuffle=False)
q.write(S,"example_7.16_cherry_blossom_test.txt","Example 7.16, Cherry Blossom Race: the test",E,
 "- Six parts, equally weighted (the Calculate and Conclude steps; the\n  hypotheses and conditions are Guided Practices 7.14 and 7.15): SE\n  (accepts 1.6980 and the book's 1.70), df, T, the two-sided p-value, the\n  decision, and the conclusion (not shuffled; the direction follows the\n  sign of x̄ - 93.29).\n"+ABOUT_T,
 RACE+TSOFT+f"<p>We test `H_0: mu = 93.29` against `H_A: mu != 93.29`, and the conditions are satisfied. The sample mean and standard deviation of the 100 runners are 97.32 and 16.98 minutes. Find the test statistic and p-value, and draw a conclusion using `alpha = 0.05`. Round to four decimal places, except T (two).</p>\n\n<p>`SE` = {se}</p>\n<p>`df` = {df}</p>\n<p>`T` = {t}</p>\n<p>p-value: {pv}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>To find the test statistic (T-score), we first must determine the standard error: `SE = 16.98/sqrt(100) ~~ 1.70`. Now we can compute the T-score using the sample mean (97.32), null value (93.29), and `SE`: `T = (97.32 - 93.29)/1.70 ~~ 2.37`. For `df = 100 - 1 = 99`, statistical software gives a one-tail area of about 0.01, which we double to get the p-value: about 0.02 (0.0196). Because the p-value is smaller than 0.05, we reject the null hypothesis. That is, the data provide strong evidence that the average run time for the Cherry Blossom Run in 2017 is different than the 2006 average. Since the observed value is above the null value and we have rejected the null hypothesis, we would conclude that runners in the race were slower on average in 2017 than in 2006.</p>")

setup(S,"One-sample means with the t-distribution","ch_inference_for_means/HTML/7-1-one-sample-means-with-the-t-distribution.html",
 [("Example 7.1","Independence and normality"),("Example 7.2","t18 below -2.10"),("Example 7.3","t20 above 1.65"),("Example 7.4","t2 beyond 3"),("Guided Practice 7.5","t19 above -1.79"),
  ("Example 7.6","Dolphins: conditions"),("Example 7.7","Dolphins: SE"),("Example 7.8","Dolphins: df and t*"),("Example 7.9","Dolphins: 95% CI"),("Guided Practice 7.10","Croaker: normality"),
  ("Example 7.11","Croaker: SE, df, t*"),("Guided Practice 7.12","Croaker: 90% CI"),("Guided Practice 7.13","Do 90% of fish fall in the CI?"),("Guided Practice 7.14","Cherry Blossom: hypotheses"),
  ("Guided Practice 7.15","Cherry Blossom: normality"),("Example 7.16","Cherry Blossom: the test")],
"""This is a heavy section (16 items), so here is a suggested CORE assignment
of 11; the other 5 are quick t-area or interpretation items.

  CORE:  Example 7.1, Example 7.2, Example 7.6, Example 7.8, Example 7.9,
         Example 7.11, GP 7.12, GP 7.13, GP 7.14, GP 7.15, Example 7.16
  EXTRA: Example 7.3, Example 7.4, GP 7.5, Example 7.7, GP 7.10

GP 7.14, GP 7.15, and Example 7.16 together make one Prepare-Check-
Calculate-Conclude test, split the way the book splits it.""")

# ======================= 7.2 =======================
S = "7.2"
I_TB = ("diffInTextbookPricesF18.png","pricediff","Histogram of the 68 price differences (UCLA Bookstore price minus Amazon price, in US dollars): most between -$10 and $10, right skewed, with a few large differences out to about $80.")
TB = ("<p>We sampled 201 UCLA courses; 68 of the required books could be found on Amazon. Each book has two prices, one at the UCLA Bookstore and one on Amazon, so the data are <em>paired</em>. "
      "We analyze the differences, diff = UCLA Bookstore price &minus; Amazon price. The 68 differences have mean `bar(x)_(diff) = 3.58` dollars and standard deviation `s_(diff) = 13.42` dollars; the books are a simple random sample.</p>\n"+IMG("pricediff"))
q=Q(); h=q.hyp(0,0.0001,None,2)
ind=q.mc(["The observations are based on a simple random sample, so independence is reasonable.","The prices are paired, so independence holds automatically.","The sample size is at least 30.","The mean difference is positive."],0)
nm=q.sel(["Yes: n = 68 and, although there are some outliers, none are particularly extreme","No: the differences are skewed, so normality fails","No: there are outliers, so normality fails"],0)
q.write(S,"example_7.17_textbook_hypotheses_and_conditions.txt","Example 7.17, UCLA vs. Amazon textbook prices: hypotheses and conditions",E,
 "- Eight parts, equally weighted: the hypotheses (μ for the average\n  difference, as in the paired-data exercises) and the two conditions\n  (multiple choice and drop-down with the reasoning built in).\n"+ABOUT_HYP,
 TB+f"<p>Set up a hypothesis test to determine whether, on average, there is a difference between Amazon&rsquo;s price for a book and the UCLA bookstore&rsquo;s price, where `mu` is the average difference (UCLA &minus; Amazon) for all such books. Also, check the conditions for using the `t`-distribution.</p>\n\n{h}\n\n<p>Independence:<br/>{ind}</p>\n<p>Normality: {nm}</p>",
 "<p>We are considering two scenarios: there is no difference or there is some difference in average prices. `H_0: mu_(diff) = 0`: there is no difference in the average textbook price. `H_A: mu_(diff) != 0`: there is a difference in average prices.</p>\n<p>Next, we check the independence and normality conditions. The observations are based on a simple random sample, so independence is reasonable. While there are some outliers, `n = 68` and none of the outliers are particularly extreme, so the normality of `bar(x)` is satisfied. With these conditions satisfied, we can move forward with the `t`-distribution.</p>",
 images=[I_TB])

q=Q(); se=q.rng(1.6274,1.63,"13.42/sqrt(68) ≈ 1.6274"); df=q.exact(67); t=q.num(2.20,0.01,"3.58/1.6274 ≈ 2.20"); pv=q.num(0.0313,0.002,"0.0313 (the book: 0.0312)"); d=q.sel(DEC,0)
cc=q.mc(["The data do not provide strong evidence of a difference in average prices.","The data provide strong evidence of a difference; since the average difference (UCLA − Amazon) is positive, Amazon prices are, on average, lower than UCLA Bookstore prices.","The data provide strong evidence of a difference; since the average difference (UCLA − Amazon) is positive, Amazon prices are, on average, higher than UCLA Bookstore prices.","The data prove every book is cheaper on Amazon."],1,shuffle=False)
q.write(S,"example_7.18_textbook_test.txt","Example 7.18, UCLA vs. Amazon textbook prices: the test",E,
 "- Six parts, equally weighted (Calculate and Conclude): SE (accepts 1.6274\n  and the book's 1.63), df, T, the two-sided p-value, the decision, and the\n  conclusion (not shuffled; the direction follows the sign of x̄_diff).\n"+ABOUT_T,
 TB.replace(IMG("pricediff"),"")+TSOFT+f"<p>Complete the test of `H_0: mu_(diff) = 0` against `H_A: mu_(diff) != 0` (conditions were checked in Example 7.17). Use `alpha = 0.05`. Round to four decimal places, except T (two).</p>\n\n<p>`SE_(bar(x)_(diff))` = {se}</p>\n<p>`df` = {df}</p>\n<p>`T` = {t}</p>\n<p>p-value: {pv}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>The standard error associated with `bar(x)_(diff)` uses the standard deviation of the differences (`s_(diff) = 13.42`) and the number of differences (`n_(diff) = 68`): `SE = 13.42/sqrt(68) ~~ 1.63`. The test statistic is the T-score of `bar(x)_(diff)` under the null condition that the actual mean difference is 0: `T = (3.58 - 0)/1.63 ~~ 2.20`. The degrees of freedom is `df = 68 - 1 = 67`. Using statistical software, we find the one-tail area of about 0.0156. Doubling this area gives the p-value: about 0.031. Because the p-value is less than 0.05, we reject the null hypothesis. Amazon prices are, on average, lower than the UCLA Bookstore prices for UCLA courses.</p>")

SUBJ_TB = ["the average price difference (UCLA Bookstore − Amazon) for all UCLA course books available on Amazon","the average price difference for the 68 books in the sample","the price difference for 95% of UCLA course books"]
q=Q(); t=q.num(1.9960,0.01,"1.9960"); lo=q.rng(0.3317,0.32,"0.3317"); hi=q.rng(6.8283,6.84,"6.8283"); it=q.ci(95,SUBJ_TB,0.3317,6.8283,0.0015,0.32,6.84)
q.write(S,"guided_practice_7.19_textbook_95_ci.txt","Guided Practice 7.19, UCLA vs. Amazon: a 95% confidence interval",G,
 "- Seven parts, equally weighted: t*, the bounds, and the fill-in\n  interpretation. Bounds accept the software value (0.3317, 6.8283) through\n  the book's (0.32, 6.84), from t* = 2.00 and SE = 1.63.\n"+ABOUT_T,
 TB.replace(IMG("pricediff"),"")+TSOFT+f"<p>The standard error is `SE ~~ 1.6274` with `df = 67`. Create a 95% confidence interval for the average price difference between books at the UCLA Bookstore and books on Amazon. Round to four decimal places.</p>\n\n<p>`t^**_(67)` = {t}</p>\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n{it}",
 "<p>Conditions have already been verified and the standard error computed in Example 7.18. To find the interval, identify `t^**_(67) ~~ 1.9960` (the book uses 2.00), and plug it, the point estimate, and the standard error into the confidence interval formula: `3.58 +- 1.9960 xx 1.6274 -> (0.3317, 6.8283)`. We are 95% confident that Amazon is, on average, between $0.33 and $6.83 less expensive than the UCLA Bookstore for UCLA course books.</p>")

q=Q(); a=q.mc(["Not necessarily: the average difference is only mildly useful. Amazon is sometimes much cheaper, but often the prices are similar or the bookstore is cheaper, so it's worth checking both, especially if getting the book right away matters.","Yes: Amazon is always cheaper.","No: the bookstore is always cheaper.","Yes: the test proves every book costs less on Amazon."],0)
q.write(S,"guided_practice_7.20_should_students_always_use_amazon.txt","Guided Practice 7.20, Should UCLA students always buy on Amazon?",G,"- One multiple-choice part.",
 TB+f"<p>We have strong evidence that Amazon is, on average, less expensive. How should this conclusion affect UCLA student buying habits? Should UCLA students always buy their books on Amazon?<br/>{a}</p>",
 "<p>The average price difference is only mildly useful for this question. Examine the distribution of differences. There are certainly a handful of cases where Amazon prices are far below the UCLA Bookstore&rsquo;s, which suggests it is worth checking Amazon (and probably other online sites) before purchasing. However, in many cases the Amazon price is above what the UCLA Bookstore charges, and most of the time the price isn&rsquo;t that different. Ultimately, if getting a book immediately from the bookstore is notably more convenient, it&rsquo;s likely a good idea to go with the UCLA Bookstore unless the price difference on a specific book happens to be quite large.</p>",
 images=[I_TB])

setup(S,"Paired data","ch_inference_for_means/HTML/7-2-paired-data.html",
 [("Example 7.17","Textbooks: hypotheses and conditions"),("Example 7.18","Textbooks: the test"),("Guided Practice 7.19","Textbooks: 95% CI"),("Guided Practice 7.20","Always buy on Amazon?")],
 "All 4 items fit one reading assignment. Image: diffInTextbookPricesF18.png\n(Example 7.17 and GP 7.20), in this folder.")
print("done")
