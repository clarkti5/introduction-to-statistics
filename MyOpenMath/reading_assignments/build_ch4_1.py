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
def rng(i, a, b, show):
    """accept anything between a and b (e.g. the value from a rounded Z and from the unrounded Z)"""
    lo, hi = min(a, b), max(a, b)
    return f'$answer[{i}] = {round((lo+hi)/2, 6)}\n$abstolerance[{i}] = {round((hi-lo)/2 + 0.0001, 6)}\n$showanswer[{i}] = "{show}"\n'
S = "4.1"
ZNOTE = ("<p>The <em>Z-score</em> of an observation `x` is the number of standard deviations it falls above or below the mean: `Z = (x - mu)/sigma`. "
         "Use software (such as GeoGebra&rsquo;s probability calculator) to find areas under the normal curve.</p>")
SAT = "<p>SAT scores closely follow a normal distribution, `N(mu = 1100, sigma = 200)`.</p>"
HT = "<p>Heights of adult males in the US closely follow a normal distribution, `N(mu = 70 text( in), sigma = 3.3 text( in))`.</p>"
SOFT = "- Areas use software values (as the book does; no table)."

write(S,"guided_practice_4.1_normal_shorthand.txt","Guided Practice 4.1, Normal distribution shorthand",G,
"- Six parts, equally weighted (exact): the mean and SD in each shorthand.","number,number,number,number,number,number",
exact(0,5)+exact(1,3)+exact(2,-100)+exact(3,10)+exact(4,2)+exact(5,9),
"<p>A normal distribution with mean `mu` and standard deviation `sigma` is written `N(mu, sigma)`. Write down the shorthand for a normal distribution with</p>\n\n<p>(a) mean 5 and standard deviation 3: N(&mu; = [AB0], &sigma; = [AB1])</p>\n<p>(b) mean &minus;100 and standard deviation 10: N(&mu; = [AB2], &sigma; = [AB3])</p>\n<p>(c) mean 2 and standard deviation 9: N(&mu; = [AB4], &sigma; = [AB5])</p>",
"<p>(a) `N(mu = 5, sigma = 3)`. (b) `N(mu = -100, sigma = 10)`. (c) `N(mu = 2, sigma = 9)`.</p>")

SATACT = T([["Mean","1100","21"],["SD","200","6"]],["","SAT","ACT"])
write(S,"example_4.2_ann_sat_vs_tom_act.txt","Example 4.2, Ann's SAT vs. Tom's ACT",E,
"- Three parts, equally weighted: Ann's and Tom's Z-scores (within 0.01)\n  and who did better (drop-down).","number,number,choices",
num(0,1,0.01,"(1300 - 1100)/200 = 1")+num(1,0.5,0.01,"(24 - 21)/6 = 0.5")+sel(2,'array("Ann","Tom")',0),
"<p>The table shows the mean and standard deviation for total scores on the SAT and ACT. Both distributions are nearly normal.</p>\n"+SATACT+"\n"+ZNOTE+"<p>Suppose Ann scored 1300 on her SAT and Tom scored 24 on his ACT. Who performed better?</p>\n\n<p>Ann&rsquo;s Z-score: [AB0]</p>\n<p>Tom&rsquo;s Z-score: [AB1]</p>\n<p>Who performed better relative to other test takers? [AB2]</p>",
"<p>We use the standard deviation as a guide. Ann is 1 standard deviation above average on the SAT: `1100 + 200 = 1300`. Tom is 0.5 standard deviations above the mean on the ACT: `21 + 0.5 xx 6 = 24`. Ann tends to do better with respect to everyone else than Tom did, so her score was better.</p>")

write(S,"guided_practice_4.3_tom_act_z_score.txt","Guided Practice 4.3, Tom's Z-score",G,"- One part (within 0.01).","number",
num(0,0.5,0.01,"(24 - 21)/6 = 0.5"),
"<p>ACT scores are nearly normal with mean 21 and standard deviation 6.</p>\n"+ZNOTE+"<p>Use Tom&rsquo;s ACT score, 24, to find his Z-score. [AB0]</p>",
"<p>`Z_(Tom) = (x_(Tom) - mu_(ACT))/sigma_(ACT) = (24 - 21)/6 = 0.5`</p>")

write(S,"guided_practice_4.4_z_score_of_5.19.txt","Guided Practice 4.4, A Z-score from N(3, 2)",G,
"- Two parts, equally weighted: the Z-score (exactly 1.095; to two\n  decimal places, so 1.09 and 1.10 are both accepted, within 0.006) and\n  above or below the mean (drop-down).","number,choices",
num(0,1.095,0.006,"(5.19 - 3)/2 = 1.095")+sel(1,'array("above the mean","below the mean")',0),
ZNOTE+"<p>Let `X` represent a random variable from `N(mu = 3, sigma = 2)`, and suppose we observe `x = 5.19`.</p>\n\n<p>Find the Z-score of `x` (two decimal places): [AB0]</p>\n\n<p>The observation falls about that many standard deviations [AB1].</p>",
"<p>(a) Its Z-score is given by `Z = (x - mu)/sigma = (5.19 - 3)/2 = 2.19/2 = 1.095`. (b) The observation `x` is 1.095 standard deviations above the mean. We know it must be above the mean since `Z` is positive.</p>")

POSS = "<p>Head lengths of brushtail possums follow a normal distribution with mean 92.6 mm and standard deviation 3.6 mm.</p>"
write(S,"guided_practice_4.5_possum_z_scores.txt","Guided Practice 4.5, Possum head lengths: Z-scores",G,"- Two parts, equally weighted (within 0.01).","number,number",
num(0,0.78,0.01,"(95.4 - 92.6)/3.6 &asymp; 0.78")+num(1,-1.89,0.01,"(85.8 - 92.6)/3.6 &asymp; -1.89"),
POSS+ZNOTE+"<p>Round to two decimal places.</p>\n\n<p>Z-score for a head length of 95.4 mm: [AB0]</p>\n\n<p>Z-score for a head length of 85.8 mm: [AB1]</p>",
"<p>For `x_1 = 95.4` mm: `Z_1 = (x_1 - mu)/sigma = (95.4 - 92.6)/3.6 ~~ 0.78`. For `x_2 = 85.8` mm: `Z_2 = (85.8 - 92.6)/3.6 ~~ -1.89`.</p>")

write(S,"guided_practice_4.6_which_possum_more_unusual.txt","Guided Practice 4.6, Which head length is more unusual?",G,"- One multiple-choice part.","choices",
mc(0,["85.8 mm, because the absolute value of its Z-score (1.89) is larger","95.4 mm, because its Z-score (0.78) is positive","95.4 mm, because it is larger","They are equally unusual"],0),
POSS+"<p>The Z-scores are 0.78 for a head length of 95.4 mm and &minus;1.89 for 85.8 mm. Which observation is more unusual?<br/>[AB0]</p>",
"<p>Because the absolute value of the Z-score for the second observation is larger than that of the first, the second observation (85.8 mm) has a more unusual head length.</p>")

write(S,"example_4.7_shannon_at_least_1190.txt","Example 4.7, Shannon scores at least 1190",E,
"- Three parts, equally weighted: Z (within 0.01), the area to the left\n  (within 0.0001), and the probability (within 0.0001).\n"+SOFT+"\n- The Detailed Solution draws the shaded curve.","number,number,number",
num(0,0.45,0.01,"(1190 - 1100)/200 = 0.45")+num(1,0.6736,0.0001,"0.6736")+num(2,0.3264,0.0001,"1 - 0.6736 = 0.3264")
+curve("c1",[(0.45,None)],[(0,"1100"),(0.45,"1190")],"Normal curve centered at 1100 with the upper tail above 1190 shaded."),
SAT+ZNOTE+"<p>Shannon is a randomly selected SAT taker, and nothing is known about Shannon&rsquo;s SAT aptitude. What is the probability Shannon scores at least 1190 on her SATs? Round the Z-score to two decimal places and probabilities to four.</p>\n\n<p>Z-score of 1190: [AB0]</p>\n\n<p>Area to the left of this Z-score: [AB1]</p>\n\n<p>Probability Shannon scores at least 1190: [AB2]</p>",
"<p>First, always draw and label a picture of the normal distribution. We are interested in the chance she scores above 1190, so we shade this upper tail:</p>\n<p style=\"text-align:center;\">$c1</p>\n<p>With `mu = 1100`, `sigma = 200`, and the cutoff value `x = 1190`, the Z-score is `Z = (1190 - 1100)/200 = 90/200 = 0.45`. Using statistical software, we can find the area left of `Z = 0.45` as 0.6736. To find the area above `Z = 0.45`, we compute one minus the area of the lower tail: `1 - 0.6736 = 0.3264`. The probability Shannon scores at least 1190 on the SAT is 0.3264.</p>")

write(S,"guided_practice_4.8_shannon_less_than_1190.txt","Guided Practice 4.8, Shannon scores less than 1190",G,
"- Two parts, equally weighted: the probability (within 0.0001) and the\n  region to shade (drop-down; the book asks for a drawing, which the\n  Detailed Solution shows).","number,choices",
num(0,0.6736,0.0001,"1 - 0.3264 = 0.6736")+sel(1,'array("the lower region, to the left of 1190","the upper region, to the right of 1190")',0)
+curve("c1",[(None,0.45)],[(0,"1100"),(0.45,"1190")],"Normal curve centered at 1100 with the lower region below 1190 shaded."),
SAT+"<p>The probability of Shannon scoring at least 1190 is 0.3264. What is the probability she scores less than 1190? [AB0]</p>\n\n<p>To draw this, shade [AB1].</p>",
"<p>`1 - 0.3264 = 0.6736`, the area we found in Example 4.7:</p>\n<p style=\"text-align:center;\">$c1</p>")

write(S,"example_4.9_edward_percentile.txt","Example 4.9, Edward's percentile",E,
"- Three parts, equally weighted: Z (within 0.01), the area to the left\n  (within 0.0001), and the percentile (whole number, exact).\n"+SOFT,"number,number,number",
num(0,-0.35,0.01,"(1030 - 1100)/200 = -0.35")+num(1,0.3632,0.0001,"0.3632")+exact(2,36)
+curve("c1",[(None,-0.35)],[(0,"1100"),(-0.35,"1030")],"Normal curve centered at 1100 with the region below 1030 shaded."),
SAT+ZNOTE+"<p>Edward earned a 1030 on his SAT. His <em>percentile</em> is the percentage of SAT takers who do not score as high as 1030. Round the Z-score to two decimal places and the area to four.</p>\n\n<p>Z-score: [AB0]</p>\n\n<p>Area to the left of 1030: [AB1]</p>\n\n<p>Edward&rsquo;s percentile (nearest whole number): [AB2]th</p>",
"<p>First, a picture is needed. Edward&rsquo;s percentile is the proportion of people who do not get as high as a 1030. These are the scores to the left of 1030.</p>\n<p style=\"text-align:center;\">$c1</p>\n<p>Identifying the mean `mu = 1100`, the standard deviation `sigma = 200`, and the cutoff for the tail area `x = 1030` makes it easy to compute the Z-score: `Z = (1030 - 1100)/200 = -0.35`. Using statistical software, we get a tail area of 0.3632. Edward is at the 36th percentile.</p>")

write(S,"guided_practice_4.10_did_better_than_edward.txt","Guided Practice 4.10, Who did better than Edward?",G,"- One part (within 0.0001; the book says about 64%).","number",
num(0,0.6368,0.0001,"1 - 0.3632 = 0.6368")+curve("c1",[(-0.35,None)],[(0,"1100"),(-0.35,"1030")],"Normal curve centered at 1100 with the region above 1030 shaded."),
SAT+"<p>Edward earned a 1030 on his SAT, and the area to the left of 1030 is 0.3632 (the 36th percentile). What proportion of SAT takers did better than Edward? Round to four decimal places. [AB0]</p>",
"<p>If Edward did better than about 36% of SAT takers, then about 64% must have done better than him: `1 - 0.3632 = 0.6368`.</p>\n<p style=\"text-align:center;\">$c1</p>")

write(S,"guided_practice_4.11_stuart_1500.txt","Guided Practice 4.11, Stuart scores 1500",G,
"- Three parts, equally weighted: Z (within 0.01), his percentile as a\n  proportion, and the proportion who did better (within 0.0001).\n"+SOFT,"number,number,number",
num(0,2,0.01,"(1500 - 1100)/200 = 2")+num(1,0.9772,0.0001,"0.9772")+num(2,0.0228,0.0001,"1 - 0.9772 = 0.0228")
+curve("c1",[(None,2)],[(0,"1100"),(2,"1500")],"Normal curve centered at 1100 with the region below 1500 shaded.")
+curve("c2",[(2,None)],[(0,"1100"),(2,"1500")],"Normal curve centered at 1100 with the region above 1500 shaded."),
SAT+ZNOTE+"<p>Stuart earned an SAT score of 1500. Round to four decimal places.</p>\n\n<p>Z-score: [AB0]</p>\n\n<p>His percentile, as a proportion (the area to the left of 1500): [AB1]</p>\n\n<p>Proportion of SAT takers who did better than Stuart: [AB2]</p>",
"<p>(a) `Z = (1500 - 1100)/200 = 2 -> 0.9772`.</p>\n<p style=\"text-align:center;\">$c1</p>\n<p>(b) `1 - 0.9772 = 0.0228`.</p>\n<p style=\"text-align:center;\">$c2</p>")

write(S,"guided_practice_4.12_mike_and_jose_percentiles.txt","Guided Practice 4.12, Mike's and Jose's height percentiles",G,
"""- Four parts, equally weighted: each Z (within 0.01) and percentile as a
  proportion. The book rounds Z first (-0.91 -> 0.1814, 1.82 -> 0.9656);
  software with the unrounded Z gives 0.1817 and 0.9655. Each
  percentile accepts anything between the two.""","number,number,number,number",
num(0,-0.91,0.01,"(67 - 70)/3.3 &asymp; -0.91")+rng(1,0.1814,0.1817,"0.1814 (0.1817 with the unrounded Z)")+num(2,1.82,0.01,"(76 - 70)/3.3 &asymp; 1.82")+rng(3,0.9655,0.9656,"0.9656")
+curve("c1",[(None,-0.909)],[(0,"70"),(-0.909,"67")],"Normal curve centered at 70 inches with the region below 67 shaded.")
+curve("c2",[(None,1.818)],[(0,"70"),(1.818,"76")],"Normal curve centered at 70 inches with the region below 76 shaded."),
HT+ZNOTE+"<p>Mike is 5&prime;7&Prime; (67 inches) and Jose is 6&prime;4&Prime; (76 inches), and they both live in the US. Round Z-scores to two decimal places and percentiles (as proportions) to four.</p>\n\n<p>Mike&rsquo;s Z-score: [AB0] &nbsp; Mike&rsquo;s percentile: [AB1]</p>\n\n<p>Jose&rsquo;s Z-score: [AB2] &nbsp; Jose&rsquo;s percentile: [AB3]</p>",
"<p>First put the heights into inches: 67 and 76 inches.</p>\n<p>(a) `Z_(Mike) = (67 - 70)/3.3 ~~ -0.91 -> 0.1814`.</p>\n<p style=\"text-align:center;\">$c1</p>\n<p>(b) `Z_(Jose) = (76 - 70)/3.3 ~~ 1.82 -> 0.9656`.</p>\n<p style=\"text-align:center;\">$c2</p>")

write(S,"example_4.13_erik_40th_percentile.txt","Example 4.13, Erik's height at the 40th percentile",E,
"""- Two parts, equally weighted: the Z-score for the 40th percentile
  (software: -0.2533; within 0.01) and the height to two decimal places.
  The book uses Z = -0.25 (69.18 in); the unrounded Z gives 69.16, so
  the height accepts 69.16 to 69.18.""","number,number",
num(0,-0.25,0.01,"-0.25 (software: -0.2533)")+rng(1,69.164,69.175,"69.18 (69.16 with the unrounded Z)")
+curve("c1",[(None,-0.2533)],[(0,"70"),(-0.2533,"Erik")],"Normal curve centered at 70 inches with the lower 40% shaded."),
HT+ZNOTE+"<p>Erik&rsquo;s height is at the 40th percentile. How tall is he?</p>\n\n<p>Use software to find the Z-score with 0.40 of the area to its left (two decimal places): [AB0]</p>\n\n<p>Erik&rsquo;s height in inches (two decimal places): [AB1]</p>",
"<p>As always, first draw the picture:</p>\n<p style=\"text-align:center;\">$c1</p>\n<p>In this case, the lower tail probability is known (0.40). Using software, we can obtain the corresponding Z-score of about &minus;0.25. Knowing `Z_(Erik) = -0.25` and the population parameters `mu = 70` and `sigma = 3.3` inches, the Z-score formula can be set up to determine Erik&rsquo;s unknown height:</p>\n<p>`-0.25 = (x_(Erik) - 70)/3.3`</p>\n<p>Solving for `x_(Erik)` yields a height of 69.18 inches. That is, Erik is about 5&prime;9&Prime;.</p>")

write(S,"example_4.14_height_at_82nd_percentile.txt","Example 4.14, Height at the 82nd percentile",E,
"""- Two parts, equally weighted: the Z-score (software: 0.9154; within
  0.01) and the height to two decimal places, accepting 73.02 (unrounded
  Z) to 73.04 (the book's, with Z = 0.92).""","number,number",
num(0,0.92,0.01,"0.92 (software: 0.9154)")+rng(1,73.0207,73.036,"73.04 (73.02 with the unrounded Z)")
+curve("c1",[(None,0.9154)],[(0,"70"),(0.9154,"x")],"Normal curve centered at 70 inches with the lower 82% shaded."),
HT+ZNOTE+"<p>What is the adult male height at the 82nd percentile?</p>\n\n<p>Use software to find the Z-score with 0.82 of the area to its left (two decimal places): [AB0]</p>\n\n<p>Height in inches (two decimal places): [AB1]</p>",
"<p>Again, we draw the figure first:</p>\n<p style=\"text-align:center;\">$c1</p>\n<p>Next, we want to find the Z-score at the 82nd percentile, which will be a positive value and can be found using software as `Z = 0.92`. Finally, the height `x` is found using the Z-score formula: `0.92 = (x - 70)/3.3`. This yields 73.04 inches or about 6&prime;1&Prime; as the height at the 82nd percentile.</p>")

write(S,"guided_practice_4.15_sat_95th_and_97.5th_percentiles.txt","Guided Practice 4.15, SAT 95th and 97.5th percentiles",G,
"- Four parts, equally weighted: each Z-score (within 0.01) and SAT score\n  (nearest whole number, within 1).","number,number,number,number",
num(0,1.6449,0.01,"1.6449")+num(1,1429,1,"1100 + 1.6449 &times; 200 &asymp; 1429")+num(2,1.96,0.01,"1.96")+num(3,1492,1,"1100 + 1.96 &times; 200 &asymp; 1492"),
SAT+ZNOTE+"<p>Use software to find each Z-score (four decimal places), then the SAT score (nearest whole number).</p>\n\n<p>95th percentile: Z = [AB0], SAT score = [AB1]</p>\n\n<p>97.5th percentile: Z = [AB2], SAT score = [AB3]</p>",
"<p>Short answers: (a) `Z_(95) = 1.6449 -> 1100 + 1.6449 xx 200 ~~ 1429` SAT score. (b) `Z_(97.5) = 1.96 -> 1100 + 1.96 xx 200 ~~ 1492` SAT score.</p>")

write(S,"guided_practice_4.16_male_heights_tail_areas.txt","Guided Practice 4.16, Taller than 6'2\"; shorter than 5'9\"",G,
"""- Four parts, equally weighted: each Z (within 0.01) and probability.
  The book rounds Z first (1.21 -> 0.1131; -0.30 -> 0.3821); software
  with the unrounded Z gives 0.1127 and 0.3809. Each probability
  accepts anything between the two.""","number,number,number,number",
num(0,1.21,0.01,"(74 - 70)/3.3 &asymp; 1.21")+rng(1,0.1127,0.1131,"0.1131 (0.1127 with the unrounded Z)")+num(2,-0.30,0.01,"(69 - 70)/3.3 &asymp; -0.30")+rng(3,0.3809,0.3821,"0.3821 (0.3809 with the unrounded Z)")
+curve("c1",[(1.2121,None)],[(0,"70"),(1.2121,"74")],"Normal curve centered at 70 inches with the region above 74 shaded.")
+curve("c2",[(None,-0.303)],[(0,"70"),(-0.303,"69")],"Normal curve centered at 70 inches with the region below 69 shaded."),
HT+ZNOTE+"<p>Round Z-scores to two decimal places and probabilities to four.</p>\n\n<p>(a) Probability that a randomly selected adult male is at least 6&prime;2&Prime; (74 inches): Z = [AB0], probability = [AB1]</p>\n\n<p>(b) Probability that an adult male is shorter than 5&prime;9&Prime; (69 inches): Z = [AB2], probability = [AB3]</p>",
"<p>(a) `Z = (74 - 70)/3.3 ~~ 1.21 -> 0.8869`, then subtract this value from 1 to get 0.1131.</p>\n<p style=\"text-align:center;\">$c1</p>\n<p>(b) `Z = (69 - 70)/3.3 ~~ -0.30 -> 0.3821`.</p>\n<p style=\"text-align:center;\">$c2</p>\n<p>(With the unrounded Z-scores, software gives 0.1127 and 0.3809.)</p>")

write(S,"example_4.17_between_5_9_and_6_2.txt","Example 4.17, Between 5'9\" and 6'2\"",E,
"""- One part. The book gives 1 - 0.3821 - 0.1131 = 0.5048 (from rounded
  Z-scores); software with the unrounded Z-scores gives 0.5063. Anything
  between the two is accepted.""","number",
rng(0,0.5048,0.5063,"1 - 0.3821 - 0.1131 = 0.5048 (0.5063 with unrounded Z-scores)")
+curve("c1",[(-0.303,1.2121)],[(0,"70"),(-0.303,"69"),(1.2121,"74")],"Normal curve centered at 70 inches with the region between 69 and 74 shaded."),
HT+"<p>From Guided Practice 4.16, the probability a male adult is shorter than 69 inches is about 0.3821, and the probability he is at least 74 inches is about 0.1131.</p>\n\n<p>What is the probability that a random adult male is between 5&prime;9&Prime; and 6&prime;2&Prime;? Round to four decimal places. [AB0]</p>",
"<p>These heights correspond to 69 inches and 74 inches. First, draw the figure. The area of interest is no longer an upper or lower tail.</p>\n<p style=\"text-align:center;\">$c1</p>\n<p>The total area under the curve is 1. If we find the area of the two tails that are not shaded (0.3821 and 0.1131), then we can find the middle area: `1 - 0.3821 - 0.1131 = 0.5048`. That is, the probability of being between 5&prime;9&Prime; and 6&prime;2&Prime; is 0.5048.</p>")

write(S,"guided_practice_4.18_sat_between_1100_and_1400.txt","Guided Practice 4.18, SAT between 1100 and 1400",G,"- One part (within 0.0001).","number",
num(0,0.4332,0.0001,"1 - 0.5000 - 0.0668 = 0.4332")+curve("c1",[(0,1.5)],[(0,"1100"),(1.5,"1400")],"Normal curve centered at 1100 with the region between 1100 and 1400 shaded."),
SAT+ZNOTE+"<p>What proportion of SAT takers get between 1100 and 1400? Round to four decimal places. [AB0]</p>",
"<p>First find the proportion who get below 1100 and the proportion that get above 1400: `Z_(1100) = 0.00 -> 0.5000` (area below), `Z_(1400) = 1.5 -> 0.0668` (area above). Final answer: `1.0000 - 0.5000 - 0.0668 = 0.4332`.</p>\n<p style=\"text-align:center;\">$c1</p>")

write(S,"guided_practice_4.19_male_heights_5_5_to_5_7.txt","Guided Practice 4.19, Between 5'5\" and 5'7\"",G,
"""- One part, as a proportion. The book gives 0.1171 (with Z rounded to
  -1.52 and -0.91); unrounded Z-scores give 0.1168. Anything between
  0.1168 and 0.1172 is accepted.""","number",
rng(0,0.1168,0.1172,"0.1171 (0.1168 with unrounded Z-scores)")
+curve("c1",[(-1.5152,-0.9091)],[(0,"70"),(-1.5152,"65"),(-0.9091,"67")],"Normal curve centered at 70 inches with the region between 65 and 67 shaded."),
HT+ZNOTE+"<p>What proportion of adult males are between 5&prime;5&Prime; and 5&prime;7&Prime;? Round to four decimal places. [AB0]</p>",
"<p>5&prime;5&Prime; is 65 inches (`Z ~~ -1.52`). 5&prime;7&Prime; is 67 inches (`Z ~~ -0.91`). Numerical solution: `1.000 - 0.0643 - 0.8186 = 0.1171`, i.e. 11.71%. (Software with the unrounded Z-scores gives 0.1168.)</p>\n<p style=\"text-align:center;\">$c1</p>")

write(S,"guided_practice_4.20_68_95_99.7_rule.txt","Guided Practice 4.20, Confirming the 68-95-99.7 rule",G,"- Three parts, equally weighted (within 0.0001).","number,number,number",
num(0,0.6827,0.0001,"0.6827")+num(1,0.9545,0.0001,"0.9545")+num(2,0.9973,0.0001,"0.9973"),
"<p>Use software to confirm that about 68%, 95%, and 99.7% of observations fall within 1, 2, and 3 standard deviations of the mean in the normal distribution. Round to four decimal places.</p>\n\n<p>Area between `Z = -1` and `Z = 1`: [AB0]</p>\n<p>Area between `Z = -2` and `Z = 2`: [AB1]</p>\n<p>Area between `Z = -3` and `Z = 3`: [AB2]</p>",
"<p>Using software, we get 0.6827 within 1 standard deviation, 0.9545 within 2 standard deviations, and 0.9973 within 3 standard deviations.</p>")

write(S,"guided_practice_4.21_sat_68_95_rule.txt","Guided Practice 4.21, SAT scores and the 68-95-99.7 rule",G,
"- Two parts, equally weighted, in percent (within 0.5: the rule gives 95\n  and 47.5; exact areas, 95.45 and 47.72, also count).","number,number",
num(0,95,0.5,"about 95%")+num(1,47.5,0.5,"about 47.5%"),
SAT+"<p>About 68%, 95%, and 99.7% of observations fall within 1, 2, and 3 standard deviations of the mean in a normal distribution.</p>\n\n<p>About what percent of test takers score 700 to 1500? [AB0]%</p>\n\n<p>About what percent score between 1100 and 1500? [AB1]%</p>",
"<p>(a) 700 and 1500 represent two standard deviations below and above the mean, which means about 95% of test takers will score between 700 and 1500. (b) These test takers would be evenly split by the center of the distribution, 1100, so `95%/2 = 47.5%` of all test takers score between 1100 and 1500.</p>")

items=[("Guided Practice 4.1","Normal shorthand"),("Example 4.2","Ann's SAT vs. Tom's ACT"),("Guided Practice 4.3","Tom's Z-score"),("Guided Practice 4.4","A Z-score from N(3, 2)"),
 ("Guided Practice 4.5","Possum Z-scores"),("Guided Practice 4.6","Which possum is more unusual?"),("Example 4.7","Shannon: at least 1190"),("Guided Practice 4.8","Shannon: less than 1190"),
 ("Example 4.9","Edward's percentile"),("Guided Practice 4.10","Who did better than Edward?"),("Guided Practice 4.11","Stuart: 1500"),("Guided Practice 4.12","Mike's and Jose's percentiles"),
 ("Example 4.13","Erik at the 40th percentile"),("Example 4.14","Height at the 82nd percentile"),("Guided Practice 4.15","SAT 95th and 97.5th percentiles"),
 ("Guided Practice 4.16","Taller than 6'2\"; shorter than 5'9\""),("Example 4.17","Between 5'9\" and 6'2\""),("Guided Practice 4.18","SAT between 1100 and 1400"),
 ("Guided Practice 4.19","Between 5'5\" and 5'7\""),("Guided Practice 4.20","Confirming 68-95-99.7"),("Guided Practice 4.21","SAT and the 68-95-99.7 rule")]
setup(S,"Normal distribution","ch_distributions/HTML/4-1-normal-distribution.html",items,
"""This is a heavy section (21 items), so here is a suggested CORE assignment
of 13 items; the other 8 work as extra reading/practice.

  CORE:  Example 4.2, GP 4.5, Example 4.7, Example 4.9, GP 4.11, GP 4.12,
         Example 4.13, GP 4.15, GP 4.16, Example 4.17, GP 4.19, GP 4.20,
         GP 4.21
  EXTRA: GP 4.1, GP 4.3, GP 4.4, GP 4.6, GP 4.8, GP 4.10, Example 4.14,
         GP 4.18

All probabilities use software (the book's own approach), never the
normal table. Where the book rounds Z before using software, the answer
accepts the range from that value to the unrounded-Z value. No image
files: the shaded normal curves are drawn in the Detailed Solutions.""")
print("done")
