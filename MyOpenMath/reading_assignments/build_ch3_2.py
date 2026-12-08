import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oi_reading_lib import *
from oi_tree import tree_parts
E, G = "Example", "Guided Practice"
def T(rows, head=None):
    s = '<table style="border-collapse:collapse; margin:0.5em auto;">\n'
    if head: s += "<tr>" + "".join(f'<th style="padding:0.2em 0.7em;">{h}</th>' for h in head) + "</tr>\n"
    for r in rows: s += "<tr>" + "".join(f'<td style="padding:0.2em 0.7em; text-align:center;">{c}</td>' for c in r) + "</tr>\n"
    return s + "</table>"
def calc(i, expr, show):
    return f'$answer[{i}] = "{expr}"\n$abstolerance[{i}] = 0.00005\n$showanswer[{i}] = "{show}"\n'
CALC_NOTE = "- \"Calculated\" boxes accept an exact fraction or a decimal rounded to four\n  places (within 0.00005)."
S = "3.2"

ML_INTRO = ("<p>The <code>photo_classify</code> data set has 1822 photos from a photo sharing website. Each photo gets two classifications: <code>mach_learn</code> is a machine learning (ML) system&rsquo;s prediction "
            "(<code>pred_fashion</code> or <code>pred_not</code>), and <code>truth</code> is whether the photo is actually about fashion (<code>fashion</code> or <code>not</code>).</p>")
ML_COUNTS = T([["mach_learn: pred_fashion","197","22","219"],["mach_learn: pred_not","112","1491","1603"],["Total","309","1513","1822"]],["","truth: fashion","truth: not","Total"])
ML_PROBS = T([["mach_learn: pred_fashion","0.1081","0.0121","0.1202"],["mach_learn: pred_not","0.0615","0.8183","0.8798"],["Total","0.1696","0.8304","1.00"]],["","truth: fashion","truth: not","Total"])
ML_JOINT = T([["mach_learn is pred_fashion and truth is fashion","0.1081"],["mach_learn is pred_fashion and truth is not","0.0121"],["mach_learn is pred_not and truth is fashion","0.0615"],["mach_learn is pred_not and truth is not","0.8183"],["Total","1.0000"]],["Joint outcome","Probability"])
SP_INTRO = ("<p>The <code>smallpox</code> data set has 6,224 individuals exposed to smallpox in Boston in 1721. Doctors at the time believed that inoculation, which involves exposing a person to the disease in a controlled form, could reduce the likelihood of death. "
            "Each person has two variables: <code>inoculated</code> (yes or no) and <code>result</code> (lived or died).</p>")
SP_COUNTS = T([["lived","238","5136","5374"],["died","6","844","850"],["Total","244","5980","6224"]],["result","inoculated: yes","inoculated: no","Total"])
SP_PROBS = T([["lived","0.0382","0.8252","0.8634"],["died","0.0010","0.1356","0.1366"],["Total","0.0392","0.9608","1.0000"]],["result","inoculated: yes","inoculated: no","Total"])

write(S,"example_3.26_ml_correct_given_fashion.txt","Example 3.26, Photo classifier: correct, given the photo is about fashion",E,
"- Two parts, equally weighted: the number of fashion photos (exact) and\n  the probability (calculated; key 197/309 = 0.6375, book 0.638).\n"+CALC_NOTE,"number,calculated",
exact(0,309)+calc(1,"197/309","197/309 &asymp; 0.6375"),
ML_INTRO+ML_COUNTS+"\n<p>If a photo is actually about fashion, what is the chance the ML classifier correctly identified the photo as being about fashion? Enter a fraction or a decimal rounded to four places.</p>\n\n<p>How many photos are actually about fashion? [AB0]</p>\n\n<p>`P(text(mach_learn is pred_fashion given truth is fashion))` = [AB1]</p>",
"<p>We can estimate this probability using the data. Of the 309 fashion photos, the ML algorithm correctly classified 197 of the photos:</p>\n<p>`P(text(mach_learn is pred_fashion given truth is fashion)) = 197/309 ~~ 0.6375`</p>")

write(S,"example_3.27_fashion_given_predicted_not.txt","Example 3.27, Photo classifier: about fashion, given predicted not",E,
"- Two parts, equally weighted: the number of photos predicted not about\n  fashion (exact) and the probability (calculated; key 112/1603 =\n  0.0699, book 0.070).\n"+CALC_NOTE,"number,calculated",
exact(0,1603)+calc(1,"112/1603","112/1603 &asymp; 0.0699"),
ML_INTRO+ML_COUNTS+"\n<p>We sample a photo from the data set and learn the ML algorithm predicted this photo was not about fashion. What is the probability that it was incorrect and the photo is about fashion? Enter a fraction or a decimal rounded to four places.</p>\n\n<p>How many photos did the ML algorithm predict were not about fashion? [AB0]</p>\n\n<p>`P(text(truth is fashion given mach_learn is pred_not))` = [AB1]</p>",
"<p>If the ML classifier suggests a photo is not about fashion, then it comes from the second row in the data set. Of these 1603 photos, 112 were actually about fashion:</p>\n<p>`P(text(truth is fashion given mach_learn is pred_not)) = 112/1603 ~~ 0.0699`</p>")

write(S,"guided_practice_3.28_verify_joint_distribution.txt","Guided Practice 3.28, Is this a probability distribution?",G,
"- Two parts, equally weighted: the sum of the probabilities (within\n  0.0001) and whether all three rules hold (drop-down).","number,choices",
num(0,1,0.0001,"0.1081 + 0.0121 + 0.0615 + 0.8183 = 1.0000")
+ sel(1,'array("Yes: the outcomes are disjoint, no probability is negative, and they sum to 1","No: the outcomes are not disjoint","No: the probabilities do not sum to 1")',0),
ML_INTRO+"<p>Dividing each count by 1822 gives the joint probability distribution:</p>\n"+ML_JOINT+"\n<p>A probability distribution must have disjoint outcomes, non-negative probabilities, and probabilities that sum to 1.</p>\n\n<p>Sum of the probabilities: [AB0]</p>\n\n<p>Is this a probability distribution? [AB1]</p>",
"<p>Each of the four outcome combinations are disjoint, all probabilities are indeed non-negative, and the sum of the probabilities is `0.1081 + 0.0121 + 0.0615 + 0.8183 = 1.00`.</p>")

write(S,"guided_practice_3.29_notation_correct_given_fashion.txt","Guided Practice 3.29, Conditional probability notation",G,
"- Two parts, equally weighted: the notation (multiple choice) and the\n  probability from the probability table (within 0.0001, so 0.6374 from\n  the table and 0.6375 from the counts both count).","choices,number",
mc(0,["P(mach_learn is pred_fashion | truth is fashion)","P(truth is fashion | mach_learn is pred_fashion)","P(mach_learn is pred_fashion and truth is fashion)","P(mach_learn is pred_fashion)"],0)
+ num(1,0.6374,0.0001,"0.1081/0.1696 &asymp; 0.6374"),
ML_INTRO+ML_PROBS+"\n<p>The conditional probability of `A` given `B` is `P(A|B) = (P(A text( and ) B))/(P(B))`.</p>\n\n<p>Write in conditional probability notation: &ldquo;The probability that the ML prediction was correct, if the photo was about fashion.&rdquo; (Here the condition is the photo&rsquo;s truth status.)<br/>[AB0]</p>\n\n<p>Use the table to find this probability (four decimal places): [AB1]</p>",
"<p>(a) If the photo is about fashion and the ML algorithm prediction was correct, then the ML algorithm has a value of pred_fashion: `P(text(mach_learn is pred_fashion) | text(truth is fashion))`.</p>\n<p>(b) We first find `P(text(mach_learn is pred_fashion and truth is fashion)) = 0.1081` and `P(text(truth is fashion)) = 0.1696`. Then the ratio represents the conditional probability: `0.1081/0.1696 ~~ 0.6374`.</p>")

write(S,"guided_practice_3.30_incorrect_given_fashion.txt","Guided Practice 3.30, Incorrect, given the photo is about fashion",G,
"- Three parts, equally weighted: the probability (within 0.0001), the\n  sum (within 0.0001), and why it is 1 (multiple choice).","number,number,choices",
num(0,0.3626,0.0001,"0.0615/0.1696 &asymp; 0.3626")+num(1,1,0.0001,"0.6374 + 0.3626 = 1")
+ mc(2,["Given the photo is about fashion, the ML algorithm must have predicted either fashion or not, so the two conditional probabilities are complements.","The two events are independent.","All probabilities in the table sum to 1.","The ML algorithm is always correct."],0),
ML_INTRO+ML_PROBS+"\n<p>In Guided Practice 3.29 you found `P(text(mach_learn is pred_fashion) | text(truth is fashion)) ~~ 0.6374`. Round to four decimal places.</p>\n\n<p>Probability that the algorithm is incorrect if it is known the photo is about fashion, `P(text(mach_learn is pred_not) | text(truth is fashion))`: [AB0]</p>\n\n<p>`P(text(pred_fashion) | text(fashion)) + P(text(pred_not) | text(fashion))` = [AB1]</p>\n\n<p>Why is this sum 1?<br/>[AB2]</p>",
"<p>(a) `(P(text(mach_learn is pred_not and truth is fashion)))/(P(text(truth is fashion))) = 0.0615/0.1696 ~~ 0.3626`. (b) The total equals 1. (c) Under the condition the photo is about fashion, the ML algorithm must have either predicted it was about fashion or predicted it was not about fashion. The complement still works for conditional probabilities, provided the probabilities are conditioned on the same information.</p>")

write(S,"guided_practice_3.31_died_given_not_inoculated.txt","Guided Practice 3.31, Smallpox: died, given not inoculated",G,
"- Two parts, equally weighted: the notation (multiple choice) and the\n  probability (within 0.0001; 0.1356/0.9608 and 844/5980 both give\n  0.1411).","choices,number",
mc(0,["P(result = died | inoculated = no)","P(inoculated = no | result = died)","P(result = died and inoculated = no)","P(result = died)"],0)+num(1,0.1411,0.0001,"0.1356/0.9608 &asymp; 0.1411"),
SP_INTRO+SP_COUNTS+SP_PROBS+"\n<p>Write out, in formal notation, the probability a randomly selected person who was not inoculated died from smallpox:<br/>[AB0]</p>\n\n<p>Find this probability (four decimal places): [AB1]</p>",
"<p>`P(text(result = died) | text(inoculated = no)) = (P(text(result = died and inoculated = no)))/(P(text(inoculated = no))) = 0.1356/0.9608 ~~ 0.1411`.</p>")

write(S,"guided_practice_3.32_died_given_inoculated.txt","Guided Practice 3.32, Smallpox: died, given inoculated",G,
"- Two parts, equally weighted: the probability (key 6/244 = 0.0246,\n  within 0.001 so the book's 0.0010/0.0392 = 0.0255 also counts) and the\n  comparison with Guided Practice 3.31 (drop-down).","number,choices",
num(0,0.0246,0.001,"6/244 &asymp; 0.0246 (0.0010/0.0392 &asymp; 0.0255 from the rounded table)")
+ sel(1,'array("much lower: about 1 in 40, compared with about 1 in 7","about the same","much higher")',0),
SP_INTRO+SP_COUNTS+SP_PROBS+"\n<p>In Guided Practice 3.31 you found that the probability a person who was not inoculated died is about 0.1411. Round to four decimal places.</p>\n\n<p>Probability that an inoculated person died from smallpox: [AB0]</p>\n\n<p>Compared with people who were not inoculated, the death rate for inoculated people is [AB1].</p>",
"<p>`P(text(result = died) | text(inoculated = yes)) = (P(text(result = died and inoculated = yes)))/(P(text(inoculated = yes))) = 0.0010/0.0392 = 0.0255` (if we avoided rounding errors, we&rsquo;d get `6/244 ~~ 0.0246`). The death rate for individuals who were inoculated is only about 1 in 40 while the death rate is about 1 in 7 for those who were not inoculated.</p>")

write(S,"guided_practice_3.33_smallpox_observational.txt","Guided Practice 3.33, Smallpox: observational study or experiment?",G,
"- Three parts, equally weighted: study type and causal inference\n  (drop-downs), and a possible confounding variable (multiple choice;\n  the book gives access to medical care and notes other answers).","choices,choices,choices",
sel(0,'array("an observational study","an experiment")',0)+sel(1,'array("No","Yes")',0)
+ mc(2,["Access to the latest and best medical care","The year the data were collected (every case is from 1721)","The total number of people in the data set","The name of each person"],0),
SP_INTRO+"\n<p>The people of Boston self-selected whether or not to be inoculated.</p>\n\n<p>Is this study observational or was this an experiment? [AB0]</p>\n\n<p>Can we infer a causal connection using these data? [AB1]</p>\n\n<p>Which is a potential confounding variable that might influence whether someone lived or died and also affect whether that person was inoculated?<br/>[AB2]</p>",
"<p>Brief answers: (a) Observational. (b) No, we cannot infer causation from this observational study. (c) Accessibility to the latest and best medical care. There are other valid answers for part (c).</p>")

write(S,"example_3.34_not_inoculated_and_lived.txt","Example 3.34, Smallpox: not inoculated and lived",E,
"- Two parts, equally weighted: the joint probability (within 0.0001, so\n  0.8251 and the table's 0.8252 count) and the rule used (drop-down).","number,choices",
num(0,0.8251,0.0001,"0.8588 &times; 0.9608 &asymp; 0.8251")+sel(1,'array("the General Multiplication Rule","the Addition Rule for disjoint events","the complement rule")',0),
SP_INTRO+"\n<p>Suppose we are given only two pieces of information: 96.08% of residents were not inoculated, and 85.88% of the residents who were not inoculated ended up surviving. How could we compute the probability that a resident was not inoculated and lived?</p>\n\n<p>`P(text(result = lived and inoculated = no))` (four decimal places): [AB0]</p>\n\n<p>This calculation uses [AB1].</p>",
"<p>We want `P(text(result = lived and inoculated = no))`, and we are given that `P(text(result = lived) | text(inoculated = no)) = 0.8588` and `P(text(inoculated = no)) = 0.9608`. Among the 96.08% of people who were not inoculated, 85.88% survived:</p>\n<p>`P(text(result = lived and inoculated = no)) = 0.8588 xx 0.9608 ~~ 0.8251`</p>\n<p>This is equivalent to the General Multiplication Rule, `P(A text( and ) B) = P(A|B) xx P(B)`. We can confirm this probability in the table of proportions at the intersection of no and lived, 0.8252 (with a small rounding error).</p>")

write(S,"guided_practice_3.35_inoculated_and_lived.txt","Guided Practice 3.35, Smallpox: inoculated and lived",G,"- One part (within 0.0001).","number",
num(0,0.0382,0.0001,"0.0392 &times; 0.9754 &asymp; 0.0382"),
SP_INTRO+"\n<p>Use `P(text(inoculated = yes)) = 0.0392` and `P(text(result = lived) | text(inoculated = yes)) = 0.9754` to determine the probability that a person was both inoculated and lived. Round to four decimal places.</p>\n\n<p>[AB0]</p>",
"<p>By the General Multiplication Rule, `0.9754 xx 0.0392 ~~ 0.0382`, which can be verified using the table of proportions.</p>")

write(S,"guided_practice_3.36_inoculated_and_died.txt","Guided Practice 3.36, Smallpox: proportion of inoculated people who died",G,"- One part (within 0.0001).","number",
num(0,0.0246,0.0001,"1 - 0.9754 = 0.0246"),
SP_INTRO+"\n<p>If 97.54% of the inoculated people lived, what proportion of inoculated people must have died? Give a proportion (not a percent).</p>\n\n<p>[AB0]</p>",
"<p>There were only two possible outcomes: lived or died. This means that 100% &minus; 97.54% = 2.46% of the people who were inoculated died, a proportion of 0.0246.</p>")

write(S,"guided_practice_3.37_is_inoculation_effective.txt","Guided Practice 3.37, Smallpox: does inoculation appear effective?",G,
"- One multiple-choice part.","choices",
mc(0,["There appears to be an association (inoculated people died much less often), but this is an observational study, so we cannot be sure the connection is causal.",
      "Yes: the data prove that inoculation caused people to survive.",
      "No: the death rates are about the same in both groups.",
      "No: the inoculated group is too small to compare."],0),
SP_INTRO+"\n<p>About 14% of people who were not inoculated died, compared with about 2.5% of people who were inoculated. Based on these probabilities, does it appear that inoculation is effective at reducing the risk of death from smallpox?<br/>[AB0]</p>",
"<p>The samples are large relative to the difference in death rates for the &ldquo;inoculated&rdquo; and &ldquo;not inoculated&rdquo; groups, so it seems there is an association between inoculated and outcome. However, as noted in the solution to Guided Practice 3.33, this is an observational study and we cannot be sure if there is a causal connection. (Further research has shown that inoculation is effective at reducing death rates.)</p>")

write(S,"guided_practice_3.38_two_dice_conditional.txt","Guided Practice 3.38, Two dice: conditional probability and independence",G,
"- Five parts, equally weighted: four probabilities (calculated) and\n  whether the answer changed (drop-down).\n"+CALC_NOTE,"calculated,calculated,calculated,calculated,choices",
calc(0,"1/6","1/6")+calc(1,"1/36","1/36")+calc(2,"1/6","(1/36)/(1/6) = 1/6")+calc(3,"1/6","1/6")
+ sel(4,'array("No, it is the same, since X and Y are independent","Yes, knowing X = 1 changes the probability")',0),
"<p>Let `X` and `Y` represent the outcomes of rolling two fair dice. Enter each probability as a fraction or a decimal rounded to four places.</p>\n\n<p>`P(X = 1)` = [AB0]</p>\n<p>`P(X = 1 text( and ) Y = 1)` = [AB1]</p>\n<p>Use the formula for conditional probability: `P(Y = 1 | X = 1)` = [AB2]</p>\n<p>`P(Y = 1)` = [AB3]</p>\n\n<p>Is `P(Y = 1)` different from `P(Y = 1 | X = 1)`? [AB4]</p>",
"<p>(a) `1/6`. (b) `1/36`. (c) `(P(Y = 1 text( and ) X = 1))/(P(X = 1)) = (1/36)/(1/6) = 1/6`. (d) The probability is the same as in part (c): `P(Y = 1) = 1/6`. The probability that `Y = 1` was unchanged by knowledge about `X`, which makes sense as `X` and `Y` are independent.</p>")

write(S,"guided_practice_3.39_gamblers_fallacy.txt","Guided Practice 3.39, Ron at the roulette table",G,
"- Two parts, equally weighted: what is wrong (multiple choice) and the\n  name of the mistake (drop-down).","choices,choices",
mc(0,["The next spin is independent of the previous spins, so five blacks in a row do not make red more likely.","The chance of six blacks in a row is actually much larger than 1/64.","Red is always less likely than black.","He should have bet on black, since black is on a streak."],0)
+ sel(1,'array("the gambler&rsquo;s fallacy","the Law of Large Numbers","the complement rule")',0),
"<p>Ron is watching a roulette table in a casino and notices that the last five outcomes were black. He figures that the chances of getting black six times in a row is very small (about `1/64`) and puts his paycheck on red.</p>\n\n<p>What is wrong with his reasoning?<br/>[AB0]</p>\n\n<p>This mistake is called [AB1].</p>",
"<p>He has forgotten that the next roulette spin is independent of the previous spins. Casinos do employ this practice, posting the last several outcomes of many betting games to trick unsuspecting gamblers into believing the odds are in their favor. This is called the gambler&rsquo;s fallacy.</p>")

# ---- trees ----
def tree_q(fname, title, kind, about, intro, var1, var2, prim, sec, p, cond, after_parts, after_types, after_ctl, sol_extra, digits=4, tol=0.0001, jtol=None, tree_instr=None):
    c, h, tsol, nxt, types = tree_parts(0, var1, var2, prim, sec, p, cond, digits=digits, tol=tol, jtol=jtol)
    ctl = c + after_ctl(nxt)
    qt = intro + (tree_instr or "\n<p>Organize this information into a tree diagram. Choose the variable for each level of branches, then enter the probability on each branch and the joint probability at the end of each path. Round to four decimal places.</p>\n") + h + "\n" + after_parts(nxt)
    write(S, fname, title, kind, about, ",".join(types + after_types), ctl, qt, "<p>A tree diagram of this scenario:</p>\n" + tsol + "\n" + sol_extra)

TREE_ABOUT = ("- The tree is graded on a fill-in tree in the Question Text, built as an\n  HTML table with the branch lines drawn as cell borders, as in Exercise\n"
              "  3.19: two drop-downs choose the variable for each level of branches\n  (the same two options, not shuffled), then a box on each branch and a\n"
              "  box for each joint probability. Branch and joint probabilities within\n  0.0001.\n- The Detailed Solution draws the tree with showasciisvg ($tree), followed\n  by the same tree as a table.")

tree_q("example_3.40_midterm_and_final_tree.txt","Example 3.40, Midterm and final: a tree diagram",E,
TREE_ABOUT+"\n- Then P(final = A) and P(midterm = A | final = A), within 0.0001\n  (keys 0.1568 and 0.3897, as in the book). Sixteen parts in all.",
"<p>Consider the midterm and final for a statistics class. Suppose 13% of students earned an A on the midterm. Of those students who earned an A on the midterm, 47% received an A on the final, and 11% of the students who earned lower than an A on the midterm received an A on the final. You randomly pick up a final exam and notice the student received an A. What is the probability that this student earned an A on the midterm?</p>\n<p>When constructing a tree diagram, variables provided with marginal probabilities are often used to create the tree&rsquo;s primary branches; the conditional probabilities go on the secondary branches.</p>",
"Midterm","Final",["A","Other"],["A","Other"],[0.13,0.87],[[0.47,0.53],[0.11,0.89]],
lambda n: f"\n<p>`P(text(final = A))` (four decimal places): [AB{n}]</p>\n\n<p>`P(text(midterm = A) | text(final = A))` (four decimal places): [AB{n+1}]</p>",
["number","number"],
lambda n: num(n,"$tj00+$tj10",0.0001,"0.0611 + 0.0957 = 0.1568")+num(n+1,"$tj00/($tj00+$tj10)",0.0001,"0.0611/0.1568 &asymp; 0.3897"),
"<p>The marginal probability `P(text(final = A))` is found by adding up all the joint probabilities on the right side of the tree that correspond to final = A: `0.0957 + 0.0611 = 0.1568`. We may now take the ratio of the two probabilities:</p>\n<p>`P(text(midterm = A) | text(final = A)) = (P(text(midterm = A and final = A)))/(P(text(final = A))) = 0.0611/0.1568 ~~ 0.3897`</p>\n<p>The probability the student also earned an A on the midterm is about 0.39.</p>")

tree_q("guided_practice_3.41_tree_diagrams_and_passing.txt","Guided Practice 3.41, Tree diagrams and passing the course",G,
TREE_ABOUT+"\n- Then (b) P(passed) and (c) P(can construct | passed), within 0.0001\n  (keys 0.8820 and 0.8578, as in the book). Sixteen parts in all.",
"<p>After an introductory statistics course, 78% of students can successfully construct tree diagrams. Of those who can construct tree diagrams, 97% passed, while only 57% of those students who could not construct tree diagrams passed.</p>",
"Can construct tree diagrams?","Passed?",["Yes","No"],["Passed","Did not pass"],[0.78,0.22],[[0.97,0.03],[0.57,0.43]],
lambda n: f"\n<p>Probability that a randomly selected student passed: [AB{n}]</p>\n\n<p>Probability a student is able to construct a tree diagram if it is known that she passed: [AB{n+1}]</p>",
["number","number"],
lambda n: num(n,"$tj00+$tj10",0.0001,"0.7566 + 0.1254 = 0.8820")+num(n+1,"$tj00/($tj00+$tj10)",0.0001,"0.7566/0.8820 &asymp; 0.8578"),
"<p>(b) Identify which two joint probabilities represent students who passed, and add them: `P(text(passed)) = 0.7566 + 0.1254 = 0.8820`.</p>\n<p>(c) `P(text(construct tree diagram) | text(passed)) = 0.7566/0.8820 ~~ 0.8578`.</p>")

tree_q("example_3.42_mammogram_bayes_tree.txt","Example 3.42, Breast cancer screening: a positive mammogram",E,
TREE_ABOUT.replace("Branch and joint probabilities within\n  0.0001.","Branch probabilities within 0.0001.")
+"\n- The joint probabilities are tiny, so they are asked to FIVE decimal\n  places (as in the book: 0.00312, 0.07288), accepted within 0.00001\n  (each exact value ends in 5 at the sixth place, so either rounding\n  counts). P(positive) to five places within 0.00002 (key 0.07287; book\n  0.07288), and P(has BC | positive) to four places within 0.0002 (key\n  0.0427; book 0.0428). Sixteen parts in all.",
"<p>In Canada, about 0.35% of women over 40 will develop breast cancer in any given year. A common screening test for cancer is the mammogram, but this test is not perfect. In about 11% of patients with breast cancer, the test gives a <em>false negative</em>: it indicates a woman does not have breast cancer when she does have breast cancer. Similarly, the test gives a <em>false positive</em> in 7% of patients who do not have breast cancer: it indicates these patients have breast cancer when they actually do not.</p>\n<p>If we tested a random woman over 40 for breast cancer using a mammogram and the test came back positive &ndash; that is, the test suggested the patient has cancer &ndash; what is the probability that the patient actually has breast cancer?</p>",
"Breast cancer?","Mammogram",["Has BC","No BC"],["Positive","Negative"],[0.0035,0.9965],[[0.89,0.11],[0.07,0.93]],
lambda n: f"\n<p>Probability of a positive test result, `P(text(mammogram)^+)` (five decimal places): [AB{n}]</p>\n\n<p>`P(text(has BC) | text(mammogram)^+)` (four decimal places): [AB{n+1}]</p>",
["number","number"],
lambda n: num(n,"$tj00+$tj10",0.00002,"0.00312 + 0.06976 &asymp; 0.07287")+num(n+1,"$tj00/($tj00+$tj10)",0.0002,"0.00312/0.07287 &asymp; 0.0427"),
"<p>The probability the patient has breast cancer and the mammogram is positive is `P(text(has BC and mammogram)^+) = P(text(mammogram)^+ | text(has BC)) P(text(has BC)) = 0.89 xx 0.0035 ~~ 0.00312`.</p>\n<p>The probability of a positive test result is the sum of the two corresponding scenarios: `0.0035 xx 0.89 + 0.9965 xx 0.07 ~~ 0.07287`.</p>\n<p>Then if the mammogram screening is positive for a patient, the probability the patient has breast cancer is `0.00312/0.07287 ~~ 0.0427` (the book, using rounded values, gets about 0.0428). That is, even if a patient has a positive mammogram screening, there is still only about a 4% chance that she has breast cancer.</p>",
digits=5, tol=0.0001, jtol=0.00001,
tree_instr="\n<p>Organize this information into a tree diagram. Choose the variable for each level of branches, then enter the probability on each branch (four decimal places) and the joint probability at the end of each path (<strong>five</strong> decimal places, since these are small).</p>\n")

tree_q("guided_practice_3.43_parking_garage_tree.txt","Guided Practice 3.43, The parking garage: a tree with three primary branches",G,
TREE_ABOUT.replace("as in Exercise\n  3.19","as in Exercise\n  3.19 (here with three primary branches)")
+"\n- Then P(full) and P(sporting event | full), within 0.0001 (keys 0.25\n  and 0.56, as in the book). Twenty parts in all.",
"<p>Jose visits campus every Thursday evening. However, some days the parking garage is full, often due to college events. There are academic events on 35% of evenings, sporting events on 20% of evenings, and no events on 45% of evenings. When there is an academic event, the garage fills up about 25% of the time, and it fills up 70% of evenings with sporting events. On evenings when there are no events, it only fills up about 5% of the time. If Jose comes to campus and finds the garage full, what is the probability that there is a sporting event?</p>",
"Event?","Garage",["Academic","Sporting","None"],["Full","Not full"],[0.35,0.20,0.45],[[0.25,0.75],[0.70,0.30],[0.05,0.95]],
lambda n: f"\n<p>Probability the garage is full: [AB{n}]</p>\n\n<p>Probability there is a sporting event, given the garage is full: [AB{n+1}]</p>",
["number","number"],
lambda n: num(n,"$tj00+$tj10+$tj20",0.0001,"0.0875 + 0.14 + 0.0225 = 0.25")+num(n+1,"$tj10/($tj00+$tj10+$tj20)",0.0001,"0.14/0.25 = 0.56"),
"<p>We identify two probabilities from the tree diagram. (1) The probability that there is a sporting event and the garage is full: 0.14. (2) The probability the garage is full: `0.0875 + 0.14 + 0.0225 = 0.25`. Then the solution is the ratio of these probabilities: `0.14/0.25 = 0.56`. If the garage is full, there is a 56% probability that there is a sporting event.</p>")

BAYES = ("<p>Let `A_1` be a sporting event, `A_2` an academic event, and `A_3` no event on campus, and let `B` be the event that the parking lot is full. Then</p>\n"
         "<p style=\"text-align:center;\">`P(A_1) = 0.2`, `P(A_2) = 0.35`, `P(A_3) = 0.45`, &nbsp; `P(B|A_1) = 0.7`, `P(B|A_2) = 0.25`, `P(B|A_3) = 0.05`</p>\n"
         "<p><strong>Bayes&rsquo; Theorem:</strong></p>\n<p style=\"text-align:center;\">`P(A_1|B) = (P(B|A_1)P(A_1))/(P(B|A_1)P(A_1) + P(B|A_2)P(A_2) + P(B|A_3)P(A_3))`</p>")
write(S,"example_3.44_parking_garage_bayes.txt","Example 3.44, The parking garage with Bayes' Theorem",E,
"- Three parts, equally weighted: the numerator, the denominator, and\n  P(A1 | B), within 0.0001.","number,number,number",
num(0,0.14,0.0001,"(0.7)(0.2) = 0.14")+num(1,0.25,0.0001,"0.14 + 0.0875 + 0.0225 = 0.25")+num(2,0.56,0.0001,"0.14/0.25 = 0.56"),
"<p>Here we solve the parking garage problem from Guided Practice 3.43 using Bayes&rsquo; Theorem instead of a tree diagram.</p>\n"+BAYES+"\n<p>Round to four decimal places.</p>\n\n<p>Numerator, `P(B|A_1)P(A_1)`: [AB0]</p>\n\n<p>Denominator: [AB1]</p>\n\n<p>`P(A_1|B)`: [AB2]</p>",
"<p>`P(A_1|B) = ((0.7)(0.2))/((0.7)(0.2) + (0.25)(0.35) + (0.05)(0.45)) = 0.14/0.25 = 0.56`</p>\n<p>Based on the information that the garage is full, there is a 56% probability that a sporting event is being held on campus that evening.</p>")

write(S,"guided_practice_3.45_academic_event_given_full.txt","Guided Practice 3.45, The parking garage: academic event, given full",G,
"- Two parts, equally weighted: the numerator and P(A2 | B), within\n  0.0001.","number,number",
num(0,0.0875,0.0001,"(0.25)(0.35) = 0.0875")+num(1,0.35,0.0001,"0.0875/0.25 = 0.35"),
BAYES+"\n<p>The denominator works out to 0.25. Verify that the probability there is an academic event, given the parking lot is full, is 0.35. Round to four decimal places.</p>\n\n<p>Numerator, `P(B|A_2)P(A_2)`: [AB0]</p>\n\n<p>`P(A_2|B)`: [AB1]</p>",
"<p>`P(A_2|B) = ((0.25)(0.35))/((0.7)(0.2) + (0.25)(0.35) + (0.05)(0.45)) = 0.0875/0.25 = 0.35`</p>")

write(S,"guided_practice_3.46_no_event_given_full.txt","Guided Practice 3.46, The parking garage: no event, given full",G,
"- Two parts, equally weighted: the probability (within 0.0001) and why\n  the complement works (multiple choice).","number,choices",
num(0,0.09,0.0001,"1 - 0.56 - 0.35 = 0.09")
+ mc(1,["All three probabilities are conditioned on the same information (the lot is full), and the three events cover every possibility.","The three events are independent.","The lot is always full.","P(A_3) = 0.45 is not needed because it is a marginal probability."],0),
"<p>In Guided Practice 3.43 and 3.45 you found that if the parking lot is full, the probability there is a sporting event is 0.56 and the probability there is an academic event is 0.35. The only other possibility is that there is no event.</p>\n\n<p>Compute `P(text(no event) | text(the lot is full))`: [AB0]</p>\n\n<p>Why can we use the complement here?<br/>[AB1]</p>",
"<p>Each probability is conditioned on the same information that the garage is full, so the complement may be used: `1.00 - 0.56 - 0.35 = 0.09`.</p>")

items = [("Example 3.26","Photo classifier: P(pred_fashion | fashion)"),("Example 3.27","Photo classifier: P(fashion | pred_not)"),("Guided Practice 3.28","Is it a probability distribution?"),
 ("Guided Practice 3.29","Conditional notation; P from the table"),("Guided Practice 3.30","Complement of a conditional"),("Guided Practice 3.31","Smallpox: P(died | not inoculated)"),
 ("Guided Practice 3.32","Smallpox: P(died | inoculated)"),("Guided Practice 3.33","Smallpox: observational; confounders"),("Example 3.34","General Multiplication Rule"),
 ("Guided Practice 3.35","Smallpox: inoculated and lived"),("Guided Practice 3.36","Smallpox: inoculated and died"),("Guided Practice 3.37","Is inoculation effective?"),
 ("Guided Practice 3.38","Two dice: conditional and independence"),("Guided Practice 3.39","Roulette: the gambler's fallacy"),("Example 3.40","Midterm/final tree (fill-in)"),
 ("Guided Practice 3.41","Tree diagrams and passing (fill-in tree)"),("Example 3.42","Mammogram tree; Bayes (fill-in)"),("Guided Practice 3.43","Parking garage tree, 3 branches (fill-in)"),
 ("Example 3.44","Parking garage with Bayes' Theorem"),("Guided Practice 3.45","Academic event, given full"),("Guided Practice 3.46","No event, given full")]
setup(S,"Conditional probability","ch_probability/HTML/3-2-conditional-probability.html",items,
"""This is a heavy section (21 items), so here is a suggested CORE assignment
of 14 items; the other 7 work as extra reading/practice.

  CORE:  Example 3.26, Example 3.27, GP 3.29, GP 3.31, GP 3.32,
         GP 3.33, Example 3.34, GP 3.38, GP 3.39, Example 3.40,
         GP 3.41, Example 3.42, GP 3.43, Example 3.44
  EXTRA: GP 3.28, GP 3.30, GP 3.35, GP 3.36, GP 3.37, GP 3.45, GP 3.46

No image files are needed: tables are HTML, and the four tree diagrams
are fill-in trees (as in Exercises 3.19-3.21) with the drawn tree in
the Detailed Solution.""", software=False)
print("done")
