import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oi_reading_lib import setup
from oi_q import Q
from oi_normal import curve
E, G = "Example", "Guided Practice"
ABOUT_CI = ("- Confidence-interval conventions as in the Chapter 5-6 exercises: z* from\n  software (within 0.01, so the book's rounded z* also counts), SE to four\n"
            "  decimal places (within 0.0001), bounds within 0.001, and the fill-in\n  interpretation \"We are __% confident that [drop-down] is between __ and\n"
            "  __\" (the drop-down is not shuffled).")
ABOUT_HYP = "- Hypotheses as in the Chapter 5 exercises: for each of H0 and HA, a symbol\n  drop-down (p, p̂, μ, x̄), a relation drop-down (= or ≠), and the null value."
SF = ["Yes, both are at least 10","No, at least one is less than 10"]

# ======================= 5.1 =======================
S = "5.1"
SOLAR = "<p>A Pew Research poll asked a random sample of 1000 American adults whether they supported expanding the role of solar power; 88.7% did. To study sampling variability, the section simulates many samples of size `n = 1000` from a population where the true proportion is `p = 0.88`.</p>"
q=Q(); a=q.sel(["larger","smaller","the same"],0)
q.write(S,"example_5.1_smaller_sample_standard_error.txt","Example 5.1, A smaller sample: larger or smaller standard error?",E,"- One drop-down part.",
 SOLAR+f"<p>The standard error of `hat(p)` describes the typical error of the sample proportion. If we used a much smaller sample size of `n = 50`, would the standard error for `hat(p)` be larger or smaller than when we used `n = 1000`? {a}</p>",
 "<p>Intuitively, it seems like more data is better than less data, and generally that is correct! The typical error when `p = 0.88` and `n = 50` would be larger than the error we would expect when `n = 1000`.</p>")

q=Q(); a=q.mc(["The observations are independent draws, as from a simple random sample.","The sample size is at least 30.","The population proportion is close to 0.5.","The sample proportion equals the population proportion."],0)
b=q.exact(880); c=q.exact(120); d=q.sel(["Yes, both conditions hold, so p̂ is approximately normal","No, the success-failure condition fails"],0)
q.write(S,"example_5.2_clt_conditions.txt","Example 5.2, Does the Central Limit Theorem apply?",E,
 "- Four parts, equally weighted: independence (multiple choice), np and\n  n(1 - p) (exact), and whether the CLT applies (drop-down).",
 SOLAR+f"<p>The Central Limit Theorem says `hat(p)` is approximately normal when the observations are independent and the success-failure condition holds: `np` and `n(1-p)` are both at least 10. Confirm that it applies when `p = 0.88` and `n = 1000`.</p>\n\n<p>Independence:<br/>{a}</p>\n\n<p>`np` = {b} &nbsp; `n(1 - p)` = {c}</p>\n\n<p>Does the CLT apply? {d}</p>",
 "<p><strong>Independence.</strong> There are `n = 1000` observations for each sample proportion `hat(p)`, and each of those observations are independent draws. The most common way for observations to be considered independent is if they are from a simple random sample.</p>\n<p><strong>Success-failure condition.</strong> `np = 1000 xx 0.88 = 880 >= 10` and `n(1-p) = 1000 xx (1 - 0.88) = 120 >= 10`.</p>\n<p>The independence and success-failure conditions are both satisfied, so the Central Limit Theorem applies, and it&rsquo;s reasonable to model `hat(p)` using a normal distribution.</p>")

q=Q(); a=q.num(0.88,0.0001); b=q.num("sqrt(0.88*0.12/1000)",0.0001,"sqrt(0.88(0.12)/1000) ≈ 0.0103")
q.write(S,"example_5.3_mean_and_se_of_p_hat.txt","Example 5.3, The mean and standard error of p̂",E,
 "- Two parts, equally weighted, within 0.0001. The SE key is 0.0103 at\n  four decimal places (the book rounds to 0.010 and uses 0.010 afterward).",
 SOLAR+f"<p>According to the Central Limit Theorem, the mean of the sampling distribution of `hat(p)` is `mu_(hat(p)) = p` and its standard error is `SE_(hat(p)) = sqrt((p(1-p))/n)`. Compute these when `p = 0.88` and `n = 1000`. Round to four decimal places.</p>\n\n<p>`mu_(hat(p))` = {a}</p>\n\n<p>`SE_(hat(p))` = {b}</p>",
 "<p>The mean of the `hat(p)`&rsquo;s is simply the population proportion: `mu_(hat(p)) = 0.88`. The standard error is `SE_(hat(p)) = sqrt((0.88(1 - 0.88))/1000) ~~ 0.0103` (about 0.010, the value the book uses from here on).</p>")

q=Q(); a=q.num(-2,0.01); b=q.num(2,0.01); c=q.num(0.9545,0.0001,"0.9545")
q.raw(curve("c1",[(-2,2)],[(0,"0.88"),(-2,"0.86"),(2,"0.90")],"Normal curve centered at 0.88 with the region between 0.86 and 0.90 shaded."))
q.write(S,"example_5.4_within_two_percent.txt","Example 5.4, How often is p̂ within 0.02 of p?",E,
 "- Three parts, equally weighted: the two Z-scores (within 0.01) and the\n  probability (within 0.0001; software gives 0.9545, the book 0.9544).",
 SOLAR+f"<p>The sampling distribution of `hat(p)` is approximately `N(mu_(hat(p)) = 0.88, SE_(hat(p)) = 0.010)`. Estimate how frequently `hat(p)` should be within 0.02 of the population value, that is, between 0.86 and 0.90. Use software for the normal areas.</p>\n\n<p>Z-score of 0.86: {a} &nbsp; Z-score of 0.90: {b}</p>\n\n<p>Probability `hat(p)` is between 0.86 and 0.90 (four decimal places): {c}</p>",
 "<p>We would like to understand the fraction of `hat(p)`&rsquo;s between 0.86 and 0.90:</p>\n<p style=\"text-align:center;\">$c1</p>\n<p>With `mu_(hat(p)) = 0.88` and `SE_(hat(p)) = 0.010`, `Z_(0.86) = (0.86 - 0.88)/0.010 = -2` and `Z_(0.90) = (0.90 - 0.88)/0.010 = 2`. Using software, each tail area is 0.0228, so the shaded area is about `1 - 2 xx 0.0228 ~~ 0.9545`. That is, about 95% of the sampling distribution is within `+-0.02` of the population proportion, `p = 0.88`.</p>")

q=Q(); a=q.mc(["n is in the denominator, so a larger sample size makes the standard error smaller.","n is in the numerator, so a larger sample size makes the standard error larger.","The standard error does not depend on n.","A larger n makes p(1 - p) smaller."],0)
q.write(S,"guided_practice_5.5_se_formula_and_n.txt","Guided Practice 5.5, The standard error formula and sample size",G,"- One multiple-choice part.",
 f"<p>A smaller sample tends to produce a less reliable estimate. How is this reflected in the formula `SE_(hat(p)) = sqrt((p(1-p))/n)`?<br/>{a}</p>",
 "<p>Since the sample size `n` is in the denominator (on the bottom) of the fraction, a bigger sample size means the entire expression when calculated will tend to be smaller. That is, a larger sample size would correspond to a smaller standard error.</p>")

setup(S,"Point estimates and sampling variability","ch_foundations_for_inf/HTML/5-1-point-estimates-and-sampling-variability.html",
 [("Example 5.1","Smaller sample: larger SE?"),("Example 5.2","Does the CLT apply?"),("Example 5.3","Mean and SE of p-hat"),("Example 5.4","Within 0.02 of p"),("Guided Practice 5.5","SE formula and n")])

# ======================= 5.2 =======================
S = "5.2"
SOLARP = "<p>A Pew Research poll found that 88.7% of a random sample of 1000 American adults supported expanding the role of solar power. The conditions for a normal model have been checked.</p>"
SUBJ_SOLAR = ["the proportion of all American adults who support expanding solar power","the proportion of the 1000 adults in the sample who support expanding solar power","the sample proportion in a new poll of 1000 American adults"]
EBOLA = ("<p>In New York City on October 23rd, 2014, a doctor who had recently been treating Ebola patients in Guinea was diagnosed with Ebola. Soon thereafter, a poll of 1,042 randomly sampled New York adults found that 82% favored a &ldquo;mandatory 21-day quarantine for anyone who has come in contact with an Ebola patient.&rdquo;</p>")
SUBJ_EBOLA = ["the proportion of all New York adults in October 2014 who supported the quarantine","the proportion of the 1,042 adults in the poll who supported the quarantine","the sample proportion in a new poll of 1,042 New York adults"]
CIF = "<p>Confidence interval: point estimate `+-` `z^** xx SE`.</p>"

q=Q(); a=q.sel(["a wider interval","a narrower interval"],0)
q.write(S,"guided_practice_5.6_wider_or_narrower.txt","Guided Practice 5.6, A wider or narrower interval?",G,"- One drop-down part.",
 f"<p>If we want to be very certain we capture the population proportion in an interval, should we use a wider interval or a narrower interval? {a}</p>",
 "<p>If we want to be more certain we will capture the fish, we might use a wider net. Likewise, we use a wider confidence interval if we want to be more certain that we capture the parameter.</p>")

q=Q(); a=q.mc(["No: some point estimates naturally fall more than 1.96 standard errors from p, so a confidence interval gives a plausible range, not a guarantee.","Yes: if an interval misses a value, that value is impossible.","Yes: the simulation must have used a different p.","No: confidence intervals always contain p."],0)
q.write(S,"example_5.7_interval_misses_p.txt","Example 5.7, One interval misses p",E,"- One multiple-choice part.",
 f"<p>In a simulation, 25 samples were drawn from a population with `p = 0.88`, and a 95% confidence interval was computed from each. One interval does not contain `p = 0.88`. Does this imply that the population proportion used in the simulation could not have been `p = 0.88`?<br/>{a}</p>",
 "<p>Just as some observations naturally occur more than 1.96 standard deviations from the mean, some point estimates will be more than 1.96 standard errors from the parameter of interest. A confidence interval only provides a plausible range of values. While we might say other values are implausible based on the data, this does not mean they are impossible.</p>")

q=Q(); p=q.pe(0.887); se=q.num("sqrt(0.887*0.113/1000)",0.0001,"0.0100"); z=q.num(1.96,0.01,"1.96"); lo=q.num(0.8674,0.001); hi=q.num(0.9066,0.001); it=q.ci(95,SUBJ_SOLAR,0.8674,0.9066)
q.write(S,"example_5.8_solar_95_ci.txt","Example 5.8, A 95% confidence interval for solar support",E,
 "- Nine parts, equally weighted: point estimate (symbol, value), SE, z*,\n  the bounds, and the fill-in interpretation.\n"+ABOUT_CI,
 SOLARP+CIF+f"<p>Compute and interpret a 95% confidence interval for the population proportion. Round to four decimal places.</p>\n\n{p}\n\n<p>Standard error: `SE` = {se}</p>\n\n<p>Critical value: `z^**` = {z}</p>\n\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n{it}",
 "<p>We earlier confirmed that `hat(p)` follows a normal distribution and has a standard error of `SE_(hat(p)) ~~ 0.0100`. To compute the 95% confidence interval, plug the point estimate `hat(p) = 0.887` and standard error into the 95% confidence interval formula:</p>\n<p>`hat(p) +- 1.96 xx SE_(hat(p)) -> 0.887 +- 1.96 xx 0.0100 -> (0.8674, 0.9066)`</p>\n<p>We are 95% confident that the actual proportion of American adults who support expanding solar power is between 86.7% and 90.7%.</p>")

q=Q(); a=q.num(0.9901,0.0001,"0.9901 (about 0.99)")
q.raw(curve("c1",[(-2.58,2.58)],[(0,"μ"),(-2.58,"-2.58"),(2.58,"2.58")],"Standard normal curve with the region between -2.58 and 2.58 shaded."))
q.write(S,"guided_practice_5.9_within_2.58_sd.txt","Guided Practice 5.9, Within 2.58 standard deviations",G,"- One part (within 0.0001; software gives 0.9901, the book about 0.99).",
 f"<p>If `X` is a normally distributed random variable, what is the probability of the value `X` being within 2.58 standard deviations of the mean? Use software and round to four decimal places. {a}</p>",
 "<p>This is equivalent to asking how often the Z-score will be larger than &minus;2.58 but less than 2.58. Using software, the areas to the left of &minus;2.58 and 2.58 are 0.0049 and 0.9951. Thus, there is a `0.9951 - 0.0049 ~~ 0.99` probability that an unobserved normal random variable `X` will be within 2.58 standard deviations of `mu`.</p>\n<p style=\"text-align:center;\">$c1</p>")

q=Q(); z=q.num(1.6449,0.01,"1.6449"); lo=q.num(0.8706,0.001); hi=q.num(0.9034,0.001); it=q.ci(90,SUBJ_SOLAR,0.8706,0.9034)
q.write(S,"example_5.10_solar_90_ci.txt","Example 5.10, A 90% confidence interval for solar support",E,
 "- Seven parts, equally weighted: z*, the bounds, and the fill-in\n  interpretation. Key: 0.887 ± 1.6449 × 0.0100 = (0.8706, 0.9034); the\n  book's (0.8705, 0.9034) also counts.\n"+ABOUT_CI,
 SOLARP+f"<p>The point estimate is `hat(p) = 0.887` and the standard error is `SE ~~ 0.0100`. Create a 90% confidence interval. Round to four decimal places.</p>\n\n<p>`z^**` for 90% confidence (use software): {z}</p>\n\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n{it}",
 "<p>We first find `z^**` such that 90% of the distribution falls between `-z^**` and `z^**` in the standard normal distribution, by looking for an upper tail of 5% (the other 5% is in the lower tail): `z^** ~~ 1.6449`. The 90% confidence interval can then be computed as</p>\n<p>`hat(p) +- 1.6449 xx SE_(hat(p)) -> 0.887 +- 1.6449 xx 0.0100 -> (0.8706, 0.9034)`</p>\n<p>That is, we are 90% confident that 87.1% to 90.3% of American adults supported the expansion of solar power in 2018.</p>")

q=Q(); p=q.pe(0.82); a=q.mc(["The poll is based on a simple random sample, so the observations are independent.","The sample size is at least 30.","The sample proportion is close to 0.5.","The sample is large, so independence holds automatically."],0)
s=q.num(854.44,0.5,"1042 × 0.82 ≈ 854"); f=q.num(187.56,0.5,"1042 × 0.18 ≈ 188"); ok=q.sel(SF,0)
q.write(S,"example_5.11_ebola_point_estimate_conditions.txt","Example 5.11, Ebola poll: point estimate and conditions",E,
 "- Five parts, equally weighted: the point estimate (symbol, value),\n  independence (multiple choice), the successes and failures (nearest\n  whole number, within 0.5), and whether both are at least 10.",
 EBOLA+f"<p>What is the point estimate, and is it reasonable to use a normal distribution to model that point estimate?</p>\n\n{p}\n\n<p>Independence:<br/>{a}</p>\n\n<p>Success-failure condition (use `hat(p)`; nearest whole number): successes {s}, failures {f}</p>\n\n<p>Are both at least 10? {ok}</p>",
 "<p>The point estimate, based on a sample of size `n = 1042`, is `hat(p) = 0.82`. To check whether `hat(p)` can be reasonably modeled using a normal distribution, we check independence (the poll is based on a simple random sample) and the success-failure condition (`1042 xx hat(p) ~~ 854` and `1042 xx (1 - hat(p)) ~~ 188`, both easily greater than 10). With the conditions met, the sampling distribution of `hat(p)` can be reasonably modeled using a normal distribution.</p>")

q=Q(); a=q.num("sqrt(0.82*0.18/1042)",0.0001,"0.0119")
q.write(S,"example_5.12_ebola_standard_error.txt","Example 5.12, Ebola poll: standard error",E,
 "- One part (within 0.0001; key 0.0119, which the book rounds to 0.012).",
 EBOLA+f"<p>Estimate the standard error of `hat(p) = 0.82`, using the substitution approximation `p ~~ hat(p)` in `SE_(hat(p)) = sqrt((p(1-p))/n)`. Round to four decimal places. {a}</p>",
 "<p>We&rsquo;ll use the substitution approximation of `p ~~ hat(p) = 0.82` to compute the standard error: `SE_(hat(p)) ~~ sqrt((0.82(1 - 0.82))/1042) ~~ 0.0119`.</p>")

q=Q(); z=q.num(1.96,0.01,"1.96"); lo=q.num(0.7967,0.001); hi=q.num(0.8433,0.001); it=q.ci(95,SUBJ_EBOLA,0.7967,0.8433)
q.write(S,"example_5.13_ebola_95_ci.txt","Example 5.13, Ebola poll: a 95% confidence interval",E,
 "- Seven parts, equally weighted: z*, the bounds, and the fill-in\n  interpretation. Key: 0.82 ± 1.96 × 0.0119 = (0.7967, 0.8433); the\n  book's (0.796, 0.844), from SE = 0.012, also counts.\n"+ABOUT_CI,
 EBOLA+f"<p>The point estimate is `hat(p) = 0.82` with standard error `SE ~~ 0.0119`. Construct a 95% confidence interval for `p`, the proportion of New York adults who supported the quarantine. Round to four decimal places.</p>\n\n<p>`z^**` = {z}</p>\n\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n{it}",
 "<p>Using the standard error `SE ~~ 0.0119`, the point estimate 0.82, and `z^** = 1.96` for a 95% confidence level, the confidence interval is</p>\n<p>`text(point estimate) +- z^** xx SE -> 0.82 +- 1.96 xx 0.0119 -> (0.7967, 0.8433)`</p>\n<p>We are 95% confident that the proportion of New York adults in October 2014 who supported a quarantine for anyone who had come into contact with an Ebola patient was between 0.797 and 0.843. (The book, using `SE = 0.012`, reports 0.796 to 0.844.)</p>")

q=Q(); a=q.mc(["If we took many such samples and computed a 95% confidence interval from each, about 95% of those intervals would contain the true proportion of New York adults who supported the quarantine.","There is a 95% chance that 82% of New York adults supported the quarantine.","95% of New York adults supported the quarantine.","95% of the poll's respondents are in the interval."],0)
b=q.mc(["Not necessarily: opinions may have changed since the public safety concern of October 2014, so a new poll would be needed.","Yes: confidence intervals never change.","Yes: the sample was random.","No: the interval was computed incorrectly."],0)
q.write(S,"guided_practice_5.14_ebola_interpretation.txt","Guided Practice 5.14, Ebola poll: what does 95% confident mean?",G,"- Two parts, equally weighted, both multiple choice.",
 EBOLA+f"<p>The 95% confidence interval for the proportion of New York adults who supported the quarantine was about (0.796, 0.844).</p>\n\n<p>What does &ldquo;95% confident&rdquo; mean in this context?<br/>{a}</p>\n\n<p>Is the confidence interval still valid for the opinions of New Yorkers today?<br/>{b}</p>",
 "<p>(a) If we took many such samples and computed a 95% confidence interval for each, then about 95% of those intervals would contain the actual proportion of New York adults who supported a quarantine for anyone who has come into contact with an Ebola patient.</p>\n<p>(b) Not necessarily. The poll was taken at a time where there was a huge public safety concern. Now that people have had some time to step back, they may have changed their opinions. We would need to run a new poll if we wanted to get an estimate of the current proportion of New York adults who would support such a quarantine period.</p>")

WIND = "<p>In the same Pew Research poll of 1000 randomly sampled American adults, 84.8% supported expanding the use of wind turbines.</p>"
SUBJ_WIND = ["the proportion of all American adults who support expanding wind turbines","the proportion of the 1000 adults in the sample who support expanding wind turbines","the sample proportion in a new poll of 1000 American adults"]
q=Q(); s=q.exact(848); f=q.exact(152); ok=q.sel(["Yes: the sample is random and both counts are at least 10","No: at least one count is less than 10"],0)
p=q.pe(0.848); z=q.num(2.5758,0.01,"2.5758"); se=q.num("sqrt(0.848*0.152/1000)",0.0001,"0.0114"); lo=q.num(0.8188,0.001); hi=q.num(0.8772,0.001); it=q.ci(99,SUBJ_WIND,0.8188,0.8772)
q.write(S,"guided_practice_5.15_wind_turbines_99_ci.txt","Guided Practice 5.15, A 99% confidence interval for wind turbines",G,
 "- Thirteen parts, equally weighted: the success-failure counts (exact)\n  and the normal-model decision (drop-down), then the interval: point\n  estimate, z*, SE, bounds, and the fill-in interpretation. Key\n  (0.8188, 0.8772) with software z*; the book's (0.8186, 0.8774) counts.\n"+ABOUT_CI,
 WIND+CIF+f"<p>(a) Is it reasonable to model `hat(p)` using a normal distribution? The survey was a random sample.</p>\n<p>Successes: {s} &nbsp; Failures: {f}</p>\n<p>{ok}</p>\n\n<p>(b) Create and interpret a 99% confidence interval. Round to four decimal places.</p>\n\n{p}\n\n<p>`z^**` = {z}</p>\n<p>`SE` = {se}</p>\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n{it}",
 "<p>(a) The survey was a random sample and counts are both `>= 10` (`1000 xx 0.848 = 848` and `1000 xx 0.152 = 152`), so independence and the success-failure condition are satisfied, and `hat(p) = 0.848` can be modeled using a normal distribution.</p>\n<p>(b) The point estimate is `hat(p) = 0.848`. For a 99% confidence interval, `z^** ~~ 2.5758` (the book uses 2.58). The standard error is `SE_(hat(p)) = sqrt((0.848(1 - 0.848))/1000) ~~ 0.0114`. The interval is `0.848 +- 2.5758 xx 0.0114 -> (0.8188, 0.8772)`. We are 99% confident the proportion of American adults that support expanding the use of wind turbines in 2018 is between 81.9% and 87.7%.</p>")

q=Q(); a=q.sel(["No","Yes"],0); b=q.mc(["A confidence interval gives plausible values for the population parameter, not for future point estimates.","The new survey's proportion will definitely be in the interval.","A new survey would have exactly the same proportion.","The interval only applies to the first 90% of respondents."],0)
q.write(S,"guided_practice_5.16_ci_and_future_surveys.txt","Guided Practice 5.16, Confidence intervals and future surveys",G,"- Two parts, equally weighted: yes/no (drop-down) and the reason (multiple choice).",
 f"<p>The 90% confidence interval for the solar energy survey is 87.1% to 90.4%. If we ran the survey again, can we say that we&rsquo;re 90% confident that the new survey&rsquo;s proportion will be between 87.1% and 90.4%? {a}</p>\n\n<p>Why?<br/>{b}</p>",
 "<p>No, a confidence interval only provides a range of plausible values for a parameter, not future point estimates.</p>")

setup(S,"Confidence intervals for a proportion","ch_foundations_for_inf/HTML/5-2-confidence-intervals-for-a-proportion.html",
 [("Guided Practice 5.6","Wider or narrower?"),("Example 5.7","One interval misses p"),("Example 5.8","Solar: 95% CI"),("Guided Practice 5.9","Within 2.58 SDs"),
  ("Example 5.10","Solar: 90% CI"),("Example 5.11","Ebola: point estimate and conditions"),("Example 5.12","Ebola: SE"),("Example 5.13","Ebola: 95% CI"),
  ("Guided Practice 5.14","Ebola: what 95% confident means"),("Guided Practice 5.15","Wind turbines: 99% CI"),("Guided Practice 5.16","CIs and future surveys")],
"""All 11 items fit one reading assignment. Confidence intervals follow the
Chapter 5-6 exercise conventions (z* from software, SE to four decimal
places, the fill-in interpretation).""")

# ======================= 5.3 =======================
S = "5.3"
ROS1 = ("<p>A question from the book <em>Factfulness</em> by Hans Rosling, Anna Rosling R&ouml;nnlund, and Ola Rosling: &ldquo;How many of the world&rsquo;s 1 year old children today have been vaccinated against some disease: (a) 20%, (b) 50%, (c) 80%?&rdquo; "
        "Random guessing would give the correct answer 1-in-3 of the time. In a simple random sample of 50 college-educated adults, 24% (12 people) got it right.</p>")
ROS2 = ("<p>A second question from <em>Factfulness</em>: &ldquo;There are 2 billion children in the world today aged 0-15 years old, how many children will there be in year 2100 according to the United Nations? (a) 4 billion, (b) 3 billion, (c) 2 billion.&rdquo; "
        "Random guessing would give the correct answer 1-in-3 of the time.</p>")
COURT = "<p>A US court considers two possible claims about a defendant: she is either innocent or guilty. The jury rejects innocence only if the evidence of guilt is beyond a reasonable doubt.</p>"
COAL = "<p>Pew Research asked a random sample of 1000 American adults whether they supported the increased usage of coal to produce energy; 37% did.</p>"
NUKE = "<p>A simple random sample of 1028 US adults in March 2013 showed that 56% support nuclear arms reduction.</p>"
DEC = ["Reject H₀","Do not reject H₀"]

q=Q(); a=q.sel(["innocent","guilty"],0); b=q.sel(["innocent","guilty"],1)
q.write(S,"guided_practice_5.17_court_hypotheses.txt","Guided Practice 5.17, The court as a hypothesis test",G,"- Two parts, equally weighted (drop-downs).",
 COURT+f"<p>If we set these claims up in a hypothesis framework, the null hypothesis is that the defendant is {a}, and the alternative hypothesis is that she is {b}.</p>",
 "<p>The jury considers whether the evidence is so convincing (strong) that there is no reasonable doubt regarding the person&rsquo;s guilt; in such a case, the jury rejects innocence (the null hypothesis) and concludes the defendant is guilty (alternative hypothesis).</p>")

q=Q(); a=q.mc(["No: we need strong evidence before rejecting H₀; without data pointing one way, rejecting it tells us nothing useful.","Yes: if we don't believe H₀, we should reject it.","Yes: H₀ is always false, so it should always be rejected.","No: H₀ can never be rejected."],0)
q.write(S,"example_5.18_reject_h0_without_evidence.txt","Example 5.18, Should we reject H₀ without evidence?",E,"- One multiple-choice part.",
 ROS1.split("In a simple random sample")[0]+"</p>"+f"<p>The null hypothesis is that the proportion of college-educated adults who get the question right is the same as random guessing, 33.3%. It may seem impossible that the proportion is exactly 33.3%. If we don&rsquo;t believe the null hypothesis, should we simply reject it?<br/>{a}</p>",
 "<p>No. While we may not buy into the notion that the proportion is exactly 33.3%, the hypothesis testing framework requires that there be strong evidence before we reject the null hypothesis and conclude something more interesting. After all, even if we don&rsquo;t believe the proportion is exactly 33.3%, that doesn&rsquo;t really tell us anything useful! We would still be stuck with the original question: do people do better or worse than random guessing? Without data that strongly points in one direction or the other, it is both uninteresting and pointless to reject `H_0`.</p>")

q=Q(); a=q.mc(["H₀: the drugs are equally effective. Hₐ: the new drug performs differently (better or worse).","H₀: the new drug is better. Hₐ: the new drug is worse.","H₀: the new drug is different. Hₐ: the drugs are equally effective.","H₀: the new drug is worse. Hₐ: the new drug is better."],0)
q.write(S,"guided_practice_5.19_new_drug_hypotheses.txt","Guided Practice 5.19, Hypotheses for a new drug",G,"- One multiple-choice part.",
 f"<p>A real-world hypothesis testing situation is evaluating whether a new drug is better or worse than an existing drug at treating a particular disease. What should we use for the null and alternative hypotheses?<br/>{a}</p>",
 "<p>The null hypothesis (`H_0`) in this case is the declaration of no difference: the drugs are equally effective. The alternative hypothesis (`H_A`) is that the new drug performs differently than the original, i.e. it could perform better or worse.</p>")

SUBJ_ROS1 = ["the proportion of all college-educated adults who answer the vaccination question correctly","the proportion of the 50 adults in the sample who answered correctly","the sample proportion in a new sample of 50 college-educated adults"]
q=Q(); ind=q.mc(["The data come from a simple random sample, so the observations are independent.","The sample size is at least 30.","The sample proportion is close to 0.5.","The sample is large, so independence holds automatically."],0)
s=q.exact(12); f=q.exact(38); ok=q.sel(SF,0); p=q.pe(0.24); se=q.num("sqrt(0.24*0.76/50)",0.0001,"0.0604"); z=q.num(1.96,0.01,"1.96")
lo=q.num(0.1216,0.001); hi=q.num(0.3584,0.001); it=q.ci(95,SUBJ_ROS1,0.1216,0.3584)
q.write(S,"example_5.20_vaccination_question_ci.txt","Example 5.20, The vaccination question: a 95% confidence interval",E,
 "- Thirteen parts, equally weighted, in the Check and Calculate steps plus\n  the interpretation: independence, the success-failure counts (exact,\n  using p̂), whether both are at least 10, point estimate, SE, z*, bounds,\n  and the fill-in interpretation. Key (0.1216, 0.3584); the book's (0.122,\n  0.358), from SE = 0.060, also counts.\n"+ABOUT_CI,
 ROS1+CIF+f"<p>Check whether it is reasonable to construct a confidence interval for `p` using the sample data, and if so, construct a 95% confidence interval. Round to four decimal places.</p>\n\n<p><strong>Check</strong></p>\n<p>Independence:<br/>{ind}</p>\n<p>Success-failure (use `hat(p)`): successes {s}, failures {f}</p>\n<p>Are both at least 10? {ok}</p>\n\n<p><strong>Calculate</strong></p>\n{p}\n<p>`SE` = {se}</p>\n<p>`z^**` = {z}</p>\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n<p><strong>Conclude</strong></p>\n{it}",
 "<p>The conditions are met for `hat(p)` to be approximately normal: the data come from a simple random sample (satisfies independence), and `n hat(p) = 12` and `n(1 - hat(p)) = 38` are both at least 10 (success-failure condition). To construct the confidence interval, we will need to identify the point estimate (`hat(p) = 0.24`), the critical value for the 95% confidence level (`z^** = 1.96`), and the standard error of `hat(p)` (`SE_(hat(p)) = sqrt(hat(p)(1 - hat(p))/n) ~~ 0.0604`):</p>\n<p>`0.24 +- 1.96 xx 0.0604 -> (0.1216, 0.3584)`</p>\n<p>We are 95% confident that the proportion of all college-educated adults to correctly answer this particular question about infant vaccination is between 12.2% and 35.8%.</p>")

q=Q(); a=q.mc(["Failing to reject H₀ does not mean H₀ is true; there may be a real difference we could not detect with a sample of only 50.","The confidence interval proves the adults were guessing.","The sample proportion was exactly 1/3.","The adults were shown to know the answer."],0)
q.write(S,"example_5.21_cannot_conclude_guessing.txt","Example 5.21, Why we can't conclude they guessed",E,"- One multiple-choice part.",
 ROS1+f"<p>The 95% confidence interval for the proportion who answer correctly is about (0.122, 0.358). It contains 0.333, so we fail to reject `H_0: p = 0.333`. Why can&rsquo;t we conclude that college-educated adults simply guessed on the infant vaccination question?<br/>{a}</p>",
 "<p>While we failed to reject `H_0`, that does not necessarily mean the null hypothesis is true. Perhaps there was an actual difference, but we were not able to detect it with the relatively small sample of 50.</p>")

q=Q(); h=q.hyp(0.333,0.001,"0.333 (or 1/3)")
q.write(S,"guided_practice_5.22_children_2100_hypotheses.txt","Guided Practice 5.22, Hypotheses for the children-in-2100 question",G,
 "- Six parts, equally weighted.\n"+ABOUT_HYP+"\n- The null value is accepted within 0.001 (0.333 or 0.3333).",
 ROS2+f"<p>Set up appropriate hypotheses to evaluate whether college-educated adults are better or worse than random guessing on this question. Use `p` for the proportion of all college-educated adults who answer correctly.</p>\n\n{h}",
 "<p>`H_0`: the proportion who get the answer correct is the same as random guessing: 1-in-3, or `p = 0.333`. `H_A`: the proportion who get the answer correct is different than random guessing, `p != 0.333`.</p>\n<p>(The correct answer to the question is 2 billion. While the world population is projected to increase, the average age is also expected to rise: most of the population growth will happen in older age groups.)</p>")

ROS2D = ROS2 + "<p>In a simple random sample of 228 college-educated adults, 34 (14.9%) selected the correct answer, 2 billion.</p>"
q=Q(); ind=q.mc(["The data are from a simple random sample, so the observations are independent.","The sample size is at least 30.","The sample proportion is close to 0.5.","The sample is large, so independence holds automatically."],0)
s=q.exact(34); f=q.exact(194); ok=q.sel(["Yes: both conditions hold, so p̂ can be modeled with a normal distribution","No: the success-failure condition fails"],0)
q.write(S,"guided_practice_5.23_children_2100_conditions.txt","Guided Practice 5.23, Children in 2100: can we use a normal model?",G,
 "- Four parts, equally weighted: independence (multiple choice), the\n  success-failure counts using p̂ (exact), and the decision (drop-down).",
 ROS2D+f"<p>Can we model the sample proportion using a normal distribution and construct a confidence interval?</p>\n\n<p>Independence:<br/>{ind}</p>\n<p>Success-failure (use `hat(p)`): successes {s}, failures {f}</p>\n<p>{ok}</p>",
 "<p>We check both conditions, which are satisfied, so it is reasonable to use a normal distribution for `hat(p)`: <strong>Independence.</strong> Since the data are from a simple random sample, the observations are independent. <strong>Success-failure.</strong> We&rsquo;ll use `hat(p)` in place of `p` to check: `n hat(p) = 34` and `n(1 - hat(p)) = 194`. Both are greater than 10, so the success-failure condition is satisfied.</p>")

SUBJ_ROS2 = ["the proportion of all college-educated adults who answer the children-in-2100 question correctly","the proportion of the 228 adults in the sample who answered correctly","the sample proportion in a new sample of 228 college-educated adults"]
q=Q(); p=q.pe(0.1491,0.0002,"34/228 ≈ 0.1491"); se=q.num("sqrt((34/228)*(194/228)/228)",0.0001,"0.0236"); z=q.num(1.96,0.01,"1.96"); lo=q.num(0.1029,0.001); hi=q.num(0.1953,0.001)
it=q.ci(95,SUBJ_ROS2,0.1029,0.1953); inn=q.sel(["No","Yes"],0); d=q.sel(DEC,0)
cc=q.mc(["The data provide strong evidence that college-educated adults do worse than random guessing on this question.","The data provide strong evidence that college-educated adults do better than random guessing on this question.","The data do not provide strong evidence of a difference from random guessing.","The data prove college-educated adults were guessing."],0,shuffle=False)
q.write(S,"example_5.24_children_2100_ci_and_test.txt","Example 5.24, Children in 2100: a confidence interval and a test",E,
 "- Thirteen parts, equally weighted: the interval (point estimate, SE, z*,\n  bounds, fill-in interpretation), then the test using the interval:\n  whether 0.333 is in it (drop-down), the decision (drop-down), and the\n  conclusion (multiple choice, not shuffled; the direction follows the\n  interval, which lies below 0.333). Key (0.1029, 0.1953); the book's\n  (0.103, 0.195), from SE = 0.024, also counts.\n"+ABOUT_CI,
 ROS2D+CIF+f"<p>Compute a 95% confidence interval for the fraction of college-educated adults who answer the children-in-2100 question correctly, and use it to evaluate `H_0: p = 0.333` versus `H_A: p != 0.333`. The conditions for a normal model are met. Round to four decimal places.</p>\n\n{p}\n<p>`SE` = {se}</p>\n<p>`z^**` = {z}</p>\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n{it}\n\n<p>Is the null value, 0.333, in the confidence interval? {inn}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>To compute the standard error, we&rsquo;ll again use `hat(p)` in place of `p`: `SE_(hat(p)) = sqrt((hat(p)(1 - hat(p)))/n) = sqrt((0.149(1 - 0.149))/228) ~~ 0.0236`. The 95% confidence interval is `hat(p) +- z^** xx SE -> 0.149 +- 1.96 xx 0.0236 -> (0.1029, 0.1953)`.</p>\n<p>Because the null value, `p_0 = 0.333`, is not in the confidence interval, a population proportion of 0.333 is implausible and we reject the null hypothesis. That is, the data provide statistically significant evidence that the actual proportion of college adults who get the children-in-2100 question correct is different from random guessing. Because the entire 95% confidence interval is below 0.333, we can conclude college-educated adults do worse than random guessing on this question.</p>\n<p>One subtle consideration is that we used a 95% confidence interval. It&rsquo;s possible to come to a different conclusion if using a different confidence level, so when we make a conclusion based on a confidence interval, we should be clear what confidence level we used.</p>")

ERR = ["An innocent defendant is wrongly convicted.","A guilty defendant is not convicted.","A guilty defendant is correctly convicted.","An innocent defendant is correctly found not guilty."]
q=Q(); a=q.mc(ERR,0,shuffle=False); b=q.mc(ERR,1,shuffle=False)
q.write(S,"guided_practice_5.25_court_error_types.txt","Guided Practice 5.25, Type 1 and Type 2 Errors in court",G,"- Two parts, equally weighted, multiple choice (the same four choices, not shuffled).",
 COURT+f"<p>The defendant is either innocent (`H_0`) or guilty (`H_A`). A <em>Type 1 Error</em> is rejecting `H_0` when it is actually true; a <em>Type 2 Error</em> is failing to reject `H_0` when `H_A` is actually true.</p>\n\n<p>What does a Type 1 Error represent in this context?<br/>{a}</p>\n\n<p>What does a Type 2 Error represent?<br/>{b}</p>",
 "<p>If the court makes a Type 1 Error, this means the defendant is innocent (`H_0` true) but wrongly convicted. Note that a Type 1 Error is only possible if we&rsquo;ve rejected the null hypothesis. A Type 2 Error means the court failed to reject `H_0` (i.e. failed to convict the person) when she was in fact guilty (`H_A` true). Note that a Type 2 Error is only possible if we have failed to reject the null hypothesis.</p>")

q=Q(); a=q.mc(["Raise the standard for conviction (e.g. \"beyond a conceivable doubt\"); this would make more Type 2 Errors, since it is harder to convict the guilty.","Raise the standard for conviction; this would also make fewer Type 2 Errors.","Lower the standard for conviction; this would make fewer Type 2 Errors.","Type 1 Errors cannot be reduced."],0)
q.write(S,"example_5.26_reduce_type_1_errors.txt","Example 5.26, Reducing Type 1 Errors in court",E,"- One multiple-choice part.",
 COURT+f"<p>A Type 1 Error in court means wrongly convicting an innocent defendant. How could we reduce the Type 1 Error rate in US courts, and what influence would this have on the Type 2 Error rate?<br/>{a}</p>",
 "<p>To lower the Type 1 Error rate, we might raise our standard for conviction from &ldquo;beyond a reasonable doubt&rdquo; to &ldquo;beyond a conceivable doubt&rdquo; so fewer people would be wrongly convicted. However, this would also make it more difficult to convict the people who are actually guilty, so we would make more Type 2 Errors.</p>")

q=Q(); a=q.mc(["Lower the standard for conviction (e.g. \"beyond a little doubt\"); this would make more Type 1 Errors (more wrongful convictions).","Lower the standard for conviction; this would also make fewer Type 1 Errors.","Raise the standard for conviction; this would make fewer Type 1 Errors.","Type 2 Errors cannot be reduced."],0)
q.write(S,"guided_practice_5.27_reduce_type_2_errors.txt","Guided Practice 5.27, Reducing Type 2 Errors in court",G,"- One multiple-choice part.",
 COURT+f"<p>A Type 2 Error in court means failing to convict a guilty defendant. How could we reduce the Type 2 Error rate in US courts, and what influence would this have on the Type 1 Error rate?<br/>{a}</p>",
 "<p>To lower the Type 2 Error rate, we want to convict more guilty people. We could lower the standards for conviction from &ldquo;beyond a reasonable doubt&rdquo; to &ldquo;beyond a little doubt&rdquo;. Lowering the bar for guilt will also result in more wrongful convictions, raising the Type 1 Error rate.</p>")

q=Q(); h=q.hyp(0.5)
q.write(S,"example_5.28_coal_hypotheses.txt","Example 5.28, Coal: setting up the hypotheses",E,"- Six parts, equally weighted.\n"+ABOUT_HYP,
 COAL.replace("; 37% did","")+f"<p>Set up hypotheses to evaluate whether a majority of American adults support or oppose the increased usage of coal. Let `p` represent the proportion of all American adults who support it.</p>\n\n{h}",
 "<p>The uninteresting result is that there is no majority either way: half of Americans support and the other half oppose expanding the use of coal to produce energy. The alternative hypothesis would be that there is a majority support or oppose (though we do not know which one!). `H_0: p = 0.5` and `H_A: p != 0.5`. In this case, the null value is `p_0 = 0.5`.</p>")

q=Q(); s=q.exact(500); f=q.exact(500); u=q.sel(["the null value, p₀ = 0.5","the sample proportion, p̂ = 0.37"],0); m=q.num(0.5,0.0001); se=q.num("sqrt(0.25/1000)",0.0001,"0.0158")
q.write(S,"example_5.29_coal_null_distribution.txt","Example 5.29, Coal: the null distribution of p̂",E,
 "- Five parts, equally weighted: the success-failure counts under H0\n  (exact), which proportion is used (drop-down), and the mean and SE of\n  the null distribution (within 0.0001; SE key 0.0158, which the book\n  rounds to 0.016).",
 COAL+f"<p>We test `H_0: p = 0.5` against `H_A: p != 0.5`. Does 37% represent a real difference from 50%? What would the sampling distribution of `hat(p)` look like if the null hypothesis were true? The poll was a simple random sample, so independence holds.</p>\n\n<p>Success-failure condition under `H_0`: `np` = {s}, `n(1 - p)` = {f}</p>\n\n<p>For a hypothesis test, the success-failure condition and the standard error use {u}.</p>\n\n<p>Mean of the null distribution: {m}</p>\n<p>Standard error (four decimal places): {se}</p>",
 "<p><strong>Independence.</strong> The poll was based on a simple random sample, so independence is satisfied. <strong>Success-failure.</strong> `np stackrel(H_0)(=) 1000 xx 0.5 = 500` and `n(1-p) stackrel(H_0)(=) 1000 xx (1 - 0.5) = 500` are both at least 10. Note that the success-failure condition was checked using the null value, `p_0 = 0.5`; this is the first procedural difference from confidence intervals.</p>\n<p>Next, we compute the standard error, again using the null value: `SE_(hat(p)) = sqrt((0.5 xx (1 - 0.5))/1000) ~~ 0.0158`. This marks the other procedural difference from confidence intervals. If the null hypothesis were true, the sample proportion should follow a normal distribution with mean 0.5 and a standard error of about 0.016.</p>")

q=Q(); z=q.rng(-8.125,-8.2219,"-8.13 (with SE = 0.016) or -8.22 (with SE = 0.0158)"); pv=q.num(0,0.002,"0.0000 (about 4.4 × 10⁻¹⁶)")
w=q.mc(["Values of p̂ at least as far into the upper tail (beyond 0.63) are just as extreme, since the test is two-sided.","The normal distribution has total area 2.","The sample size is large.","To make the p-value smaller."],0)
q.write(S,"example_5.30_coal_p_value.txt","Example 5.30, Coal: the p-value",E,
 "- Three parts, equally weighted: Z (two decimal places; accepts -8.13,\n  from the book's SE = 0.016, through -8.22, from SE = 0.0158), the\n  two-sided p-value (four decimal places, so 0.0000; within 0.002 as in\n  the exercises), and why the tail is doubled (multiple choice).\n- The book also mentions the normal table; this version uses software only.",
 COAL+f"<p>If the null hypothesis `H_0: p = 0.5` were true, `hat(p)` would follow a normal distribution with mean 0.5 and standard error about 0.016. Determine the chance of finding `hat(p)` at least as far into the tails as 0.37. Use software.</p>\n\n<p>Z-score (two decimal places): {z}</p>\n\n<p>p-value (four decimal places): {pv}</p>\n\n<p>Why do we double the lower tail area?<br/>{w}</p>",
 "<p>Since `hat(p)` is so far out in the tail, we know the tail area is going to be very small. We compute the Z-score using the mean of 0.5 and the standard error of 0.016: `Z = (0.37 - 0.5)/0.016 ~~ -8.13` (with the unrounded standard error, 0.0158, `Z ~~ -8.22`). Using software, the lower tail area is about `2.2 xx 10^(-16)`.</p>\n<p>The potential `hat(p)`&rsquo;s in the upper tail beyond 0.63 also represent observations at least as extreme as the observed value of 0.37. To account for these values, we double the lower tail to get the p-value: about `4.4 xx 10^(-16)`, which is 0.0000 to four decimal places. The p-value represents the probability of observing such an extreme sample proportion by chance, if the null hypothesis were true.</p>")

q=Q(); d=q.sel(DEC,0)
cc=q.mc(["The data provide strong evidence against H₀; since p̂ = 0.37 is below 0.5, a majority of Americans do not support expanding coal-powered energy.","The data provide strong evidence against H₀; since p̂ = 0.37 is below 0.5, a majority of Americans support expanding coal-powered energy.","The data do not provide strong evidence of a majority either way.","The data prove that exactly 37% of Americans support expanding coal."],0,shuffle=False)
q.write(S,"example_5.31_coal_conclusion.txt","Example 5.31, Coal: evaluating the hypotheses",E,
 "- Two parts, equally weighted: the decision (drop-down) and the\n  conclusion (multiple choice, not shuffled; the direction follows the\n  sign of p̂ - 0.5).",
 COAL+f"<p>We tested `H_0: p = 0.5` against `H_A: p != 0.5` and found a p-value of about `4.4 xx 10^(-16)`. Evaluate the hypotheses using the significance level `alpha = 0.05`.</p>\n\n<p>Decision: {d}</p>\n\n<p>Conclusion:<br/>{cc}</p>",
 "<p>If the null hypothesis were true, there&rsquo;s only an incredibly small chance of observing such an extreme deviation of `hat(p)` from 0.5. Formally, when we evaluate a hypothesis test, we compare the p-value to the significance level, which in this case is `alpha = 0.05`. Since the p-value is less than `alpha`, we reject the null hypothesis. That is, the data provide strong evidence against `H_0`. The data indicate the direction of the difference: a majority of Americans do not support expanding the use of coal-powered energy.</p>")

q=Q(); h=q.hyp(0.5)
q.write(S,"guided_practice_5.32_nuclear_arms_hypotheses.txt","Guided Practice 5.32, Nuclear arms reduction: hypotheses",G,"- Six parts, equally weighted.\n"+ABOUT_HYP,
 f"<p>Do a majority of Americans support or oppose nuclear arms reduction? Set up hypotheses to evaluate this question, where `p` is the proportion of all Americans who support nuclear arms reduction.</p>\n\n{h}",
 "<p>We would like to understand if a majority supports or opposes, or ultimately, if there is no difference. If `p` is the proportion of Americans who support nuclear arms reduction, then `H_0: p = 0.50` and `H_A: p != 0.50`.</p>")

q=Q(); h=q.hyp(0.5); p=q.pe(0.56)
ind=q.mc(["The poll was a simple random sample of US adults, so the observations are independent.","The sample size is at least 30.","The sample proportion is close to 0.5.","The sample is large, so independence holds automatically."],0)
s=q.exact(514); f=q.exact(514); ok=q.sel(SF,0)
se=q.num("sqrt(0.25/1028)",0.0001,"0.0156"); z=q.num(3.85,0.01,"(0.56 - 0.50)/0.0156 ≈ 3.85"); pv=q.num(0.0001,0.002,"0.0001 (the book, from tail areas rounded to 0.0001, gives 0.0002)")
d=q.sel(DEC,0)
cc=q.mc(["The data do not provide strong evidence of a majority either way.","The data provide strong evidence against H₀; since p̂ = 0.56 is above 0.5, a majority of Americans supported nuclear arms reduction.","The data provide strong evidence against H₀; since p̂ = 0.56 is above 0.5, a majority of Americans opposed nuclear arms reduction.","The data prove that exactly 56% of Americans supported nuclear arms reduction."],1,shuffle=False)
q.write(S,"example_5.33_nuclear_arms_test.txt","Example 5.33, Nuclear arms reduction: a hypothesis test",E,
 """- Seventeen parts, equally weighted, in the Prepare-Check-Calculate-
  Conclude steps, as in the Chapter 5 exercises:
    Prepare: H0 and HA, and the point estimate (symbol drop-down, value);
    Check: independence (multiple choice), the successes and failures
      using p0 (exact), and whether both are at least 10;
    Calculate: SE using p0 (within 0.0001), Z (within 0.01), and the
      two-sided p-value (within 0.002; key 0.0001, book 0.0002);
    Conclude: the decision and the conclusion (not shuffled; the
      direction follows the sign of p̂ - 0.5).
"""+ABOUT_HYP,
 NUKE+f"<p>Does this provide convincing evidence that a majority of Americans supported (or opposed) nuclear arms reduction at the 5% significance level? Use `p` for the proportion of all US adults who support it. Round to four decimal places, except the test statistic (two).</p>\n\n<p style=\"font-size:1.15em; margin:1.2em 0 0.3em 0;\"><strong>Prepare</strong></p>\n{h}\n{p}\n\n<p style=\"font-size:1.15em; margin:1.2em 0 0.3em 0;\"><strong>Check</strong></p>\n<p>Independence:<br/>{ind}</p>\n<p>Success-failure condition: successes {s}, failures {f}</p>\n<p>Are both at least 10? {ok}</p>\n\n<p style=\"font-size:1.15em; margin:1.2em 0 0.3em 0;\"><strong>Calculate</strong></p>\n<p>Standard error: `SE` = {se}</p>\n<p>Test statistic: `Z` = {z}</p>\n<p>p-value: {pv}</p>\n\n<p style=\"font-size:1.15em; margin:1.2em 0 0.3em 0;\"><strong>Conclude</strong></p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p><strong>Prepare.</strong> `H_0: p = 0.5`, `H_A: p != 0.5`. The point estimate is `hat(p) = 0.56`.</p>\n<p><strong>Check.</strong> The poll was of a simple random sample of US adults, meaning the observations are independent. In a one-proportion hypothesis test, the success-failure condition is checked using the null proportion: `n p_0 = n(1 - p_0) = 1028 xx 0.5 = 514 >= 10`. With these conditions verified, we can model `hat(p)` using a normal model.</p>\n<p><strong>Calculate.</strong> The null value is used again for the standard error: `SE_(hat(p)) = sqrt((0.5(1 - 0.5))/1028) ~~ 0.0156`. The test statistic is `Z = (0.56 - 0.50)/0.0156 ~~ 3.85`. The upper tail area is about 0.0001, and we double this tail area to get the p-value: about 0.0001 to four decimal places with software (0.0002 in the book).</p>\n<p><strong>Conclude.</strong> Because the p-value is smaller than 0.05, we reject `H_0`. The poll provides convincing evidence that a majority of Americans supported nuclear arms reduction efforts in March 2013.</p>")

q=Q(); a=q.sel(["0.05","0.01","0.10"],0); b=q.mc(["Neither a Type 1 nor a Type 2 Error would be dangerous or much more expensive than the other.","A Type 1 Error would be dangerous.","A Type 2 Error would be dangerous.","The company should never change the significance level."],0)
q.write(S,"example_5.34_hinge_significance_level.txt","Example 5.34, Door hinges: change the significance level?",E,"- Two parts, equally weighted: the level (drop-down) and the reason (multiple choice).",
 f"<p>A car manufacturer is considering a new, higher quality machine that constructs vehicle door hinges. They will save money in the long run if the new machine produces flawed hinges less than 0.2% of the time, and lose money if the rate is more than 0.2%. The null hypothesis is that the rate of flawed hinges is 0.2%, and the alternative is that it is different than 0.2%.</p>\n\n<p>Which significance level seems reasonable? {a}</p>\n\n<p>Why?<br/>{b}</p>",
 "<p>The null hypothesis would be that the rate of flawed hinges is 0.2%, while the alternative is that the rate is different than 0.2%. This decision is just one of many that have a marginal impact on the car and company. A significance level of 0.05 seems reasonable since neither a Type 1 or Type 2 Error should be dangerous or (relatively) much more expensive.</p>")

q=Q(); a=q.sel(["0.10","0.05","0.01"],0); b=q.mc(["Because safety is involved, the company should be eager to switch (reject H₀) even if the evidence of better safety is only moderately strong.","Because the parts are more expensive, the company needs very strong evidence.","Because safety parts never fail.","Because a Type 1 Error would be dangerous here."],0)
q.write(S,"example_5.35_safety_parts_significance_level.txt","Example 5.35, Safety parts: change the significance level?",E,"- Two parts, equally weighted: the level (drop-down) and the reason (multiple choice).",
 f"<p>The same car manufacturer is considering a slightly more expensive supplier for parts related to safety. If the durability of these safety components is shown to be better than the current supplier&rsquo;s, they will switch manufacturers. The null hypothesis is that the suppliers&rsquo; parts are equally reliable.</p>\n\n<p>Which significance level might be appropriate? {a}</p>\n\n<p>Why?<br/>{b}</p>",
 "<p>The null hypothesis would be that the suppliers&rsquo; parts are equally reliable. Because safety is involved, the car company should be eager to switch to the slightly more expensive manufacturer (reject `H_0`), even if the evidence of increased safety is only moderately strong. A slightly larger significance level, such as `alpha = 0.10`, might be appropriate.</p>")

q=Q(); a=q.mc(["H₀: the part is not broken. Hₐ: the part is broken.","H₀: the part is broken. Hₐ: the part is not broken.","H₀: the machine works. Hₐ: the machine does not work.","H₀: the part is expensive. Hₐ: the part is cheap."],0); b=q.sel(["0.01","0.05","0.10"],0)
q.write(S,"guided_practice_5.36_expensive_part.txt","Guided Practice 5.36, An expensive machine part",G,"- Two parts, equally weighted: the hypotheses (multiple choice) and the level (drop-down).",
 f"<p>A part inside of a machine is very expensive to replace. However, the machine usually functions properly even if this part is broken, so the part is replaced only if we are extremely certain it is broken based on a series of measurements.</p>\n\n<p>Appropriate hypotheses:<br/>{a}</p>\n\n<p>An appropriate significance level: {b}</p>",
 "<p>Here the null hypothesis is that the part is not broken, and the alternative is that it is broken. If we don&rsquo;t have sufficient evidence to reject `H_0`, we would not replace the part. Failing to fix the part if it is broken is not very problematic, and replacing the part is expensive. Thus, we should require very strong evidence against `H_0` before we replace the part. Choose a small significance level, such as `alpha = 0.01`.</p>")

q=Q(); a=q.mc(["A one-sided test in the expected direction (stents help) would have limited the researchers' ability to identify the harm that stents actually caused.","A two-sided test always gives a smaller p-value.","One-sided tests cannot be used with medical data.","The sample size was too small for a one-sided test."],0)
q.write(S,"example_5.37_why_two_sided_for_stents.txt","Example 5.37, Why a two-sided test mattered for stents",E,"- One multiple-choice part.",
 f"<p>In Section 1.1, doctors studied whether stents would help people who had a high risk of stroke. The researchers believed the stents would help. Unfortunately, the data showed the opposite: patients who received stents actually did worse. Why was using a two-sided test so important in this context?<br/>{a}</p>",
 "<p>Before the study, researchers had reason to believe that stents would help patients since existing research suggested stents helped in patients with heart attacks. It would surely have been tempting to use a one-sided test in this situation, and had they done this, they would have limited their ability to identify potential harm to patients.</p>")

q=Q(); a=q.num(0.10,0.0001,"0.10"); b=q.mc(["Picking the direction after seeing the data means rejecting H₀ in either 5% tail, so the real Type 1 Error rate is 0.10, not 0.05.","One-sided tests always give the wrong answer.","The p-value would be negative.","It would make the Type 1 Error rate smaller."],0)
q.write(S,"example_5.38_one_sided_after_seeing_data.txt","Example 5.38, Why not a one-sided test in the direction of the data?",E,"- Two parts, equally weighted: the effective Type 1 Error rate (within 0.0001) and the reason (multiple choice).",
 f"<p>Imagine we could pick the direction of a one-sided test after seeing the data, using `alpha = 0.05`: if `hat(p)` is below the null value we test `p &lt; p_0`, and if it is above we test `p &gt; p_0`.</p>\n\n<p>If `H_0` were true, what would the actual Type 1 Error rate be? {a}</p>\n\n<p>Why can&rsquo;t we simply run a one-sided test that goes in the direction of the data?<br/>{b}</p>",
 "<p>We&rsquo;ve been building a careful framework that controls for the Type 1 Error, which is the significance level `alpha` in a hypothesis test. If `hat(p)` is smaller than the null value, then a one-sided test where `p &lt; p_0` would mean that any observation in the lower 5% tail of the null distribution would lead to us rejecting `H_0`. If `hat(p)` is larger than the null value, a one-sided test where `p &gt; p_0` would reject for any observation in the upper 5% tail. Then if `H_0` were true, there&rsquo;s a 10% chance of being in one of the two tails, so our testing error is actually `alpha = 0.10`, not 0.05. That is, not being careful about when to use one-sided tests effectively undermines the methods we&rsquo;re working so hard to develop and utilize.</p>")

items = [("Guided Practice 5.17","The court as a hypothesis test"),("Example 5.18","Reject H0 without evidence?"),("Guided Practice 5.19","Hypotheses for a new drug"),
 ("Example 5.20","Vaccination question: 95% CI"),("Example 5.21","Why we can't conclude they guessed"),("Guided Practice 5.22","Children in 2100: hypotheses"),
 ("Guided Practice 5.23","Children in 2100: normal model?"),("Example 5.24","Children in 2100: CI and test"),("Guided Practice 5.25","Type 1 and 2 Errors in court"),
 ("Example 5.26","Reducing Type 1 Errors"),("Guided Practice 5.27","Reducing Type 2 Errors"),("Example 5.28","Coal: hypotheses"),("Example 5.29","Coal: null distribution"),
 ("Example 5.30","Coal: p-value"),("Example 5.31","Coal: conclusion"),("Guided Practice 5.32","Nuclear arms: hypotheses"),("Example 5.33","Nuclear arms: full test (PCCC)"),
 ("Example 5.34","Door hinges: significance level"),("Example 5.35","Safety parts: significance level"),("Guided Practice 5.36","An expensive machine part"),
 ("Example 5.37","Why two-sided for stents (extra material)"),("Example 5.38","One-sided after seeing data (extra material)")]
setup(S,"Hypothesis testing for a proportion","ch_foundations_for_inf/HTML/5-3-hypothesis-testing-for-a-proportion.html",items,
"""This is a heavy section (22 items), so here is a suggested CORE assignment
of 14 items; the other 8 work as extra reading/practice.

  CORE:  GP 5.17, GP 5.19, Example 5.20, Example 5.21, GP 5.22,
         Example 5.24, GP 5.25, Example 5.28, Example 5.29, Example 5.30,
         Example 5.31, Example 5.33, Example 5.35, Example 5.37
  EXTRA: Example 5.18, GP 5.23, Example 5.26, GP 5.27, GP 5.32,
         Example 5.34, GP 5.36, Example 5.38

All tests are two-sided, with the direction of a rejection read from the
point estimate, as in the exercises. Example 5.33 is a full Prepare-Check-
Calculate-Conclude test. Examples 5.37 and 5.38 are the section's
one-sided "extra material" (both explain why the book uses two-sided
tests); they are left as the book has them. The book's p-value
discussion mentions the normal table; these versions use software only.""")
print("done")
