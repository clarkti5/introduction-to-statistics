import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oi_reading_lib import *
E, G = "Example", "Guided Practice"
def T(rows, head=None):
    s = '<table style="border-collapse:collapse; margin:0.5em auto;">\n'
    if head: s += "<tr>" + "".join(f'<th style="padding:0.2em 0.7em;">{h}</th>' for h in head) + "</tr>\n"
    for r in rows: s += "<tr>" + "".join(f'<td style="padding:0.2em 0.7em; text-align:center;">{c}</td>' for c in r) + "</tr>\n"
    return s + "</table>"
def IMG(v): return f'<p style="text-align:center;">${v}</p>'
def calc(i, expr, show):
    return f'$answer[{i}] = "{expr}"\n$abstolerance[{i}] = 0.00005\n$showanswer[{i}] = "{show}"\n'
CALC_NOTE = "- \"Calculated\" boxes accept an exact fraction or expression, or a decimal\n  rounded to four places (within 0.00005)."
FRAC = "Enter each probability as a fraction (such as 1/15) or as a decimal rounded to four decimal places."

# ======================= 3.3 =======================
S = "3.3"
PROF = "<p>Professors sometimes select a student at random to answer a question. Each student has an equal chance of being selected, and there are 15 people in your class (none are skipping).</p>"
write(S,"example_3.47_chance_professor_picks_you.txt","Example 3.47, Will the professor pick you?",E,CALC_NOTE+"\n- One part.","calculated",
calc(0,"1/15","1/15 &asymp; 0.0667"),
PROF+f"\n<p>What is the chance that she will pick you for the next question? {FRAC}</p>\n\n<p>[AB0]</p>",
"<p>If there are 15 people to ask and none are skipping class, then the probability is `1/15`, or about 0.0667.</p>")

write(S,"example_3.48_not_picked_without_replacement.txt","Example 3.48, Not picked for 3 questions (no repeats)",E,
"- Four parts, equally weighted (calculated): the three probabilities of\n  not being picked and their product (12/15 = 0.80).\n"+CALC_NOTE,"calculated,calculated,calculated,calculated",
calc(0,"14/15","14/15")+calc(1,"13/14","13/14")+calc(2,"12/13","12/13")+calc(3,"12/15","(14/15)(13/14)(12/13) = 12/15 = 0.80"),
PROF+f"\n<p>The professor asks 3 questions, and she will not pick the same person twice in a given lecture. What is the probability that you will not be selected? {FRAC}</p>\n\n<p>Probability you are not picked for the first question: [AB0]</p>\n\n<p>If you were not picked for the first question, probability you are not picked for the second: [AB1]</p>\n\n<p>If you were not picked for the first two, probability you are not picked for the third: [AB2]</p>\n\n<p>Probability you are not picked for any of the three questions: [AB3]</p>",
"<p>For the first question, she will pick someone else with probability `14/15`. When she asks the second question, she only has 14 people who have not yet been asked. Thus, if you were not picked on the first question, the probability you are again not picked is `13/14`. Similarly, the probability you are again not picked on the third question is `12/13`, and the probability of not being picked for any of the three questions is</p>\n<p>`P(text(not picked in 3 questions)) = 14/15 xx 13/14 xx 12/13 = 12/15 = 0.80`</p>")

write(S,"guided_practice_3.49_which_rule.txt","Guided Practice 3.49, Which rule allowed us to multiply?",G,
"- Two parts, equally weighted: the rule (drop-down) and the kind of\n  probabilities multiplied (multiple choice).","choices,choices",
sel(0,'array("the General Multiplication Rule","the Multiplication Rule for independent processes","the Addition Rule for disjoint events","the complement rule")',0)
+ mc(1,["One marginal probability and two conditional probabilities","Three marginal probabilities of independent events","Three joint probabilities","Three probabilities of disjoint events"],0),
PROF+"\n<p>In Example 3.48, the professor asked 3 questions without picking anyone twice, and we found `P(text(not picked in 3 questions)) = 14/15 xx 13/14 xx 12/13 = 0.80`.</p>\n\n<p>What rule permitted us to multiply these probabilities? [AB0]</p>\n\n<p>The three probabilities that were multiplied were:<br/>[AB1]</p>",
"<p>The three probabilities we computed were actually one marginal probability, `P(text(Q1 = not_picked))`, and two conditional probabilities:</p>\n<p>`P(text(Q2 = not_picked) | text(Q1 = not_picked))` and `P(text(Q3 = not_picked) | text(Q1 = not_picked, Q2 = not_picked))`</p>\n<p>Using the General Multiplication Rule, the product of these three probabilities is the probability of not being picked in 3 questions.</p>")

write(S,"example_3.50_not_picked_with_replacement.txt","Example 3.50, Not picked for 3 questions (repeats allowed)",E,
"- Two parts, equally weighted: the probability (calculated; key\n  (14/15)^3 = 0.8130, book 0.813) and the comparison (drop-down).\n"+CALC_NOTE,"calculated,choices",
calc(0,"(14/15)^3","(14/15)^3 &asymp; 0.8130")+sel(1,'array("slightly higher than","slightly lower than","exactly the same as")',0),
PROF+f"\n<p>Now suppose the professor randomly picks without regard to who she already selected, i.e. students can be picked more than once. What is the probability that you will not be picked for any of the three questions? {FRAC}</p>\n\n<p>[AB0]</p>\n\n<p>Your chance of not being picked is [AB1] it was when she picked a new person for each question (0.80).</p>",
"<p>Each pick is independent, and the probability of not being picked for any individual question is `14/15`. Thus, we can use the Multiplication Rule for independent processes:</p>\n<p>`P(text(not picked in 3 questions)) = 14/15 xx 14/15 xx 14/15 ~~ 0.8130`</p>\n<p>You have a slightly higher chance of not being picked compared to when she picked a new person for each question. However, you now may be picked more than once.</p>")

write(S,"guided_practice_3.51_picked_all_three.txt","Guided Practice 3.51, Picked for all three questions",G,
"- One part (calculated; (1/15)^3 = 0.000296, which is 0.0003 at four\n  decimal places).\n"+CALC_NOTE,"calculated",
calc(0,"(1/15)^3","(1/15)^3 &asymp; 0.0003 (0.000296)"),
PROF+f"\n<p>The professor picks without regard to who she already selected, so students can be picked more than once. What is the probability of being picked to answer all three questions? {FRAC}</p>\n\n<p>[AB0]</p>",
"<p>`P(text(being picked to answer all three questions)) = (1/15)^3 ~~ 0.000296`, or 0.0003 to four decimal places.</p>")

RAFFLE = "<p>Your department is holding a raffle. They sell 30 tickets and offer seven prizes, drawing one ticket for each prize. You buy one ticket.</p>"
write(S,"guided_practice_3.52_raffle_with_and_without_replacement.txt","Guided Practice 3.52, A raffle with and without replacement",G,
"- Two parts, equally weighted (calculated; keys 7/30 = 0.2333 and\n  1 - (29/30)^7 = 0.2113; the book shows 0.233 and 0.211).\n"+CALC_NOTE,"calculated,calculated",
calc(0,"7/30","1 - 23/30 = 7/30 &asymp; 0.2333")+calc(1,"1-(29/30)^7","1 - (29/30)^7 &asymp; 0.2113"),
RAFFLE+f"\n<p>{FRAC}</p>\n\n<p>The tickets are sampled <em>without replacement</em> (selected tickets are not placed back in the hat). Probability of winning a prize: [AB0]</p>\n\n<p>The tickets are sampled <em>with replacement</em>. Probability of winning (at least) one prize: [AB1]</p>",
"<p>(a) First determine the probability of not winning. The tickets are sampled without replacement, which means the probability you do not win on the first draw is `29/30`, `28/29` for the second, ..., and `23/24` for the seventh. The probability you win no prize is the product of these separate probabilities: `23/30`. That is, the probability of winning a prize is `1 - 23/30 = 7/30 ~~ 0.2333`.</p>\n<p>(b) When the tickets are sampled with replacement, there are seven independent draws. Again we first find the probability of not winning a prize: `(29/30)^7 ~~ 0.7887`. Thus, the probability of winning (at least) one prize when drawing with replacement is about 0.2113.</p>")

write(S,"guided_practice_3.53_compare_sampling_methods.txt","Guided Practice 3.53, How much does the sampling method matter?",G,
"- One multiple-choice part.","choices",
mc(0,["Sampling without replacement gives about a 10% larger chance of winning, but then at most one prize can be won.",
      "Sampling with replacement gives a much larger chance of winning.",
      "The sampling method makes no difference at all.",
      "Sampling without replacement doubles the chance of winning."],0),
RAFFLE+"\n<p>In Guided Practice 3.52, the probability of winning a prize was about 0.2333 when tickets were sampled without replacement and about 0.2113 when sampled with replacement.</p>\n\n<p>How much influence does the sampling method have on your chances of winning a prize?<br/>[AB0]</p>",
"<p>There is about a 10% larger chance of winning a prize when using sampling without replacement (`0.2333/0.2113 ~~ 1.10`). However, at most one prize may be won under this sampling procedure.</p>")

setup(S,"Sampling from a small population","ch_probability/HTML/3-3-sampling-from-a-small-population.html",
 [("Example 3.47","Will the professor pick you?"),("Example 3.48","Not picked: without replacement"),("Guided Practice 3.49","Which rule allowed us to multiply?"),
  ("Example 3.50","Not picked: with replacement"),("Guided Practice 3.51","Picked for all three"),("Guided Practice 3.52","Raffle: with and without replacement"),
  ("Guided Practice 3.53","How much does the method matter?")],
 "Probability boxes use the \"calculated\" answer type (fractions accepted).", software=False)

# ======================= 3.4 =======================
S = "3.4"
BOOKS = ("<p>Two books are assigned for a statistics class: a textbook ($137) and its corresponding study guide ($33). The university bookstore determined 20% of enrolled students do not buy either book, "
         "55% buy the textbook only, and 25% buy both books, and these percentages are relatively constant from one term to another.</p>")
MONEY = "Give dollar amounts to two decimal places."
write(S,"example_3.54_expected_books_sold.txt","Example 3.54, How many books will the bookstore sell?",E,"- One part (exact).","number",exact(0,105),
BOOKS+"\n<p>If there are 100 students enrolled, how many books should the bookstore expect to sell to this class? [AB0]</p>",
"<p>Around 20 students will not buy either book (0 books total), about 55 will buy one book (55 books total), and approximately 25 will buy two books (totaling 50 books for these 25 students). The bookstore should expect to sell about 105 books for this class.</p>")

write(S,"guided_practice_3.55_more_or_less_than_105.txt","Guided Practice 3.55, Exactly 105 books?",G,"- One multiple-choice part.","choices",
mc(0,["No: there is natural variability, so the actual number will probably be close to 105 but not exactly 105.","Yes: the bookstore will always sell exactly 105 books.","Yes: any difference means the percentages are wrong.","No: the number of books sold is unrelated to the percentages."],0),
BOOKS+"\n<p>With 100 students, the bookstore expects to sell about 105 books. Would you be surprised if the bookstore sold slightly more or less than 105 books?<br/>[AB0]</p>",
"<p>If they sell a little more or a little less, this should not be a surprise. There is natural variability in observed data. For example, if we would flip a coin 100 times, it will not usually come up heads exactly half the time, but it will probably be close.</p>")

write(S,"example_3.56_expected_revenue_100_students.txt","Example 3.56, Expected revenue from 100 students",E,
"- Three parts, equally weighted, in dollars (within 0.01).","number,number,number",
num(0,7535,0.01,"&#36;137 &times; 55 = &#36;7,535")+num(1,4250,0.01,"&#36;170 &times; 25 = &#36;4,250")+num(2,11785,0.01,"&#36;7,535 + &#36;4,250 = &#36;11,785"),
BOOKS+f"\n<p>How much revenue should the bookstore expect from this class of 100 students? {MONEY}</p>\n\n<p>Revenue from the students who buy only the textbook: $[AB0]</p>\n\n<p>Revenue from the students who buy both books: $[AB1]</p>\n\n<p>Total expected revenue: $[AB2]</p>",
"<p>About 55 students will just buy a textbook, providing revenue of `$137 xx 55 = $7,535`. The roughly 25 students who buy both the textbook and the study guide would pay a total of `($137 + $33) xx 25 = $170 xx 25 = $4,250`. Thus, the bookstore should expect to generate about `$7,535 + $4,250 = $11,785` from these 100 students for this one class. However, there might be some sampling variability so the actual amount may differ by a little bit.</p>")

write(S,"example_3.57_average_revenue_per_student.txt","Example 3.57, Average revenue per student",E,"- One part, in dollars (within 0.01).","number",
num(0,117.85,0.01,"&#36;11,785/100 = &#36;117.85"),
BOOKS+f"\n<p>The expected total revenue from 100 students is $11,785. What is the average revenue per student for this course? {MONEY}</p>\n\n<p>$[AB0]</p>",
"<p>The expected total revenue is $11,785, and there are 100 students. Therefore the expected revenue per student is `$11,785/100 = $117.85`.</p>")

EVTAB = ("<p>If `X` takes outcomes `x_1, ..., x_k` with probabilities `P(X = x_1), ..., P(X = x_k)`, then</p>\n"
         "<p style=\"text-align:center;\">`mu = E(X) = sum_(i=1)^k x_i P(X = x_i)` &nbsp;&nbsp; and &nbsp;&nbsp; `sigma^2 = Var(X) = sum_(i=1)^k (x_i - mu)^2 P(X = x_i)`</p>\n"
         "<p>and the standard deviation is `sigma = sqrt(sigma^2)`.</p>")
write(S,"example_3.58_expected_value_variance_revenue.txt","Example 3.58, Expected value, variance, and SD of revenue",E,
"- Three parts, equally weighted: E(X) within 0.01, Var(X) within 0.5\n  (key 3659.33; the book rounds to 3659.3), and SD within 0.01 ($60.49).","number,number,number",
"$mu = 0*0.20 + 137*0.55 + 170*0.25\n$v = (0-$mu)^2*0.20 + (137-$mu)^2*0.55 + (170-$mu)^2*0.25\n$sd = sqrt($v)\n$dv = prettyreal($v,2,\"\")\n$dsd = prettyreal($sd,2,\"\")\n"
+ num(0,"$mu",0.01,"117.85")+num(1,"$v",0.5,"$dv")+num(2,"$sd",0.01,"$dsd"),
BOOKS+"\n<p>Let `X` be the revenue the bookstore receives from a single statistics student:</p>\n"+T([["`x_i`","$0","$137","$170"],["`P(X = x_i)`","0.20","0.55","0.25"]],["`i`","1","2","3"])+EVTAB+"""
<p>Round to two decimal places.</p>

<p>Expected value, `mu = E(X)`: [AB0]</p>

<p>Variance, `sigma^2`: [AB1]</p>

<p>Standard deviation, `sigma`: [AB2]</p>""",
"<p>It is useful to construct a table that holds computations for each outcome separately, then add up the results.</p>\n"
+T([["`x_i`","$0","$137","$170",""],["`P(X = x_i)`","0.20","0.55","0.25",""],["`x_i xx P(X = x_i)`","0","75.35","42.50","117.85"],["`x_i - mu`","&minus;117.85","19.15","52.15",""],["`(x_i - mu)^2`","13888.62","366.72","2719.62",""],["`(x_i - mu)^2 xx P(X = x_i)`","2777.7","201.7","679.9","3659.3"]],["`i`","1","2","3","Total"])
+"\n<p>Thus, the expected value is `mu = 117.85`. The variance of `X` is `sigma^2 ~~ 3659.3`, which means the standard deviation is `sigma = sqrt(3659.3) ~~ $60.49`.</p>")

write(S,"guided_practice_3.59_chemistry_textbook_revenue.txt","Guided Practice 3.59, Revenue from a chemistry student",G,
"""- Six parts, equally weighted: (a) the proportion who buy neither book;
  (b) the probability distribution of Y, as the probability for each of
  the three revenue values (within 0.0001); (c) E(Y) within 0.01; and
  (d) the SD within 0.01 (key $69.28, as in the book).""","number,number,number,number,number,number",
"$mu = 0*0.15 + 159*0.25 + 200*0.60\n$v = (0-$mu)^2*0.15 + (159-$mu)^2*0.25 + (200-$mu)^2*0.60\n$sd = sqrt($v)\n$dv = prettyreal($v,2,\"\")\n$dsd = prettyreal($sd,2,\"\")\n"
+ num(0,0.15,0.0001,"1 - 0.25 - 0.60 = 0.15")+num(1,0.15,0.0001,"0.15")+num(2,0.25,0.0001,"0.25")+num(3,0.60,0.0001,"0.60")+num(4,"$mu",0.01,"159.75")+num(5,"$sd",0.01,"$dsd"),
"<p>The bookstore also offers a chemistry textbook for $159 and a book supplement for $41. From past experience, they know about 25% of chemistry students just buy the textbook while 60% buy both the textbook and supplement. Assume no students buy the supplement without the textbook. Let `Y` represent the revenue from a single student.</p>\n"+EVTAB+"""
<p>(a) What proportion of students don&rsquo;t buy either book? [AB0]</p>

<p>(b) Complete the probability distribution of `Y`:</p>
"""+T([["`y_i`","$0 (no book)","$159 (textbook)","$200 (both)"],["`P(Y = y_i)`","[AB1]","[AB2]","[AB3]"]])+"""

<p>(c) Expected revenue from a single chemistry student, in dollars (two decimal places): [AB4]</p>

<p>(d) Standard deviation of the revenue from a single student, in dollars (two decimal places): [AB5]</p>""",
"<p>(a) 100% &minus; 25% &minus; 60% = 15% of students do not buy any books for the class. Part (b) is represented by the first two lines in the table below. The expectation for part (c) is given as the total on the line `y_i xx P(Y = y_i)`. The result of part (d) is the square root of the variance listed in the total on the last line: `sigma = sqrt(Var(Y)) ~~ $69.28`.</p>\n"
+T([["`y_i`","0.00","159.00","200.00",""],["`P(Y = y_i)`","0.15","0.25","0.60",""],["`y_i xx P(Y = y_i)`","0.00","39.75","120.00","`E(Y) = 159.75`"],["`y_i - E(Y)`","&minus;159.75","&minus;0.75","40.25",""],["`(y_i - E(Y))^2`","25520.06","0.56","1620.06",""],["`(y_i - E(Y))^2 xx P(Y)`","3828.0","0.1","972.0","`Var(Y) ~~ 4800`"]],["`i` (scenario)","1 (noBook)","2 (textbook)","3 (both)","Total"]))

COMMUTE = "<p>John travels to work five days a week. We use `X_1` to represent his travel time on Monday, `X_2` his travel time on Tuesday, and so on, through `X_5` on Friday.</p>"
write(S,"example_3.60_weekly_travel_time_equation.txt","Example 3.60, John's weekly travel time",E,"- One multiple-choice part.","choices",
mc(0,["W = X₁ + X₂ + X₃ + X₄ + X₅","W = 5X₁","W = (X₁ + X₂ + X₃ + X₄ + X₅)/5","W = X₁ × X₂ × X₃ × X₄ × X₅"],0),
COMMUTE+"\n<p>Which equation represents his travel time for the week, `W`?<br/>[AB0]</p>",
"<p>His total weekly travel time is the sum of the five daily values: `W = X_1 + X_2 + X_3 + X_4 + X_5`. Breaking the weekly travel time `W` into pieces provides a framework for understanding each source of randomness and is useful for modeling `W`.</p>")

write(S,"example_3.61_expected_weekly_commute.txt","Example 3.61, Expected weekly commute",E,"- One part (exact).","number",exact(0,90),
COMMUTE+"\n<p>It takes John an average of 18 minutes each day to commute to work. What would you expect his total commute time to be for the week, in minutes? [AB0]</p>",
"<p>We were told that the average (i.e. expected value) of the commute time is 18 minutes per day: `E(X_i) = 18`. To get the expected time for the sum of the five days, we can add up the expected time for each individual day:</p>\n<p>`E(W) = E(X_1) + E(X_2) + E(X_3) + E(X_4) + E(X_5) = 18 + 18 + 18 + 18 + 18 = 90` minutes</p>\n<p>The expectation of the total time is equal to the sum of the expected individual times. More generally, the expectation of a sum of random variables is always the sum of the expectation for each random variable.</p>")

ELENA = "<p>Elena is selling a TV at a cash auction and also intends to buy a toaster oven in the auction. Let `X` represent the profit for selling the TV and `Y` represent the cost of the toaster oven.</p>"
write(S,"guided_practice_3.62_elena_net_change_equation.txt","Guided Practice 3.62, Elena's net change in cash",G,"- One multiple-choice part.","choices",
mc(0,["X − Y","X + Y","Y − X","X × Y"],0),
ELENA+"\n<p>Which expression represents the net change in Elena&rsquo;s cash?<br/>[AB0]</p>",
"<p>She will make `X` dollars on the TV but spend `Y` dollars on the toaster oven: `X - Y`.</p>")

write(S,"guided_practice_3.63_elena_expected_net.txt","Guided Practice 3.63, Elena's expected net gain",G,"- One part, in dollars (within 0.01).","number",
num(0,152,0.01,"175 - 23 = 152"),
ELENA+"\n<p>Based on past auctions, Elena figures she should expect to make about $175 on the TV and pay about $23 for the toaster oven. In total, how much should she expect to make (in dollars)? [AB0]</p>",
"<p>`E(X - Y) = E(X) - E(Y) = 175 - 23 = $152`. She should expect to make about $152.</p>")

write(S,"guided_practice_3.64_exactly_90_minutes_or_152.txt","Guided Practice 3.64, Exactly 90 minutes? Exactly $152?",G,"- One multiple-choice part.","choices",
mc(0,["No: there is probably some variability, such as traffic from day to day and auction prices depending on the merchandise and the attendees.","Yes: expected values are always exactly what happens.","Yes: John's commute is always exactly 18 minutes.","No: expected values are never close to what happens."],0),
"<p>John&rsquo;s expected weekly commute is 90 minutes, and Elena expects to make $152 at her auctions.</p>\n\n<p>Would you be surprised if John&rsquo;s weekly commute wasn&rsquo;t exactly 90 minutes or if Elena didn&rsquo;t make exactly $152?<br/>[AB0]</p>",
"<p>No, since there is probably some variability. For example, the traffic will vary from one day to next, and auction prices will vary depending on the quality of the merchandise and the interest of the attendees.</p>")

LEON = ("<p>Leonard has invested $6000 in Caterpillar Inc (stock ticker: CAT) and $2000 in Exxon Mobil Corp (XOM). Let `X` represent the change in Caterpillar&rsquo;s stock next month and `Y` the change in Exxon Mobil&rsquo;s stock next month, "
        "in decimal form (e.g. if Caterpillar&rsquo;s stock increases 1%, then `X = 0.01`; if it loses 1%, then `X = -0.01`).</p>")
write(S,"example_3.65_leonard_portfolio_equation.txt","Example 3.65, Leonard's stock portfolio",E,"- One multiple-choice part.","choices",
mc(0,["$6000 × X + $2000 × Y","$8000 × (X + Y)","$6000 × Y + $2000 × X","($6000 + $2000) × X × Y"],0),
LEON+"\n<p>Which equation describes how much money will be made or lost in Leonard&rsquo;s stocks for the month?<br/>[AB0]</p>",
"<p>We can write an equation for Leonard&rsquo;s gain as `$6000 xx X + $2000 xx Y`. If we plug in the change in the stock value for `X` and `Y`, this equation gives the change in value of Leonard&rsquo;s stock portfolio for the month. A positive value represents a gain, and a negative value represents a loss.</p>")

write(S,"guided_practice_3.66_leonard_expected_change.txt","Guided Practice 3.66, Leonard's expected gain",G,"- One part, in dollars (within 0.01).","number",
num(0,124,0.01,"6000(0.020) + 2000(0.002) = 124"),
LEON+"\n<p>Leonard&rsquo;s gain for the month is `$6000 xx X + $2000 xx Y`. Caterpillar stock has recently been rising at 2.0% and Exxon Mobil&rsquo;s at 0.2% per month, respectively. Compute the expected change in Leonard&rsquo;s stock portfolio for next month, in dollars. [AB0]</p>",
"<p>`E($6000 xx X + $2000 xx Y) = $6000 xx 0.020 + $2000 xx 0.002 = $124`.</p>")

write(S,"guided_practice_3.67_surprised_by_a_loss.txt","Guided Practice 3.67, Would a loss be surprising?",G,"- One multiple-choice part.","choices",
mc(0,["No: while stocks tend to rise over time, they are often volatile in the short term.","Yes: a positive expected gain means he cannot lose money.","Yes: stocks never lose value in a single month.","No: stocks always lose money in the short term."],0),
LEON+"\n<p>Leonard&rsquo;s expected gain for next month is $124. Would you be surprised if he actually had a loss this month?<br/>[AB0]</p>",
"<p>No. While stocks tend to rise over time, they are often volatile in the short term.</p>")

VARLC = "<p>For independent random variables `X` and `Y` and constants `a` and `b`, the variance of the linear combination is `Var(aX + bY) = a^2 Var(X) + b^2 Var(Y)`, and the standard deviation is its square root.</p>"
write(S,"example_3.68_variance_of_weekly_commute.txt","Example 3.68, Uncertainty in John's weekly commute",E,
"- Two parts, equally weighted: the variance (exact) and the SD in\n  minutes (within 0.01; sqrt(80) = 8.94).","number,number",
num(0,80,0.0001,"5 &times; 16 = 80")+num(1,"sqrt(80)",0.01,"sqrt(80) &asymp; 8.94"),
COMMUTE+"\n<p>John&rsquo;s weekly commute is `W = X_1 + X_2 + X_3 + X_4 + X_5`. Suppose John&rsquo;s daily commute has a standard deviation of 4 minutes, and each day&rsquo;s commute time is independent of the others.</p>\n"+VARLC.replace("For independent random variables `X` and `Y`","For independent random variables")+"\n<p>Variance of the total weekly commute time: [AB0]</p>\n\n<p>Standard deviation of the weekly commute time, in minutes (two decimal places): [AB1]</p>",
"<p>Each coefficient is 1, and the variance of each day&rsquo;s time is `4^2 = 16`. Thus, the variance of the total weekly commute time is</p>\n<p>`1^2 xx 16 + 1^2 xx 16 + 1^2 xx 16 + 1^2 xx 16 + 1^2 xx 16 = 5 xx 16 = 80`</p>\n<p>and the standard deviation is `sqrt(80) ~~ 8.94`. The standard deviation for John&rsquo;s weekly work commute time is about 9 minutes.</p>")

write(S,"guided_practice_3.69_is_independence_valid.txt","Guided Practice 3.69, Are John's daily commutes independent?",G,"- One multiple-choice part.","choices",
mc(0,["Maybe not: if traffic has a weekly cycle (e.g. Fridays are worse) and John drives, independence is probably not reasonable; if he walks, it probably is.",
      "Yes: commute times are always independent.",
      "No: commute times are never independent, no matter how John travels.",
      "It doesn't matter: the variance formula does not require independence."],0),
COMMUTE+"\n<p>The computation of the variance of John&rsquo;s weekly commute relied on an important assumption: the commute time for each day is independent of the time on other days of that week. Do you think this is valid?<br/>[AB0]</p>",
"<p>One concern is whether traffic patterns tend to have a weekly cycle (e.g. Fridays may be worse than other days). If that is the case, and John drives, then the assumption is probably not reasonable. However, if John walks to work, then his commute is probably not affected by any weekly traffic cycle.</p>")

write(S,"guided_practice_3.70_sd_of_elena_net_gain.txt","Guided Practice 3.70, The SD of Elena's net gain",G,
"- Two parts, equally weighted: the variance (exact) and the SD in\n  dollars (within 0.01; sqrt(689) = 26.25).","number,number",
num(0,689,0.0001,"625 + 64 = 689")+num(1,"sqrt(689)",0.01,"sqrt(689) &asymp; 26.25"),
ELENA+"\n<p>Elena&rsquo;s net gain is `X - Y = (1) xx X + (-1) xx Y`. Suppose the two auctions are approximately independent and the variability in auction prices associated with the TV and toaster oven can be described using standard deviations of $25 and $8.</p>\n"+VARLC+"\n<p>Variance of Elena&rsquo;s net gain: [AB0]</p>\n\n<p>Standard deviation of Elena&rsquo;s net gain, in dollars (two decimal places): [AB1]</p>",
"<p>The equation for Elena can be written as `(1) xx X + (-1) xx Y`. The variances of `X` and `Y` are 625 and 64. We square the coefficients and plug in the variances:</p>\n<p>`(1)^2 xx Var(X) + (-1)^2 xx Var(Y) = 1 xx 625 + 1 xx 64 = 689`</p>\n<p>The variance of the linear combination is 689, and the standard deviation is the square root of 689: about $26.25.</p>")

setup(S,"Random variables","ch_probability/HTML/3-4-random-variables.html",
 [("Example 3.54","Expected books sold"),("Guided Practice 3.55","Exactly 105 books?"),("Example 3.56","Expected revenue, 100 students"),("Example 3.57","Average revenue per student"),
  ("Example 3.58","E(X), Var(X), SD of revenue"),("Guided Practice 3.59","Chemistry textbook revenue"),("Example 3.60","Weekly travel time equation"),("Example 3.61","Expected weekly commute"),
  ("Guided Practice 3.62","Elena's net change equation"),("Guided Practice 3.63","Elena's expected net gain"),("Guided Practice 3.64","Exactly 90 minutes? $152?"),
  ("Example 3.65","Leonard's portfolio equation"),("Guided Practice 3.66","Leonard's expected gain"),("Guided Practice 3.67","Would a loss be surprising?"),
  ("Example 3.68","Variance/SD of the weekly commute"),("Guided Practice 3.69","Is independence valid?"),("Guided Practice 3.70","SD of Elena's net gain")],
"""This section has 17 items, so here is a suggested CORE assignment of 10;
the other 7 are quick multiple-choice or one-step items that work as
extra reading/practice.

  CORE:  Example 3.54, Example 3.56, Example 3.58, GP 3.59,
         Example 3.61, GP 3.63, GP 3.66, Example 3.68, GP 3.69, GP 3.70
  EXTRA: GP 3.55, Example 3.57, Example 3.60, GP 3.62, GP 3.64,
         Example 3.65, GP 3.67

Dollar amounts and standard deviations are to two decimal places.""", software=False)

# ======================= 3.5 =======================
S = "3.5"
I_FDIC = ("fdicHistograms.png","bins","Four hollow histograms of the heights (cm) of 3,000,000 US adults, from 140 to 200 cm, drawn with increasingly narrow bins; the shape is the same in each, with more detail as the bins narrow.")
I_HGT = ("usHeightsHist180185.png","heights","Hollow histogram of US adult heights (cm) with bins of width 2.5 cm; the two bins from 180 to 185 cm are shaded.")
write(S,"example_3.71_changing_the_number_of_bins.txt","Example 3.71, Changing the number of bins",E,
"- Two parts, equally weighted, both multiple choice.","choices,choices",
mc(0,["Adding more bins provides greater detail.","Adding more bins changes the center of the distribution.","Adding more bins makes the distribution skewed.","Adding more bins always hides the shape of the distribution."],0)
+ mc(1,["The sample is extremely large, so there are still many observations in each narrow bin.","The heights are all whole numbers.","Narrow bins always work well for any sample size.","The data are categorical."],0),
"<p>The hollow histograms below show the heights of a very large sample of US adults (3,000,000 people), using different numbers of bins.</p>\n"+IMG("bins")+"\n\n<p>How does changing the number of bins allow you to make different interpretations of the data?<br/>[AB0]</p>\n\n<p>Why do the much smaller bins still work well here?<br/>[AB1]</p>",
"<p>Adding more bins provides greater detail. This sample is extremely large, which is why much smaller bins still work well. Usually we do not use so many bins with smaller sample sizes since small counts per bin mean the bin heights are very volatile.</p>",images=[I_FDIC])

write(S,"example_3.72_proportion_180_to_185_cm.txt","Example 3.72, Proportion between 180 cm and 185 cm",E,
"- One part (within 0.0001; key 0.1172, as in the book).","number",
num(0,0.1172,0.0001,"(195307 + 156239)/3000000 &asymp; 0.1172"),
"<p>The histogram shows the heights of a sample of 3,000,000 US adults. The two shaded bins, from 180 cm to 185 cm, have counts of 195,307 and 156,239 people.</p>\n"+IMG("heights")+"\n\n<p>What proportion of the sample is between 180 cm and 185 cm tall (about 5&prime;11&Prime; to 6&prime;1&Prime;)? Round to four decimal places. [AB0]</p>",
"<p>We can add up the heights of the bins in the range 180 cm to 185 cm and divide by the sample size:</p>\n<p>`(195307 + 156239)/3000000 ~~ 0.1172`</p>\n<p>This fraction is the same as the proportion of the histogram&rsquo;s area that falls in the range 180 to 185 cm.</p>",images=[I_HGT])

write(S,"guided_practice_3.73_three_adults_180_to_185.txt","Guided Practice 3.73, Three adults between 180 and 185 cm",G,
"- Two parts, equally weighted. Note the book gives 0.1157 here (the\n  probability for the population), not Example 3.72's sample proportion,\n  0.1172; the question uses the book's 0.1157. Keys 0.0015 (within\n  0.0001) and 0.6915 (within 0.0005, so the book's 0.692 counts).","number,number",
num(0,"0.1157^3",0.0001,"0.1157^3 &asymp; 0.0015")+num(1,"(1-0.1157)^3",0.0005,"(1 - 0.1157)^3 &asymp; 0.6915"),
"<p>Three US adults are randomly selected. The probability a single adult is between 180 and 185 cm is 0.1157. Round to four decimal places.</p>\n\n<p>Probability that all three are between 180 and 185 cm tall: [AB0]</p>\n\n<p>Probability that none are between 180 and 185 cm: [AB1]</p>",
"<p>(a) `0.1157 xx 0.1157 xx 0.1157 ~~ 0.0015`. (b) `(1 - 0.1157)^3 ~~ 0.6915`.</p>")

write(S,"example_3.74_exactly_180_cm.txt","Example 3.74, Exactly 180 cm?",E,
"- Two parts, equally weighted: the probability (drop-down) and why\n  (multiple choice).","choices,choices",
sel(0,'array("zero","about 0.1172","about 0.5","one")',0)
+ mc(1,["There is no area under the distribution between 180 cm and 180 cm; a person might be close to 180 cm, but not exactly 180 cm.","Nobody in the sample is 180 cm tall.","180 cm is above average height.","Heights are not random."],0),
"<p>For a continuous distribution, probabilities correspond to areas under the distribution.</p>\n\n<p>What is the probability that a randomly selected person is <em>exactly</em> 180 cm, assuming you can measure perfectly? [AB0]</p>\n\n<p>Why?<br/>[AB1]</p>",
"<p>This probability is zero. A person might be close to 180 cm, but not exactly 180 cm tall. This also makes sense with the definition of probability as area; there is no area captured between 180 cm and 180 cm.</p>")

write(S,"guided_practice_3.75_rounded_height_180_cm.txt","Guided Practice 3.75, A height rounded to 180 cm",G,
"- Two parts, equally weighted: whether the probability is positive\n  (drop-down) and why (multiple choice).","choices,choices",
sel(0,'array("Yes, it has positive probability","No, the probability is zero")',0)
+ mc(1,["Anyone between 179.5 cm and 180.5 cm will have a measured height of 180 cm.","Everyone is about 180 cm tall.","Rounding makes heights discrete, so every height has probability 1/180.","Only people who are exactly 180 cm count."],0),
"<p>Suppose a person&rsquo;s height is rounded to the nearest centimeter.</p>\n\n<p>Is there a chance that a random person&rsquo;s measured height will be 180 cm? [AB0]</p>\n\n<p>Why?<br/>[AB1]</p>",
"<p>This has positive probability. Anyone between 179.5 cm and 180.5 cm will have a measured height of 180 cm. This is probably a more realistic scenario to encounter in practice versus Example 3.74.</p>")

setup(S,"Continuous distributions","ch_probability/HTML/3-5-continuous-distributions.html",
 [("Example 3.71","Changing the number of bins"),("Example 3.72","Proportion between 180 and 185 cm"),("Guided Practice 3.73","Three adults between 180 and 185 cm"),
  ("Example 3.74","Exactly 180 cm?"),("Guided Practice 3.75","A height rounded to 180 cm")],
 "Images: fdicHistograms.png (Example 3.71) and usHeightsHist180185.png\n(Example 3.72), both in this folder.", software=False)
print("done")
