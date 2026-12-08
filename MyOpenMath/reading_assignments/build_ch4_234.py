import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oi_reading_lib import *
from oi_normal import curve
E, G = "Example", "Guided Practice"
def T(rows, head=None):
    s = '<table style="border-collapse:collapse; margin:0.5em auto;">\n'
    if head: s += "<tr>" + "".join(f'<th style="padding:0.2em 0.7em;">{h}</th>' for h in head) + "</tr>\n"
    for r in rows: s += "<tr>" + "".join(f'<td style="padding:0.2em 0.7em; text-align:center;">{c}</td>' for c in r) + "</tr>\n"
    return s + "</table>"
def IMG(v): return f'<p style="text-align:center;">${v}</p>'
def calc(i, expr, show):
    return f'$answer[{i}] = "{expr}"\n$abstolerance[{i}] = 0.00005\n$showanswer[{i}] = "{show}"\n'
CALC = "- Probability boxes are \"calculated\": an exact expression (e.g. 0.3*0.7) or a\n  decimal rounded to four places, within 0.00005."
P4 = "Give probabilities to four decimal places (or as an exact expression such as 0.3*0.7)."

# ======================= 4.2 =======================
S = "4.2"
GEOM = ("<p>If the probability of a success in one trial is `p`, the trials are independent, and we count the trials until the first success, the number of trials follows a <em>geometric distribution</em>: "
        "the probability the first success is on the `n`th trial is `(1 - p)^(n-1) p`, with mean `mu = 1/p` and standard deviation `sigma = sqrt((1 - p)/p^2)`.</p>")
INS = "<p>An insurance company is drawing people at random to find a case where the person did not exceed her (or his) deductible; call this a <em>success</em>. The probability a person will not exceed her deductible is 0.7.</p>"
write(S,"example_4.22_first_success_deductible.txt","Example 4.22, Waiting for the first success",E,
"- Four parts, equally weighted: three probabilities (calculated) and the\n  general formula (multiple choice).\n"+CALC,"calculated,calculated,calculated,choices",
calc(0,"0.7","0.7")+calc(1,"0.3*0.7","(0.3)(0.7) = 0.21")+calc(2,"0.3^2*0.7","(0.3)(0.3)(0.7) = 0.063")
+ mc(3,["(0.3)^(n−1)(0.7)","(0.7)^(n−1)(0.3)","(0.3)^n(0.7)","n(0.3)(0.7)"],0),
INS+f"<p>{P4}</p>\n\n<p>Probability the first person is the first success: [AB0]</p>\n<p>Probability the second person is the first success: [AB1]</p>\n<p>Probability the third person is the first success: [AB2]</p>\n\n<p>Probability the first success is the `n`th person:<br/>[AB3]</p>",
"<p>The probability of stopping after the first person is just the chance the first person will not hit her deductible: 0.7. The probability the second person is the first to not hit her deductible is `P(text(the first will, the second won't)) = (0.3)(0.7) = 0.21`. Likewise, the probability it will be the third case is `(0.3)(0.3)(0.7) = 0.063`. If the first success is on the `n`th person, then there are `n - 1` failures and finally 1 success, which corresponds to the probability `(0.3)^(n-1)(0.7)`. This is the same as `(1 - 0.7)^(n-1)(0.7)`.</p>")

write(S,"guided_practice_4.23_expected_cases_to_check.txt","Guided Practice 4.23, How many cases to check?",G,
"- One part (within 0.005, so 1.43 or 10/7 to the hundredths).","number",num(0,"1/0.7",0.005,"1/0.7 &asymp; 1.43"),
INS+GEOM+"<p>How many cases should we expect to check to find the first success? Round to two decimal places. [AB0]</p>",
"<p>We would expect to see about `1/0.7 ~~ 1.43` individuals to find the first success.</p>")

write(S,"example_4.24_success_within_three.txt","Example 4.24, A success within the first 3 cases",E,"- One part (calculated; 0.973).\n"+CALC,"calculated",
calc(0,"0.7+0.3*0.7+0.3^2*0.7","0.7 + 0.21 + 0.063 = 0.9730"),
INS+GEOM+f"<p>What is the chance that we would find the first success within the first 3 cases? {P4}</p>\n\n<p>[AB0]</p>",
"<p>This is the chance it is the first (`n = 1`), second (`n = 2`), or third (`n = 3`) case is the first success, which are three disjoint outcomes. Because the individuals in the sample are randomly sampled from a large population, they are independent. We compute the probability of each case and add the separate results:</p>\n<p>`P(n = 1, 2, text( or ) 3) = (0.3)^0(0.7) + (0.3)^1(0.7) + (0.3)^2(0.7) = 0.973`</p>\n<p>There is a probability of 0.973 that we would find a successful case within 3 cases.</p>")

write(S,"guided_practice_4.25_complement_shortcut.txt","Guided Practice 4.25, A more clever way",G,
"- Two parts, equally weighted (calculated): the complement and the\n  answer.\n"+CALC,"calculated,calculated",
calc(0,"0.3^3","0.3^3 = 0.0270")+calc(1,"1-0.3^3","1 - 0.027 = 0.9730"),
INS+f"<p>In Example 4.24 we found the probability of a success within the first 3 cases by adding three probabilities. Use the complement instead. {P4}</p>\n\n<p>Probability of no success in the first 3 trials: [AB0]</p>\n\n<p>Probability of a success within the first 3 trials: [AB1]</p>",
"<p>First find the probability of the complement: `P(text(no success in first 3 trials)) = 0.3^3 = 0.027`. Next, compute one minus this probability: `1 - 0.027 = 0.973`.</p>")

write(S,"example_4.26_car_insurer_mean_and_sd.txt","Example 4.26, Expected number of driver files",E,
"- Two parts, equally weighted, two decimal places (within 0.005).","number,number",
num(0,"1/0.88",0.005,"1/0.88 &asymp; 1.14")+num(1,"sqrt(0.12/0.88^2)",0.005,"sqrt(0.12/0.88^2) &asymp; 0.39"),
GEOM+"<p>Suppose a car insurer has determined that 88% of its drivers will not exceed their deductible in a given year. If someone at the company were to randomly draw driver files until they found one that had not exceeded their deductible, what is the expected number of drivers the insurance employee must check? What is the standard deviation of the number of driver files that must be drawn? Round to two decimal places.</p>\n\n<p>Expected number: [AB0]</p>\n\n<p>Standard deviation: [AB1]</p>",
"<p>In this example, a success is again when someone will not exceed the insurance deductible, which has probability `p = 0.88`. The expected number of people to be checked is `1/p = 1/0.88 ~~ 1.14` and the standard deviation is `sqrt((1-p)/p^2) ~~ 0.39`.</p>")

write(S,"guided_practice_4.27_normal_model_for_geometric.txt","Guided Practice 4.27, A normal model for a geometric distribution?",G,
"- Two parts, equally weighted: yes/no (drop-down) and the reason\n  (multiple choice).","choices,choices",
sel(0,'array("No","Yes")',0)+mc(1,["The geometric distribution is always right skewed, so it is never well approximated by the normal model.","The mean is too small.","The standard deviation is too small.","The geometric distribution is always symmetric."],0),
"<p>In Example 4.26, the number of driver files to check had a geometric distribution with `mu = 1.14` and `sigma = 0.39`.</p>\n\n<p>Would it be appropriate to use the normal model to find what proportion of experiments would end in 3 or fewer trials? [AB0]</p>\n\n<p>Why?<br/>[AB1]</p>",
"<p>No. The geometric distribution is always right skewed and can never be well-approximated by the normal model.</p>")

setup(S,"Geometric distribution","ch_distributions/HTML/4-2-geometric-distribution.html",
 [("Example 4.22","Waiting for the first success"),("Guided Practice 4.23","Expected cases to check"),("Example 4.24","A success within 3 cases"),
  ("Guided Practice 4.25","The complement shortcut"),("Example 4.26","Car insurer: mean and SD"),("Guided Practice 4.27","A normal model for a geometric?")],
 "Probability boxes accept an exact expression or a four-decimal value.")

# ======================= 4.3 =======================
S = "4.3"
BIN = ("<p>The <em>binomial distribution</em> describes the number of successes `k` in `n` independent trials, each with the same probability of success `p`: "
       "`P(k) = ((n),(k)) p^k (1-p)^(n-k)`, where `((n),(k)) = (n!)/(k!(n-k)!)`. Its mean is `mu = np` and its standard deviation is `sigma = sqrt(np(1-p))`.</p>")
FOUR = "<p>An insurance agency is considering a random sample of four individuals it insures: Ariana (`A`), Brittany (`B`), Carlton (`C`), and Damian (`D`). Each person independently does <em>not</em> exceed the deductible with probability 0.7, and exceeds it with probability 0.3.</p>"
write(S,"example_4.28_exactly_one_of_four_exceeds.txt","Example 4.28, Exactly one of four exceeds the deductible",E,
"- Three parts, equally weighted: one scenario's probability (calculated),\n  the number of scenarios (exact), and the total (calculated; book 0.412).\n"+CALC,"calculated,number,calculated",
calc(0,"0.7^3*0.3","(0.3)(0.7)(0.7)(0.7) = 0.1029")+exact(1,4)+calc(2,"4*0.7^3*0.3","4 &times; 0.1029 = 0.4116"),
FOUR+f"<p>What is the chance exactly one of them will exceed the deductible and the other three will not? {P4}</p>\n\n<p>Probability that Ariana exceeds and the other three do not: [AB0]</p>\n\n<p>How many such scenarios are there (one for each person who could be the one to exceed)? [AB1]</p>\n\n<p>Total probability that exactly one exceeds: [AB2]</p>",
"<p>`P(A = text(exceed), B = text(not), C = text(not), D = text(not)) = (0.3)(0.7)(0.7)(0.7) = (0.7)^3(0.3)^1 ~~ 0.1029`. But there are three other scenarios: Brittany, Carlton, or Damian could have been the one to exceed the deductible. In each of these cases, the probability is again `(0.7)^3(0.3)^1`. These four scenarios exhaust all the possible ways that exactly one of these four people could have exceeded the deductible, so the total probability is `4 xx (0.7)^3(0.3)^1 ~~ 0.4116`.</p>")

write(S,"guided_practice_4.29_brittany_only.txt","Guided Practice 4.29, Brittany is the only one",G,"- One part (calculated).\n"+CALC,"calculated",
calc(0,"0.7^3*0.3","(0.7)(0.3)(0.7)(0.7) = 0.1029"),
FOUR+f"<p>Find the probability that Brittany is the only one to exceed the deductible, and check that it equals `(0.7)^3(0.3)^1`. {P4} [AB0]</p>",
"<p>`P(A = text(not), B = text(exceed), C = text(not), D = text(not)) = (0.7)(0.3)(0.7)(0.7) = (0.7)^3(0.3)^1 ~~ 0.1029`.</p>")

write(S,"example_4.30_five_of_eight_do_not_exceed.txt","Example 4.30, 5 of 8 do not exceed the deductible",E,
"- Two parts, equally weighted: the binomial coefficient (exact) and the\n  probability (calculated; key 0.2541, book 0.254).\n"+CALC,"number,calculated",
exact(0,56)+calc(1,"56*0.7^5*0.3^3","56 &times; 0.7^5 &times; 0.3^3 &asymp; 0.2541"),
BIN+f"<p>Recall that 70% of individuals will not exceed the insurance deductible. What is the probability that 3 of 8 randomly selected individuals will have exceeded the deductible, i.e. that 5 of 8 will not exceed it? {P4}</p>\n\n<p>`((8),(5))` = [AB0]</p>\n\n<p>Probability: [AB1]</p>",
"<p>We check the conditions: the number of trials is fixed (`n = 8`), each trial outcome can be classified as a success or failure, the sample is random so the trials are independent, and the probability of a success is the same for each trial. There are `k = 5` successes in `n = 8` trials with `p = 0.7`:</p>\n<p>`((8),(5))(0.7)^5(0.3)^3 = (8!)/(5!3!)(0.7)^5(0.3)^3`, and `(8!)/(5!3!) = (8 xx 7 xx 6)/(3 xx 2 xx 1) = 56`.</p>\n<p>Using `(0.7)^5(0.3)^3 ~~ 0.00454`, the final probability is about `56 xx 0.00454 ~~ 0.2541`.</p>")

write(S,"guided_practice_4.31_forty_case_files.txt","Guided Practice 4.31, 40 case files: mean and SD",G,
"- Two parts, equally weighted: the mean (exact) and SD (two decimal\n  places, within 0.01; book 2.9).","number,number",
exact(0,28)+num(1,"sqrt(40*0.7*0.3)",0.01,"sqrt(40 &times; 0.7 &times; 0.3) &asymp; 2.90"),
BIN+"<p>Each person does not exceed the deductible with probability 0.7. If we randomly sampled 40 case files, how many of the cases would you expect to not have exceeded the deductible in a given year? What is the standard deviation of that number?</p>\n\n<p>Mean: [AB0]</p>\n\n<p>Standard deviation (two decimal places): [AB1]</p>",
"<p>`mu = np = 40 xx 0.7 = 28` and `sigma = sqrt(np(1-p)) = sqrt(40 xx 0.7 xx 0.3) ~~ 2.90`. Because very roughly 95% of observations fall within 2 standard deviations of the mean, we would probably observe at least 22 but fewer than 34 individuals in our sample who would not exceed the deductible.</p>")

LUNG = "<p>The probability that a random smoker will develop a severe lung condition in his or her lifetime is about 0.3.</p>"
write(S,"guided_practice_4.32_four_smoking_friends_conditions.txt","Guided Practice 4.32, Four smoking friends: binomial conditions?",G,"- One multiple-choice part.","choices",
mc(0,["Possibly not: if the friends know each other, they may not be independent (e.g. similar habits, or a pact to quit together).","Yes, always: any four smokers satisfy every condition.","No: the number of trials is not fixed.","No: a lung condition cannot be called a success or failure."],0),
LUNG+"<p>If you have 4 friends who smoke, are the conditions for the binomial model satisfied?<br/>[AB0]</p>",
"<p>One possible answer: if the friends know each other, then the independence assumption is probably not satisfied. For example, acquaintances may have similar smoking habits, or those friends might make a pact to quit together.</p>")

FRIENDS4 = LUNG + "<p>Suppose four friends who smoke do not know each other and we can treat them as a random sample from the population.</p>"
write(S,"guided_practice_4.33_none_one_or_at_most_one.txt","Guided Practice 4.33, None, one, or at most one",G,
"- Four parts, equally weighted: whether the binomial model is appropriate\n  (drop-down) and three probabilities (calculated).\n"+CALC,"choices,calculated,calculated,calculated",
sel(0,'array("Yes","No")',0)+calc(1,"0.7^4","0.7^4 = 0.2401")+calc(2,"4*0.3*0.7^3","4(0.3)(0.7)^3 = 0.4116")+calc(3,"0.7^4+4*0.3*0.7^3","0.2401 + 0.4116 = 0.6517"),
FRIENDS4+BIN+f"<p>{P4}</p>\n\n<p>Is the binomial model appropriate? [AB0]</p>\n\n<p>Probability that none of them will develop a severe lung condition: [AB1]</p>\n<p>Probability that exactly one will: [AB2]</p>\n<p>Probability that no more than one will: [AB3]</p>",
"<p>(i) Since we are supposing we can treat the friends as a random sample, they are independent. (ii) We have a fixed number of trials (`n = 4`). (iii) Each outcome is a success or failure. (iv) The probability of a success is the same for each trial (`p = 0.3` if we say a &ldquo;success&rdquo; is someone getting a lung condition, a morbid choice).</p>\n<p>`P(0) = ((4),(0))(0.3)^0(0.7)^4 = 0.2401`, `P(1) = ((4),(1))(0.3)^1(0.7)^3 = 0.4116`. Note: `0! = 1`. Part (c) is the sum: `P(0) + P(1) = 0.2401 + 0.4116 = 0.6517`. That is, there is about a 65% chance that no more than one of your four smoking friends will develop a severe lung condition.</p>")

write(S,"guided_practice_4.34_at_least_two_of_four.txt","Guided Practice 4.34, At least 2 of 4",G,"- One part (calculated).\n"+CALC,"calculated",
calc(0,"1-0.6517","1 - 0.6517 = 0.3483"),
FRIENDS4+f"<p>In Guided Practice 4.33 you found the probability that no more than one of the four friends will develop a severe lung condition is 0.6517. What is the probability that at least 2 of your 4 smoking friends will develop a severe lung condition in their lifetimes? {P4} [AB0]</p>",
"<p>The complement (no more than one will develop a severe lung condition) was computed in Guided Practice 4.33 as 0.6517, so we compute one minus this value: 0.3483.</p>")

write(S,"guided_practice_4.35_seven_smoking_friends.txt","Guided Practice 4.35, Seven smoking friends",G,
"- Two parts, equally weighted: the mean (within 0.01) and the probability\n  (calculated; key 0.6471, as in the book).\n"+CALC,"number,calculated",
num(0,2.1,0.01,"0.3 &times; 7 = 2.1")+calc(1,"0.7^7+7*0.3*0.7^6+21*0.3^2*0.7^5","P(0) + P(1) + P(2) &asymp; 0.6471"),
LUNG+"<p>Suppose you have 7 friends who are smokers and they can be treated as a random sample of smokers.</p>\n"+BIN+f"<p>{P4}</p>\n\n<p>How many would you expect to develop a severe lung condition (the mean)? [AB0]</p>\n\n<p>Probability that at most 2 of your 7 friends will develop a severe lung condition: [AB1]</p>",
"<p>(a) `mu = 0.3 xx 7 = 2.1`. (b) `P(text(0, 1, or 2 develop a severe lung condition)) = P(k=0) + P(k=1) + P(k=2) ~~ 0.0824 + 0.2471 + 0.3177 = 0.6471`.</p>")

write(S,"guided_practice_4.36_n_choose_0_and_n.txt","Guided Practice 4.36, Why (n choose 0) = (n choose n) = 1",G,"- One multiple-choice part.","choices",
mc(0,["There is only 1 way to arrange 0 successes and n failures in n trials, and only 1 way to arrange n successes and 0 failures.","Because 0! = 0.","Because n! = 1 for every n.","Because every binomial probability equals 1."],0),
BIN+"<p>Why is it true that `((n),(0)) = 1` and `((n),(n)) = 1` for any number `n`?<br/>[AB0]</p>",
"<p>Frame these expressions into words. How many different ways are there to arrange 0 successes and `n` failures in `n` trials? (1 way.) How many different ways are there to arrange `n` successes and 0 failures in `n` trials? (1 way.)</p>")

NC = 'array("1","n","n &minus; 1","n!")'
write(S,"guided_practice_4.37_one_success_or_one_failure.txt","Guided Practice 4.37, One success, or one failure",G,"- Two parts, equally weighted (drop-downs).","choices,choices",
sel(0,NC,1)+sel(1,NC,1),
"<p>How many ways can you arrange one success and `n - 1` failures in `n` trials? [AB0]</p>\n\n<p>How many ways can you arrange `n - 1` successes and one failure in `n` trials? [AB1]</p>",
"<p>One success and `n - 1` failures: there are exactly `n` unique places we can put the success, so there are `n` ways to arrange one success and `n - 1` failures. A similar argument is used for the second question. Mathematically, `((n),(1)) = n` and `((n),(n-1)) = n`.</p>")

SMOKE = "<p>Approximately 15% of the US population smokes cigarettes. A local government believed their community had a lower smoker rate and commissioned a survey of 400 randomly selected individuals. The survey found that only 42 of the 400 participants smoke cigarettes.</p>"
write(S,"example_4.38_42_or_fewer_smokers.txt","Example 4.38, 42 or fewer smokers in 400",E,
"- One part (within 0.0001; key 0.0054, from software).","number",num(0,0.0054,0.0001,"0.0054"),
SMOKE+BIN+"<p>If the true proportion of smokers in the community was really 15%, what is the probability of observing 42 or fewer smokers in a sample of 400 people? Use software for the binomial distribution (for example, GeoGebra&rsquo;s probability calculator). Round to four decimal places. [AB0]</p>",
"<p>The question posed is equivalent to asking, what is the probability of observing `k = 0, 1, 2, ..., 42` smokers in a sample of `n = 400` when `p = 0.15`? We can compute these 43 different probabilities and add them together (software does this for us): `P(k = 0) + P(k = 1) + cdots + P(k = 42) ~~ 0.0054`. If the true proportion of smokers in the community is `p = 0.15`, then the probability of observing 42 or fewer smokers in a sample of `n = 400` is 0.0054.</p>")

I_BIN = ("fourBinomialModelsShowingApproxToNormal.png","binhists","Four hollow histograms of binomial distributions with p = 0.10 and n = 10, 30, 100, and 300. The n = 10 histogram is blocky and right skewed; as n increases, the histograms become smoother and more symmetric, and the n = 300 histogram looks bell shaped.")
write(S,"guided_practice_4.39_binomial_shape_as_n_grows.txt","Guided Practice 4.39, The binomial shape as n grows",G,
"- Two parts, equally weighted: what happens to the shape (multiple\n  choice) and which distribution the last histogram resembles\n  (drop-down).","choices,choices",
mc(0,["It changes from blocky and right skewed to smooth and symmetric.","It becomes more strongly right skewed.","It becomes left skewed.","It does not change."],0)+sel(1,'array("the normal distribution","the geometric distribution","a uniform distribution")',0),
"<p>The figure shows hollow histograms for simulated samples from the binomial distribution with `p = 0.10`, using four different sample sizes: `n = 10, 30, 100, 300`.</p>\n"+IMG("binhists")+"\n\n<p>What happens to the shape of the distributions as the sample size increases?<br/>[AB0]</p>\n\n<p>The last hollow histogram resembles [AB1].</p>",
"<p>The distribution is transformed from a blocky and skewed distribution into one that rather resembles the normal distribution in the last hollow histogram.</p>",images=[I_BIN])

write(S,"example_4.40_normal_approximation_setup.txt","Example 4.40, Setting up the normal approximation",E,
"- Four parts, equally weighted: np and n(1 - p) (exact), the mean (exact),\n  and the SD (two decimal places, within 0.01).","number,number,number,number",
exact(0,60)+exact(1,340)+exact(2,60)+num(3,"sqrt(400*0.15*0.85)",0.01,"sqrt(400 &times; 0.15 &times; 0.85) &asymp; 7.14"),
SMOKE+"<p>The binomial distribution can be approximated by a normal distribution with mean `mu = np` and standard deviation `sigma = sqrt(np(1-p))` when both `np` and `n(1 - p)` are at least 10. We want to use this to estimate the probability of observing 42 or fewer smokers in a sample of 400, if the true proportion of smokers is `p = 0.15`.</p>\n\n<p>`np` = [AB0] &nbsp; `n(1 - p)` = [AB1]</p>\n\n<p>Mean of the normal approximation: [AB2]</p>\n<p>Standard deviation (two decimal places): [AB3]</p>",
"<p>We verify that both `np` and `n(1 - p)` are at least 10: `np = 400 xx 0.15 = 60` and `n(1 - p) = 400 xx 0.85 = 340`. With these conditions checked, we may use the normal approximation in place of the binomial distribution using the mean and standard deviation from the binomial model: `mu = np = 60` and `sigma = sqrt(np(1-p)) ~~ 7.14`.</p>")

write(S,"guided_practice_4.41_normal_approximation_42_smokers.txt","Guided Practice 4.41, The normal approximation for 42 or fewer smokers",G,
"- Two parts, equally weighted: Z (within 0.01) and the probability\n  (within 0.0001; 0.0059 with either the rounded or unrounded Z).","number,number",
num(0,-2.52,0.01,"(42 - 60)/7.14 &asymp; -2.52")+num(1,0.0059,0.0001,"0.0059")
+curve("c1",[(None,-2.5205)],[(0,"60"),(-2.5205,"42")],"Normal curve centered at 60 with the lower tail below 42 shaded."),
SMOKE+"<p>Use the normal model `N(mu = 60, sigma = 7.14)` to estimate the probability of observing 42 or fewer smokers. Your answer should be approximately equal to the binomial answer from Example 4.38, 0.0054.</p>\n\n<p>Z-score (two decimal places): [AB0]</p>\n\n<p>Probability (four decimal places): [AB1]</p>",
"<p>Compute the Z-score first: `Z = (42 - 60)/7.14 ~~ -2.52`. The corresponding left tail area is 0.0059.</p>\n<p style=\"text-align:center;\">$c1</p>")

setup(S,"Binomial distribution","ch_distributions/HTML/4-3-binomial-distribution.html",
 [("Example 4.28","Exactly one of four exceeds"),("Guided Practice 4.29","Brittany is the only one"),("Example 4.30","5 of 8 do not exceed"),("Guided Practice 4.31","40 case files: mean and SD"),
  ("Guided Practice 4.32","Four smoking friends: conditions?"),("Guided Practice 4.33","None, one, at most one"),("Guided Practice 4.34","At least 2 of 4"),("Guided Practice 4.35","Seven smoking friends"),
  ("Guided Practice 4.36","Why (n choose 0) = 1"),("Guided Practice 4.37","One success or one failure"),("Example 4.38","42 or fewer smokers (software)"),
  ("Guided Practice 4.39","Binomial shape as n grows"),("Example 4.40","Normal approximation setup"),("Guided Practice 4.41","Normal approximation for 42 smokers")],
"""This section has 14 items; a suggested CORE assignment of 10, with 4
quick items as extra reading/practice.

  CORE:  Example 4.28, Example 4.30, GP 4.31, GP 4.32, GP 4.33, GP 4.35,
         Example 4.38, GP 4.39, Example 4.40, GP 4.41
  EXTRA: GP 4.29, GP 4.34, GP 4.36, GP 4.37

Example 4.38 uses software for the binomial sum (GeoGebra's probability
calculator has a binomial option). Image: GP 4.39 needs
fourBinomialModelsShowingApproxToNormal.png (in this folder).""")

# ======================= 4.4 =======================
S = "4.4"
BRIAN = "<p>Each day a high school football coach tells his star kicker, Brian, that he can go home after he successfully kicks four 35 yard field goals. Suppose each kick is successful with probability `p`, independently of the others.</p>"
NEGB = ("<p>The <em>negative binomial distribution</em> describes the probability of observing the `k`th success on the `n`th trial, when the trials are independent with success probability `p`: "
        "`P(text(the ) k^(th) text( success on the ) n^(th) text( trial)) = ((n-1),(k-1)) p^k (1-p)^(n-k)`.</p>")
write(S,"example_4.42_many_attempts_if_p_small.txt","Example 4.42, Many attempts if p is small?",E,"- One multiple-choice part.","choices",
mc(0,["Yes: if p is small, Brian will probably need many attempts, so a small number of attempts is unlikely.","No: he always needs exactly four attempts.","No: a small p makes him finish faster.","It depends only on the number of successes, not on p."],0),
BRIAN+"<p>If `p` is small &ndash; e.g. close to 0.1 &ndash; would we expect Brian to need many attempts before he successfully kicks his fourth field goal?<br/>[AB0]</p>",
"<p>We are waiting for the fourth success (`k = 4`). If the probability of a success (`p`) is small, then the number of attempts (`n`) will probably be large. This means that Brian is more likely to need many attempts before he gets `k = 4` successes. To put this another way, the probability of `n` being small is low.</p>")

write(S,"guided_practice_4.43_guess_attempts_p_0.8.txt","Guided Practice 4.43, Guess the number of attempts",G,
"- One multiple-choice part (the book asks for a guess; the key is its\n  suggested range).","choices",
mc(0,["At least 4, but probably not more than 6 or 7","Exactly 4, every time","Probably about 20","Fewer than 4"],0),
BRIAN+"<p>Suppose Brian is very diligent and makes each 35 yard field goal with probability `p = 0.8`. Which is the best guess for how many attempts he would need before making his fourth kick?<br/>[AB0]</p>",
"<p>One possible answer: since he is likely to make each field goal attempt, it will take him at least 4 attempts but probably not more than 6 or 7.</p>")

SEQ = T([[str(i+1)]+row for i,row in enumerate([["F","F","S","S","S","S"],["F","S","F","S","S","S"],["F","S","S","F","S","S"],["F","S","S","S","F","S"],["S","F","F","S","S","S"],["S","F","S","F","S","S"],["S","F","S","S","F","S"],["S","S","F","F","S","S"],["S","S","F","S","F","S"],["S","S","S","F","F","S"]])],["Sequence","1","2","3","4","5","6"])
write(S,"example_4.44_sequences_of_six_kicks.txt","Example 4.44, The possible sequences of six kicks",E,
"- Two parts, equally weighted: what the last kick must be (drop-down) and\n  how many sequences are possible (exact). The book asks students to write\n  out the sequences; the Detailed Solution lists all ten.","choices,number",
sel(0,'array("a success","a failure","either one")',0)+exact(1,10),
BRIAN+"<p>In yesterday&rsquo;s practice, it took Brian only 6 tries to get his fourth field goal. Think about the possible sequences of successes (S) and failures (F).</p>\n\n<p>The sixth (last) kick must have been [AB0].</p>\n\n<p>How many different sequences of six kicks are possible? [AB1]</p>",
"<p>Because it took Brian six tries to get the fourth success, we know the last kick must have been a success. That leaves three successful kicks and two unsuccessful kicks (failures) that make up the first five attempts. There are ten possible sequences of these first five kicks:</p>\n"+SEQ+"\n<p>If Brian achieved his fourth success (`k = 4`) on his sixth attempt (`n = 6`), then his order of successes and failures must be one of these ten possible sequences.</p>")

write(S,"guided_practice_4.45_probability_of_one_sequence.txt","Guided Practice 4.45, The probability of one sequence",G,"- One part (calculated; 0.0164).\n"+CALC,"calculated",
calc(0,"0.2^2*0.8^4","0.2 &times; 0.2 &times; 0.8 &times; 0.8 &times; 0.8 &times; 0.8 &asymp; 0.0164"),
BRIAN+"<p>Brian made his fourth field goal on his sixth attempt. One possible sequence is F F S S S S (two failures, then four successes). If the probability of a success is `p = 0.8`, find the probability of this sequence. "+P4+" [AB0]</p>",
"<p>The first sequence: `0.2 xx 0.2 xx 0.8 xx 0.8 xx 0.8 xx 0.8 ~~ 0.0164`.</p>")

write(S,"example_4.46_fourth_success_on_sixth_kick.txt","Example 4.46, The fourth success on the sixth kick",E,
"- Two parts, equally weighted: the binomial coefficient (exact) and the\n  probability (calculated; key 0.1638, book 0.164).\n"+CALC,"number,calculated",
exact(0,10)+calc(1,"10*0.8^4*0.2^2","10 &times; 0.8^4 &times; 0.2^2 &asymp; 0.1638"),
BRIAN+NEGB+"<p>Brian makes each kick with probability `p = 0.8`. Use the negative binomial formula to find the probability Brian kicks his fourth successful field goal on the sixth attempt. "+P4+"</p>\n\n<p>`((n-1),(k-1)) = ((5),(3))` = [AB0]</p>\n\n<p>Probability: [AB1]</p>",
"<p>The probability of a single success is `p = 0.8`, the number of successes is `k = 4`, and the number of necessary attempts under this scenario is `n = 6`:</p>\n<p>`((n-1),(k-1)) p^k (1-p)^(n-k) = (5!)/(3!2!)(0.8)^4(0.2)^2 = 10 xx 0.0164 ~~ 0.1638`</p>")

write(S,"guided_practice_4.47_are_kicks_independent.txt","Guided Practice 4.47, Are Brian's kicks independent?",G,
"- One multiple-choice part (the book says answers may vary; the key is\n  its answer).","choices",
mc(0,["We can't say conclusively, but many statistical reviews of athletic performance suggest such attempts are very nearly independent.","Definitely not: a made kick always makes the next one more likely.","Definitely yes: kicks are always independent by definition.","It doesn't matter: the negative binomial distribution does not require independence."],0),
BRIAN+"<p>The negative binomial distribution requires that each kick attempt by Brian is independent. Do you think it is reasonable to suggest that each of Brian&rsquo;s kick attempts are independent?<br/>[AB0]</p>",
"<p>Answers may vary. We cannot conclusively say they are or are not independent. However, many statistical reviews of athletic performance suggest such attempts are very nearly independent.</p>")

write(S,"guided_practice_4.48_fourth_success_within_five.txt","Guided Practice 4.48, The fourth field goal within 5 attempts",G,
"- Three parts, equally weighted (calculated): P(n = 4), P(n = 5), and the\n  sum (key 0.7373; the book rounds to 0.74).\n"+CALC,"calculated,calculated,calculated",
calc(0,"0.8^4","0.8^4 = 0.4096")+calc(1,"4*0.8^4*0.2","4 &times; 0.8^4 &times; 0.2 &asymp; 0.3277")+calc(2,"0.8^4+4*0.8^4*0.2","0.4096 + 0.3277 = 0.7373"),
BRIAN+NEGB+"<p>Assume Brian&rsquo;s kick attempts are independent and `p = 0.8`. What is the probability that Brian will kick his fourth field goal within 5 attempts? "+P4+"</p>\n\n<p>Probability the fourth success is on attempt 4: [AB0]</p>\n<p>Probability the fourth success is on attempt 5: [AB1]</p>\n<p>Probability the fourth success is within 5 attempts: [AB2]</p>",
"<p>If his fourth field goal (`k = 4`) is within five attempts, it either took him four or five tries (`n = 4` or `n = 5`). Use the negative binomial distribution to compute each, then add:</p>\n<p>`P(n = 4) + P(n = 5) = ((3),(3))0.8^4 + ((4),(3))(0.8)^4(0.2) = 0.4096 + 0.3277 ~~ 0.7373`</p>")

BN = 'array("binomial","negative binomial")'
write(S,"guided_practice_4.49_heart_attack_admissions.txt","Guided Practice 4.49, Heart attack admissions: binomial or negative binomial?",G,
"- Six parts, equally weighted: the distribution for each case (drop-down)\n  and its probability (calculated; keys 0.0972, 0.1323, 0.0057, which the\n  book rounds to 0.097, 0.132, 0.006).\n"+CALC,"choices,calculated,choices,calculated,choices,calculated",
sel(0,BN,0)+calc(1,"35*0.7^3*0.3^4","35(0.7)^3(0.3)^4 &asymp; 0.0972")+sel(2,BN,1)+calc(3,"3*0.7^2*0.3^2","3(0.7)^2(0.3)^2 &asymp; 0.1323")+sel(4,BN,1)+calc(5,"0.3^4*0.7","(0.3)^4(0.7) &asymp; 0.0057"),
"<p>On 70% of days, a hospital admits at least one heart attack patient. On 30% of the days, no heart attack patients are admitted. Assume days are independent.</p>\n"+BIN.replace("<p>The <em>binomial distribution</em>","<p>The binomial distribution").replace(" Its mean is `mu = np` and its standard deviation is `sigma = sqrt(np(1-p))`.","")+NEGB+f"<p>Identify each case as binomial or negative binomial, and compute the probability. {P4}</p>\n\n<p>(a) The hospital admits a heart attack patient on exactly three days this week: [AB0], probability [AB1]</p>\n\n<p>(b) The second day with a heart attack patient is the fourth day of the week: [AB2], probability [AB3]</p>\n\n<p>(c) The fifth day of next month is the first day with a heart attack patient: [AB4], probability [AB5]</p>",
"<p>In each part, `p = 0.7`. (a) The number of days is fixed, so this is binomial. The parameters are `k = 3` and `n = 7`: `((7),(3))(0.7)^3(0.3)^4 ~~ 0.0972`. (b) The last &ldquo;success&rdquo; (admitting a heart attack patient) is fixed to the last day, so we should apply the negative binomial distribution. The parameters are `k = 2`, `n = 4`: `((3),(1))(0.7)^2(0.3)^2 ~~ 0.1323`. (c) This problem is negative binomial with `k = 1` and `n = 5`: `(0.3)^4(0.7) ~~ 0.0057`. Note that the negative binomial case when `k = 1` is the same as using the geometric distribution.</p>")

setup(S,"Negative binomial distribution","ch_distributions/HTML/4-4-negative-binomial-distribution.html",
 [("Example 4.42","Many attempts if p is small?"),("Guided Practice 4.43","Guess the number of attempts"),("Example 4.44","Sequences of six kicks"),
  ("Guided Practice 4.45","Probability of one sequence"),("Example 4.46","Fourth success on the sixth kick"),("Guided Practice 4.47","Are kicks independent?"),
  ("Guided Practice 4.48","Fourth success within 5 attempts"),("Guided Practice 4.49","Binomial or negative binomial?")],
 "Probability boxes accept an exact expression or a four-decimal value.")
print("done")
