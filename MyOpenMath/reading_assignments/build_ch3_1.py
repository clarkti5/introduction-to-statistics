import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oi_reading_lib import *
E, G, R = "Example", "Guided Practice", "Reading Check"
def T(rows, head=None):
    s = '<table style="border-collapse:collapse; margin:0.5em auto;">\n'
    if head: s += "<tr>" + "".join(f'<th style="padding:0.2em 0.6em;">{h}</th>' for h in head) + "</tr>\n"
    for r in rows: s += "<tr>" + "".join(f'<td style="padding:0.2em 0.6em; text-align:center;">{c}</td>' for c in r) + "</tr>\n"
    return s + "</table>"
def IMG(v): return f'<p style="text-align:center;">${v}</p>'
def calc(i, expr, show):
    # calculated answer: accepts the exact fraction/expression or a decimal correctly rounded to 4 places
    return f'$answer[{i}] = "{expr}"\n$abstolerance[{i}] = 0.00005\n$showanswer[{i}] = "{show}"\n'
CALC_NOTE = ("- Probability boxes use the \"calculated\" answer type: students may enter\n"
             "  an exact fraction (e.g. 1/6) or a decimal rounded to four places\n"
             "  (0.1667); accepted within 0.00005.")
FRAC = "Enter each probability as a fraction (such as 1/6) or as a decimal rounded to four decimal places."

I_DIS = ("disjointSets.png","events","Outcomes 1 to 6 from rolling a die. Event A circles 1 and 2; event D circles 2 and 3; event B circles 4 and 6. A and B share no outcomes.")
I_COMP = ("complementOfD.png","complement","The sample space S contains outcomes 1 to 6. Event D contains 2 and 3; its complement D^c contains 1, 4, 5 and 6.")
DIE = "<p>A &ldquo;die&rdquo; is a cube with six faces numbered 1, 2, 3, 4, 5, and 6. Assume the die is fair, so each face is equally likely.</p>"
EVENTS = "<p>Consider rolling one fair die. Let `A = {1, 2}`, `B = {4, 6}`, and `D = {2, 3}`.</p>\n" + IMG("events")
SUITS = ["&clubs;","&diams;","&hearts;","&spades;"]
DECK = ("<p>A regular deck has 52 cards: 13 ranks (2 through 10, jack J, queen Q, king K, and ace A) in each of four suits: clubs &clubs;, diamonds <span style=\"color:#c0392b;\">&diams;</span>, hearts <span style=\"color:#c0392b;\">&hearts;</span>, and spades &spades;. "
        "The jack, queen, and king are called <em>face cards</em>. Assume the deck is thoroughly shuffled, so every card is equally likely to be drawn.</p>")
DICE_T = T([["Probability"]+[f"{k}/36" for k in (1,2,3,4,5,6,5,4,3,2,1)]],["Dice sum"]+[str(s) for s in range(2,13)])
DICE = "<p>When two fair dice are rolled, the sum has this probability distribution:</p>\n" + DICE_T
S = "3.1"

write(S,"example_3.1_chance_of_rolling_1.txt","Example 3.1, The chance of rolling a 1",E,CALC_NOTE+"\n- One part.","calculated",
calc(0,"1/6","1/6 &asymp; 0.1667"),
DIE+f"\n<p>What is the chance of getting 1 when rolling a die? {FRAC}</p>\n\n<p>`P(1)` = [AB0]</p>",
"<p>If the die is fair, then the chance of a 1 is as good as the chance of any other number. Since there are six outcomes, the chance must be 1-in-6 or, equivalently, `1/6`.</p>")

write(S,"example_3.2_chance_of_1_or_2.txt","Example 3.2, The chance of rolling a 1 or 2",E,CALC_NOTE+"\n- One part.","calculated",
calc(0,"1/3","2/6 = 1/3 &asymp; 0.3333"),
DIE+f"\n<p>What is the chance of getting a 1 or 2 in the next roll? {FRAC}</p>\n\n<p>`P(1 text( or ) 2)` = [AB0]</p>",
"<p>1 and 2 constitute two of the six equally likely possible outcomes, so the chance of getting one of these two outcomes must be `2/6 = 1/3`.</p>")

write(S,"example_3.3_chance_of_any_outcome.txt","Example 3.3, The chance of rolling 1, 2, 3, 4, 5, or 6",E,CALC_NOTE+"\n- One part.","calculated",
calc(0,"1","1 (100%)"),
DIE+"\n<p>What is the chance of getting either 1, 2, 3, 4, 5, or 6 on the next roll? Enter it as a probability (a number between 0 and 1).</p>\n\n<p>Probability = [AB0]</p>",
"<p>100%, or a probability of 1. The outcome must be one of these numbers.</p>")

write(S,"example_3.4_chance_of_not_rolling_2.txt","Example 3.4, The chance of not rolling a 2",E,CALC_NOTE+"\n- One part.","calculated",
calc(0,"5/6","5/6 &asymp; 0.8333"),
DIE+f"\n<p>What is the chance of not rolling a 2? {FRAC}</p>\n\n<p>`P(text(not ) 2)` = [AB0]</p>",
"<p>Since the chance of rolling a 2 is `1/6` or `16.bar(6)%`, the chance of not rolling a 2 must be `100% - 16.bar(6)% = 83.bar(3)%` or `5/6`. Alternatively, we could have noticed that not rolling a 2 is the same as getting a 1, 3, 4, 5, or 6, which makes up five of the six equally likely outcomes and has probability `5/6`.</p>")

write(S,"example_3.5_two_ones_with_two_dice.txt","Example 3.5, Rolling two 1s with two dice",E,CALC_NOTE+"\n- One part.","calculated",
calc(0,"1/36","(1/6)(1/6) = 1/36 &asymp; 0.0278"),
DIE+f"\n<p>Consider rolling two dice. If `1/6` of the time the first die is a 1 and `1/6` of those times the second die is a 1, what is the chance of getting two 1s? {FRAC}</p>\n\n<p>Probability = [AB0]</p>",
"<p>If `16.bar(6)%` of the time the first die is a 1 and `1/6` of those times the second die is also a 1, then the chance that both dice are 1 is `(1/6) xx (1/6)` or `1/36`.</p>")

write(S,"guided_practice_3.6_random_processes.txt","Guided Practice 3.6, Random processes and their outcomes",G,
"- One multiple-choice part with five choices (the book's prompt asks\n  students to invent a process; here they recognize a process with its\n  complete list of outcomes, using the book's examples as the right\n  answer and incomplete lists as the wrong ones).","choices",
mc(0,["Whether the stock market goes up or down next week: up, down, or no_change",
      "Rolling a die: 1, 2, 3, 4, or 5",
      "Flipping a coin: heads",
      "Whether someone gets sick in the next month: sick",
      "Whether your roommate cleans her dishes tonight: cleans_dishes"],0),
"<p>Random processes include rolling a die and flipping a coin. For instance, rolling a die is a random process with possible outcomes 1, 2, ..., 6.</p>\n\n<p>Which of the following is a random process listed with <em>all</em> of its possible outcomes?<br/>[AB0]</p>",
"<p>Here are four examples of random processes. (i) Whether someone gets sick in the next month or not is an apparently random process with outcomes sick and not. (ii) We can generate a random process by randomly picking a person and measuring that person&rsquo;s height. The outcome of this process will be a positive number. (iii) Whether the stock market goes up or down next week is a seemingly random process with possible outcomes up, down, and no_change. (iv) Whether your roommate cleans her dishes tonight probably seems like a random process with possible outcomes cleans_dishes and leaves_dishes.</p>\n<p>The other choices leave out possible outcomes (a die can also land on 6; a coin can also land tails; someone may not get sick; your roommate may leave the dishes).</p>")

write(S,"guided_practice_3.7_rolling_1_4_or_5.txt","Guided Practice 3.7, Rolling a 1, 4, or 5",G,
"- Two parts, equally weighted: why the outcomes are disjoint (multiple\n  choice) and the probability (calculated).\n"+CALC_NOTE,"choices,calculated",
mc(0,["At most one of these outcomes can come up on a single roll.","Each outcome has probability 1/6.","The outcomes are odd numbers.","The outcomes are independent of each other."],0)
+ calc(1,"1/2","1/6 + 1/6 + 1/6 = 3/6 = 1/2"),
DIE+"\n<p>Two outcomes are called <em>disjoint</em> (or mutually exclusive) if they cannot both happen. We are interested in the probability of rolling a 1, 4, or 5.</p>\n\n<p>Why are the outcomes 1, 4, and 5 disjoint?<br/>[AB0]</p>\n\n<p>Use the Addition Rule for disjoint outcomes to find `P(1 text( or ) 4 text( or ) 5)`. "+FRAC+" [AB1]</p>",
"<p>(a) The random process is a die roll, and at most one of these outcomes can come up. This means they are disjoint outcomes.</p>\n<p>(b) `P(1 text( or ) 4 text( or ) 5) = P(1) + P(4) + P(5) = 1/6 + 1/6 + 1/6 = 3/6 = 1/2`</p>")

write(S,"guided_practice_3.8_loan_homeownership_addition_rule.txt","Guided Practice 3.8, Homeownership and the Addition Rule",G,
"- Four parts, equally weighted: disjoint or not (drop-down), and three\n  proportions to four decimal places (within 0.0001; the last within\n  0.0002 so the book's 0.479 + 0.135 = 0.614 is also accepted).","choices,number,number,number",
sel(0,'array("Yes, each loan is in only one level of homeownership","No, a loan can be in more than one level")',0)
+ num(1,0.4789,0.0001,"4789/10000 = 0.4789") + num(2,0.1353,0.0001,"1353/10000 = 0.1353") + num(3,0.6142,0.0002,"0.4789 + 0.1353 = 0.6142"),
"<p>In the <code>loans</code> data set from Chapter 2, the <code>homeownership</code> variable describes whether the borrower rents, has a mortgage, or owns her property. Of the 10,000 borrowers, 3858 rented, 4789 had a mortgage, and 1353 owned their home. Round to four decimal places.</p>"+"""

<p>Are the outcomes rent, mortgage, and own disjoint? [AB0]</p>

<p>Proportion of loans with value mortgage: [AB1]</p>

<p>Proportion of loans with value own: [AB2]</p>

<p>Use the Addition Rule for disjoint outcomes: probability a randomly selected loan is for someone who has a mortgage or owns her home: [AB3]</p>""",
"<p>(a) Yes. Each loan is categorized in only one level of homeownership. (b) Mortgage: `4789/10000 = 0.4789`. Own: `1353/10000 = 0.1353`. (c) `P(text(mortgage or own)) = P(text(mortgage)) + P(text(own)) = 0.4789 + 0.1353 = 0.6142`. (The book rounds to 0.479 + 0.135 = 0.614.)</p>")

write(S,"guided_practice_3.9_verify_P_A_and_P_B.txt","Guided Practice 3.9, Verifying P(A) and P(B) with the Addition Rule",G,
"- Two parts, equally weighted (calculated).\n"+CALC_NOTE,"calculated,calculated",
calc(0,"1/3","1/6 + 1/6 = 2/6 = 1/3")+calc(1,"1/3","1/6 + 1/6 = 2/6 = 1/3"),
EVENTS+f"\n<p>Use the Addition Rule for disjoint outcomes. {FRAC}</p>\n\n<p>`P(A) = P(1 text( or ) 2)` = [AB0]</p>\n\n<p>`P(B) = P(4 text( or ) 6)` = [AB1]</p>",
"<p>(a) `P(A) = P(1 text( or ) 2) = P(1) + P(2) = 1/6 + 1/6 = 2/6 = 1/3`. (b) Similarly, `P(B) = 1/6 + 1/6 = 1/3`.</p>",images=[I_DIS])

YN = 'array("Yes, they are disjoint","No, they are not disjoint")'
write(S,"guided_practice_3.10_events_B_D_and_A_D.txt","Guided Practice 3.10, Which events are disjoint?",G,
"- Three parts, equally weighted: the outcomes in D (multiple choice) and\n  whether B and D, and A and D, are disjoint (drop-downs).","choices,choices,choices",
mc(0,["{2, 3}","{1, 2}","{4, 6}","{2, 3, 4}"],0)+sel(1,YN,0)+sel(2,YN,1),
EVENTS+"\n\n<p>What outcomes are represented by event `D`?<br/>[AB0]</p>\n\n<p>Are events `B` and `D` disjoint? [AB1]</p>\n\n<p>Are events `A` and `D` disjoint? [AB2]</p>",
"<p>(a) Outcomes 2 and 3. (b) Yes, events `B` and `D` are disjoint because they share no outcomes. (c) The events `A` and `D` share an outcome in common, 2, and so are not disjoint.</p>",images=[I_DIS])

write(S,"guided_practice_3.11_P_B_or_D.txt","Guided Practice 3.11, The probability of B or D",G,"- One part (calculated).\n"+CALC_NOTE,"calculated",
calc(0,"2/3","1/3 + 1/3 = 2/3 &asymp; 0.6667"),
EVENTS+f"\n<p>Events `B` and `D` are disjoint. Compute the probability that event `B` or event `D` occurs. {FRAC}</p>\n\n<p>`P(B text( or ) D)` = [AB0]</p>",
"<p>Since `B` and `D` are disjoint events, use the Addition Rule: `P(B text( or ) D) = P(B) + P(D) = 1/3 + 1/3 = 2/3`.</p>",images=[I_DIS])

write(S,"guided_practice_3.12_diamond_or_face_card.txt","Guided Practice 3.12, Drawing a diamond; drawing a face card",G,
"- Two parts, equally weighted (calculated; the book shows 0.250 and\n  0.231).\n"+CALC_NOTE,"calculated,calculated",
calc(0,"13/52","13/52 = 1/4 = 0.25")+calc(1,"12/52","12/52 = 3/13 &asymp; 0.2308"),
DECK+f"\n<p>{FRAC}</p>\n\n<p>Probability that a randomly selected card is a diamond: [AB0]</p>\n\n<p>Probability that a randomly selected card is a face card: [AB1]</p>",
"<p>(a) There are 52 cards and 13 diamonds. If the cards are thoroughly shuffled, each card has an equal chance of being drawn, so the probability that a randomly selected card is a diamond is `P(diamondsuit) = 13/52 = 0.25`. (b) Likewise, there are 12 face cards, so `P(text(face card)) = 12/52 = 3/13 ~~ 0.2308`.</p>")

write(S,"guided_practice_3.13_general_addition_rule_disjoint.txt","Guided Practice 3.13, The General Addition Rule for disjoint events",G,
"- Two parts, equally weighted, both multiple choice.","choices,choices",
mc(0,["Disjoint events can never occur at the same time, so the probability that both occur is 0.","Disjoint events always have probability 0.","Disjoint events are independent, so P(A and B) = P(A)P(B) = 0.","Disjoint events cover the whole sample space."],0)
+ mc(1,["P(A or B) = P(A) + P(B), the Addition Rule for disjoint events","P(A or B) = P(A) + P(B) + 1","P(A or B) = P(A) × P(B)","P(A or B) = 0"],0),
"<p>The <em>General Addition Rule</em> says that for any two events `A` and `B`,</p>\n<p style=\"text-align:center;\">`P(A text( or ) B) = P(A) + P(B) - P(A text( and ) B)`</p>\n\n<p>If `A` and `B` are disjoint, why does `P(A text( and ) B) = 0`?<br/>[AB0]</p>\n\n<p>So, if `A` and `B` are disjoint, the General Addition Rule simplifies to:<br/>[AB1]</p>",
"<p>(a) If `A` and `B` are disjoint, `A` and `B` can never occur simultaneously. (b) If `A` and `B` are disjoint, then the last `P(A text( and ) B)` term in the General Addition Rule formula is 0 (see part (a)) and we are left with the Addition Rule for disjoint events, `P(A text( or ) B) = P(A) + P(B)`.</p>")

# Venn for loans (counts), drawn with showasciisvg as in Exercises 3.7-3.8
VENN = """$venn = 'initPicture(0,100,0,62);'
$venn .= 'rect([2,2],[98,60]);circle([39,29],22);circle([61,29],22);'
$venn .= 'text([30,56],"Mortgage");text([70,56],"Joint application");'
$venn .= 'text([28,29],"3839");text([50,29],"950");text([72,29],"545");'
$venn .= 'text([80,6],"Neither: 4666");'
$venn = showasciisvg($venn,420,260,"Venn diagram with overlapping circles Mortgage and Joint application. Mortgage only: 3839. Both: 950. Joint only: 545. Neither: 4666.")
"""
LOANV = "<p>In the <code>loans</code> data set describing 10,000 loans, 1495 loans were from joint applications (e.g. a couple applied together), 4789 applicants had a mortgage, and 950 had both of these characteristics.</p>"
write(S,"guided_practice_3.14_loans_venn_diagram.txt","Guided Practice 3.14, A Venn diagram for the loans data",G,
"- Four parts, equally weighted: the count in each region of the Venn\n  diagram (exact). The book asks students to draw the diagram; as in\n  Exercises 3.7 and 3.8, the Question Text gives the regions to fill in\n  and the Detailed Solution draws the diagram with showasciisvg.","number,number,number,number",
exact(0,3839)+exact(1,950)+exact(2,545)+exact(3,4666)+VENN,
LOANV+"""
<p>Fill in the count for each region of a Venn diagram with one circle for <em>mortgage</em> and one for <em>joint application</em>.</p>

<p>Mortgage only (not joint): [AB0]</p>
<p>Both mortgage and joint: [AB1]</p>
<p>Joint only (no mortgage): [AB2]</p>
<p>Neither: [AB3]</p>""",
"<p>The 950 loans with both characteristics go in the intersection. The rest of the mortgage circle is `4789 - 950 = 3839`, and the rest of the joint circle is `1495 - 950 = 545`. The loans outside both circles number `10000 - 3839 - 950 - 545 = 4666`.</p>\n<p style=\"text-align:center;\">$venn</p>\n<p>Notice that the number of loans represented in the left circle corresponds to `3839 + 950 = 4789`, and the number represented in the right circle is `950 + 545 = 1495`.</p>")

write(S,"guided_practice_3.15_loans_venn_probabilities.txt","Guided Practice 3.15, Probabilities from the loans Venn diagram",G,
"- Two parts, equally weighted, four decimal places within 0.0001 (the\n  book gives 0.095 and 0.534, its second answer off by 0.001 from\n  rounding; the key is 0.0950 and 0.5334).","number,number",
num(0,0.0950,0.0001,"950/10000 = 0.0950")+num(1,0.5334,0.0001,"(3839 + 950 + 545)/10000 = 0.5334")+VENN,
LOANV+"\n<p>The Venn diagram regions are: mortgage only 3839, both 950, joint only 545, and neither 4666. Round to four decimal places.</p>\n\n<p>Probability a randomly drawn loan is from a joint application where the couple had a mortgage: [AB0]</p>\n\n<p>Probability the loan had either of these attributes (mortgage or joint application): [AB1]</p>",
"<p style=\"text-align:center;\">$venn</p>\n<p>(a) The solution is represented by the intersection of the two circles: `950/10000 = 0.0950`. (b) This is the sum of the three disjoint regions in the circles: `(3839 + 950 + 545)/10000 = 0.5334`. (Equivalently, by the General Addition Rule, `0.4789 + 0.1495 - 0.0950 = 0.5334`.)</p>")

INC = T([["(a)","0.18","0.39","0.33","0.16"],["(b)","0.38","-0.27","0.52","0.37"],["(c)","0.28","0.27","0.29","0.16"]],["Income Range","$0&ndash;25k","$25k&ndash;50k","$50k&ndash;100k","$100k+"])
WR = 'array("The probabilities do not sum to 1.","One of the probabilities is negative.","Nothing is wrong with it.","The outcomes are not disjoint.")'
write(S,"guided_practice_3.16_valid_probability_distribution.txt","Guided Practice 3.16, Which income distribution is valid?",G,
"- Three parts, equally weighted: which distribution is correct, and what\n  is wrong with each of the other two (drop-downs; the same four\n  choices, not shuffled).","choices,choices,choices",
sel(0,'array("(a)","(b)","(c)")',2)+sel(1,WR,0)+sel(2,WR,1),
"<p>A probability distribution is a list of the possible outcomes with corresponding probabilities that satisfies three rules: the outcomes listed must be disjoint, each probability must be between 0 and 1, and the probabilities must total 1. The table suggests three distributions for household income in the United States. Only one is correct.</p>\n"+INC+"""

<p>Which one must be correct? [AB0]</p>

<p>What is wrong with (a)? [AB1]</p>

<p>What is wrong with (b)? [AB2]</p>""",
"<p>The probabilities of (a) do not sum to 1 (they sum to 1.06). The second probability in (b) is negative. This leaves (c), which sure enough satisfies the requirements of a distribution. One of the three was said to be the actual distribution of US household incomes, so it must be (c).</p>")

write(S,"guided_practice_3.17_complement_of_D.txt","Guided Practice 3.17, The complement of D",G,
"- Two parts, equally weighted (calculated).\n"+CALC_NOTE,"calculated,calculated",
calc(0,"2/3","4/6 = 2/3 &asymp; 0.6667")+calc(1,"1","1/3 + 2/3 = 1"),
"<p>Rolling a die produces a value in the set {1, 2, 3, 4, 5, 6}, called the <em>sample space</em> `S`. Let `D = {2, 3}` be the event that the roll is 2 or 3. Its <em>complement</em> `D^c = {1, 4, 5, 6}` is all outcomes in `S` that are not in `D`.</p>\n"+IMG("complement")+f"\n<p>{FRAC}</p>\n\n<p>`P(D^c) = P(text(rolling a 1, 4, 5, or 6))` = [AB0]</p>\n\n<p>`P(D) + P(D^c)` = [AB1]</p>",
"<p>(a) The outcomes are disjoint and each has probability `1/6`, so the total probability is `4/6 = 2/3`. (b) We can also see that `P(D) = 1/6 + 1/6 = 1/3`. Since `D` and `D^c` are disjoint, `P(D) + P(D^c) = 1`.</p>",images=[I_COMP])

write(S,"guided_practice_3.18_complements_of_A_and_B.txt","Guided Practice 3.18, The complements of A and B",G,
"- Five parts, equally weighted: A^c and B^c (multiple choice), P(A^c)\n  and P(B^c), and P(A) + P(A^c) (calculated).\n"+CALC_NOTE,"choices,choices,calculated,calculated,calculated",
mc(0,["{3, 4, 5, 6}","{1, 2}","{4, 6}","{1, 2, 3, 5}"],0,shuffle=False)+mc(1,["{3, 4, 5, 6}","{1, 2}","{4, 6}","{1, 2, 3, 5}"],3,shuffle=False)
+ calc(2,"2/3","4/6 = 2/3")+calc(3,"2/3","4/6 = 2/3")+calc(4,"1","1/3 + 2/3 = 1"),
EVENTS+f"\n\n<p>`A^c` = [AB0]</p>\n<p>`B^c` = [AB1]</p>\n\n<p>{FRAC}</p>\n<p>`P(A^c)` = [AB2] &nbsp; `P(B^c)` = [AB3]</p>\n\n<p>`P(A) + P(A^c)` = [AB4]</p>",
"<p>(a) `A^c = {3, 4, 5, 6}` and `B^c = {1, 2, 3, 5}`. (b) Noting that each outcome is disjoint, add the individual outcome probabilities to get `P(A^c) = 2/3` and `P(B^c) = 2/3`. (c) `A` and `A^c` are disjoint, and the same is true of `B` and `B^c`. Therefore, `P(A) + P(A^c) = 1` and `P(B) + P(B^c) = 1`.</p>",images=[I_DIS])

write(S,"guided_practice_3.19_sum_less_than_12.txt","Guided Practice 3.19, The sum of two dice is less than 12",G,
"- Three parts, equally weighted: what A^c is (multiple choice), P(A^c)\n  and P(A) (calculated).\n"+CALC_NOTE,"choices,calculated,calculated",
mc(0,["The total is equal to 12.","The total is more than 12.","The total is less than 12.","The total is 2."],0)
+ calc(1,"1/36","1/36 &asymp; 0.0278")+calc(2,"35/36","1 - 1/36 = 35/36 &asymp; 0.9722"),
DICE+"\n<p>Let `A` represent the event where we roll two dice and their total is less than 12.</p>\n\n<p>What does the event `A^c` represent?<br/>[AB0]</p>\n\n<p>"+FRAC+"</p>\n<p>`P(A^c)` = [AB1]</p>\n<p>`P(A)` = [AB2]</p>",
"<p>(a) The complement of `A`: when the total is equal to 12. (b) `P(A^c) = 1/36`. (c) Use the probability of the complement from part (b) and the equation for the complement: `P(text(less than 12)) = 1 - P(12) = 1 - 1/36 = 35/36`.</p>")

write(S,"guided_practice_3.20_dice_probabilities_via_complements.txt","Guided Practice 3.20, Two-dice probabilities using complements",G,
"- Three parts, equally weighted (calculated).\n"+CALC_NOTE,"calculated,calculated,calculated",
calc(0,"31/36","1 - 5/36 = 31/36 &asymp; 0.8611")+calc(1,"11/12","1 - 3/36 = 33/36 = 11/12 &asymp; 0.9167")+calc(2,"11/12","1 - 3/36 = 11/12 &asymp; 0.9167"),
DICE+f"\n<p>Find the following probabilities for rolling two dice. {FRAC}</p>\n\n<p>The sum of the dice is not 6: [AB0]</p>\n\n<p>The sum is at least 4, that is, `B = {4, 5, ..., 12}`: [AB1]</p>\n\n<p>The sum is no more than 10, that is, `D = {2, 3, ..., 10}`: [AB2]</p>",
"<p>(a) First find `P(6) = 5/36`, then use the complement: `P(text(not ) 6) = 1 - P(6) = 31/36`.</p>\n<p>(b) First find the complement, which requires much less effort: `P(2 text( or ) 3) = 1/36 + 2/36 = 1/12`. Then calculate `P(B) = 1 - P(B^c) = 1 - 1/12 = 11/12`.</p>\n<p>(c) As before, finding the complement is the clever way to determine `P(D)`. First find `P(D^c) = P(11 text( or ) 12) = 2/36 + 1/36 = 1/12`. Then calculate `P(D) = 1 - P(D^c) = 11/12`.</p>")

write(S,"example_3.21_three_dice_all_ones.txt","Example 3.21, Three dice: all 1s",E,"- One part (calculated).\n"+CALC_NOTE,"calculated",
calc(0,"1/216","(1/6)(1/6)(1/6) = 1/216 &asymp; 0.0046"),
"<p>A white die and a red die are rolled; the two rolls are independent, and the chance both are 1 is `1/36`. Now suppose there is also a blue die, independent of the other two.</p>\n\n<p>What is the probability of rolling the three dice and getting all 1s? "+FRAC+" [AB0]</p>",
"<p>The same logic applies from Example 3.5. If `1/36` of the time the white and red dice are both 1, then `1/6` of those times the blue die will also be 1, so multiply:</p>\n<p>`P(text(white = 1 and red = 1 and blue = 1)) = P(text(white = 1)) xx P(text(red = 1)) xx P(text(blue = 1)) = (1/6) xx (1/6) xx (1/6) = 1/216`</p>")

HAND = "<p>About 9% of people are left-handed. Assume the proportion of people who are ambidextrous is nearly 0, so 91% are right-handed. People selected at random from the U.S. population can be treated as independent.</p>"
write(S,"guided_practice_3.22_two_people_handedness.txt","Guided Practice 3.22, Handedness of two people",G,
"- Two parts, equally weighted (calculated; exact decimals).\n"+CALC_NOTE,"calculated,calculated",
calc(0,"0.09^2","0.09 &times; 0.09 = 0.0081")+calc(1,"0.91^2","0.91 &times; 0.91 = 0.8281"),
HAND+"\n<p>Suppose 2 people are selected at random. Round to four decimal places.</p>\n\n<p>Probability that both are left-handed: [AB0]</p>\n\n<p>Probability that both are right-handed: [AB1]</p>",
"<p>(a) The probability the first person is left-handed is 0.09, which is the same for the second person. We apply the Multiplication Rule for independent processes: `0.09 xx 0.09 = 0.0081`.</p>\n<p>(b) It is reasonable to assume the proportion of people who are ambidextrous is nearly 0, which results in `P(text(right-handed)) = 1 - 0.09 = 0.91`. Using the same reasoning as in part (a), the probability that both will be right-handed is `0.91 xx 0.91 = 0.8281`.</p>")

write(S,"guided_practice_3.23_five_people_handedness.txt","Guided Practice 3.23, Handedness of five people",G,
"- Three parts, equally weighted (calculated). The second answer,\n  0.0000059, rounds to 0.0000 at four decimal places, which is accepted\n  (your default), as is the exact expression 0.09^5.\n"+CALC_NOTE,"calculated,calculated,calculated",
calc(0,"0.91^5","0.91^5 &asymp; 0.6240")+calc(1,"0.09^5","0.09^5 &asymp; 0.0000 (0.0000059)")+calc(2,"1-0.91^5","1 - 0.6240 = 0.3760"),
HAND+"\n<p>Suppose 5 people are selected at random. Round to four decimal places (a probability may round to 0.0000).</p>\n\n<p>Probability that all are right-handed: [AB0]</p>\n\n<p>Probability that all are left-handed: [AB1]</p>\n\n<p>Probability that not all of the people are right-handed: [AB2]</p>",
"<p>(a) Since the people are independent, we apply the Multiplication Rule for independent processes: `P(text(all five RH)) = 0.91 xx 0.91 xx 0.91 xx 0.91 xx 0.91 ~~ 0.6240`.</p>\n<p>(b) Using the same reasoning, `0.09^5 ~~ 0.0000059`, which rounds to 0.0000.</p>\n<p>(c) Use the complement: `P(text(not all RH)) = 1 - P(text(all RH)) = 1 - 0.6240 = 0.3760`.</p>")

write(S,"guided_practice_3.24_sex_and_handedness.txt","Guided Practice 3.24, Sex and handedness of three people",G,
"- Four parts, equally weighted (calculated; key 0.4550, 0.2070, 0.0450,\n  0.0093 as in the book).\n"+CALC_NOTE,"calculated,calculated,calculated,calculated",
calc(0,"0.5*0.91","0.50 &times; 0.91 = 0.4550")+calc(1,"(0.5*0.91)^2","0.455^2 &asymp; 0.2070")+calc(2,"0.5*0.09","0.50 &times; 0.09 = 0.0450")+calc(3,"(0.5*0.91)^2*0.5*0.09","0.2070 &times; 0.0450 &asymp; 0.0093"),
HAND+"\n<p>Suppose half of people are male and half female, and that handedness and sex are independent: knowing someone&rsquo;s sex provides no useful information about their handedness. For example, `P(text(right-handed and female)) = 0.91 xx 0.50 = 0.455`. Three people are selected at random. Round to four decimal places.</p>\n\n<p>Probability that the first person is male and right-handed: [AB0]</p>\n\n<p>Probability that the first two people are male and right-handed: [AB1]</p>\n\n<p>Probability that the third person is female and left-handed: [AB2]</p>\n\n<p>Probability that the first two people are male and right-handed and the third person is female and left-handed: [AB3]</p>",
"<p>(a) `P(text(male and right-handed)) = 0.50 xx 0.91 = 0.455`. (b) The first two people are independent: `0.455 xx 0.455 ~~ 0.2070`. (c) `0.50 xx 0.09 = 0.045`. (d) `0.2070 xx 0.045 ~~ 0.0093`.</p>")

write(S,"example_3.25_heart_and_ace_independent.txt","Example 3.25, Are a heart and an ace independent?",E,
"- Four parts, equally weighted: three probabilities (calculated) and the\n  conclusion (drop-down).\n"+CALC_NOTE,"calculated,calculated,calculated,choices",
calc(0,"1/4","13/52 = 1/4")+calc(1,"1/13","4/52 = 1/13 &asymp; 0.0769")+calc(2,"1/52","1/52 &asymp; 0.0192")
+ sel(3,'array("Yes, they are independent, since P(heart) &times; P(ace) = P(heart and ace)","No, they are not independent, since P(heart) &times; P(ace) &ne; P(heart and ace)")',0),
DECK+"\n<p>Two events `A` and `B` are <em>independent</em> if `P(A text( and ) B) = P(A) xx P(B)`. If we shuffle up a deck of cards and draw one, is the event that the card is a heart independent of the event that the card is an ace? "+FRAC+"</p>\n\n<p>`P(text(heart))` = [AB0]</p>\n<p>`P(text(ace))` = [AB1]</p>\n<p>`P(text(ace of hearts))` = [AB2]</p>\n\n<p>Are the events independent? [AB3]</p>",
"<p>The probability the card is a heart is `1/4` and the probability that it is an ace is `1/13`. The probability the card is the ace of hearts is `1/52`. We check whether `P(A text( and ) B) = P(A) xx P(B)` is satisfied:</p>\n<p>`P(text(heart)) xx P(text(ace)) = 1/4 xx 1/13 = 1/52 = P(text(heart and ace))`</p>\n<p>Because the equation holds, the event that the card is a heart and the event that the card is an ace are independent events.</p>")

items = [("Example 3.1","P(rolling a 1)"),("Example 3.2","P(1 or 2)"),("Example 3.3","P(1, 2, ..., or 6)"),("Example 3.4","P(not 2)"),("Example 3.5","Two dice: two 1s"),
 ("Guided Practice 3.6","Random processes and outcomes"),("Guided Practice 3.7","Disjoint outcomes: 1, 4, or 5"),("Guided Practice 3.8","Homeownership: Addition Rule"),
 ("Guided Practice 3.9","Verify P(A), P(B)"),("Guided Practice 3.10","Which events are disjoint?"),("Guided Practice 3.11","P(B or D)"),("Guided Practice 3.12","Diamond; face card"),
 ("Guided Practice 3.13","General Addition Rule, disjoint case"),("Guided Practice 3.14","Loans Venn diagram (fill-in)"),("Guided Practice 3.15","Probabilities from the Venn diagram"),
 ("Guided Practice 3.16","Which distribution is valid?"),("Guided Practice 3.17","Complement of D"),("Guided Practice 3.18","Complements of A and B"),
 ("Guided Practice 3.19","Two dice: sum less than 12"),("Guided Practice 3.20","Two dice: complements"),("Example 3.21","Three dice: all 1s"),
 ("Guided Practice 3.22","Handedness of two people"),("Guided Practice 3.23","Handedness of five people"),("Guided Practice 3.24","Sex and handedness"),
 ("Example 3.25","Heart and ace: independent?")]
setup(S,"Defining probability","ch_probability/HTML/3-1-defining-probability.html",items,
"""This is a heavy section (25 items), so here is a suggested CORE assignment
of 14 items; the other 11 work as extra reading/practice.

  CORE:  Example 3.2, Example 3.4, Example 3.5, GP 3.7, GP 3.10,
         GP 3.12, GP 3.14, GP 3.15, GP 3.16, GP 3.18, GP 3.20,
         GP 3.22, GP 3.23, Example 3.25
  EXTRA: Example 3.1, Example 3.3, GP 3.6, GP 3.8, GP 3.9, GP 3.11,
         GP 3.13, GP 3.17, GP 3.19, Example 3.21, GP 3.24

Fractions: probability boxes use the "calculated" answer type, so
students may enter an exact fraction (1/6) or a decimal rounded to four
places (0.1667). Images: disjointSets.png (GP 3.9, 3.10, 3.11, 3.18) and
complementOfD.png (GP 3.17).""", software=False)
print("done")
