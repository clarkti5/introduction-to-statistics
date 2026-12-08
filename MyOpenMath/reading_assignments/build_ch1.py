import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oi_reading_lib import *

E, G, R = "Example", "Guided Practice", "Reading Check"
def T(rows, head=None):
    s = '<table style="border-collapse:collapse; margin:0.5em auto;">\n'
    if head: s += "<tr>" + "".join(f'<th style="padding:0.2em 0.7em;">{h}</th>' for h in head) + "</tr>\n"
    for r in rows: s += "<tr>" + "".join(f'<td style="padding:0.2em 0.7em; text-align:center;">{c}</td>' for c in r) + "</tr>\n"
    return s + "</table>"

# ======================= 1.1 =======================
STENT = ("<p>Researchers conducted an experiment with 451 patients at risk of stroke to answer the question: <em>Does the use of stents reduce the risk of stroke?</em> "
         "Each volunteer patient was randomly assigned to one of two groups. Patients in the <strong>treatment group</strong> received a stent and medical management "
         "(medications, management of risk factors, and help in lifestyle modification). Patients in the <strong>control group</strong> received the same medical management "
         "but did not receive stents. Researchers randomly assigned 224 patients to the treatment group and 227 to the control group, and recorded whether each patient had a stroke "
         "by 30 days and by 365 days after enrollment.</p>")
STENT_T = T([["treatment","33","191","","45","179"],["control","13","214","","28","199"],["Total","46","405","","73","378"]],
            ["","0&ndash;30 days: stroke","no event","","0&ndash;365 days: stroke","no event"])

write("1.1", "guided_practice_1.1_stent_treatment_proportion.txt", "Guided Practice 1.1, Stents: proportion of strokes in the treatment group", G,
"""- One part: the proportion, rounded to four decimal places (0.2009;
  the book shows 0.20). Accepted within 0.0001.""",
"number",
'$p = 45/224\n$dp = prettyreal($p,4,"")\n' + num(0, "$p", 0.0001, "`45/224 ~~ $dp`"),
STENT + "\n" + STENT_T + """
<p>Of the 224 patients in the treatment group, 45 had a stroke by the end of the first year. Using these two numbers, compute the proportion of patients in the treatment group who had a stroke by the end of their first year. Round to four decimal places.</p>

<p>Proportion: [AB0]</p>""",
"""<p>The proportion of the 224 patients who had a stroke within 365 days: `45/224 ~~ $dp`, or about 20%.</p>""")

write("1.1", "reading_check_1.1a_stent_summary_statistics.txt", "Reading Check 1.1a, Stents: reading the table and comparing groups", R,
"""- Four parts, equally weighted: a count read from the table (exact),
  the control group's one-year stroke proportion and the difference in
  proportions (four decimal places, within 0.0001 and 0.0002), and
  which group did better (drop-down).
- The book rounds to 0.20, 0.12 and "an additional 8%".""",
"number,number,number,choices",
"""$pt = 45/224
$pc = 28/227
$d = $pt - $pc
$dpt = prettyreal($pt,4,"")
$dpc = prettyreal($pc,4,"")
$dd = prettyreal($d,4,"")
""" + exact(0, 33) + num(1, "$pc", 0.0001, "`28/227 ~~ $dpc`") + num(2, "$d", 0.0002, "`$dpt - $dpc ~~ $dd`")
+ sel(3, 'array("The treatment (stent) group had a higher proportion of strokes","The control group had a higher proportion of strokes","The two groups had the same proportion of strokes")', 0),
STENT + "\n" + STENT_T + """
<p>A <em>summary statistic</em> is a single number summarizing a large amount of data. Use the table to answer the following. Round proportions to four decimal places.</p>

<p>How many patients in the treatment group had a stroke within 30 days? [AB0]</p>

<p>Proportion of the control group who had a stroke within 365 days: [AB1]</p>

<p>Difference in one-year stroke proportions (treatment minus control), using the unrounded proportion 45/224 for the treatment group: [AB2]</p>

<p>Compare the groups after one year: [AB3]</p>""",
"""<p>To find the number of patients in the treatment group who had a stroke within 30 days, look on the left side of the table at the intersection of treatment and stroke: 33.</p>
<p>Proportion who had a stroke in the treatment (stent) group: `45/224 ~~ $dpt`, about 20%. Proportion who had a stroke in the control group: `28/227 ~~ $dpc`, about 12%.</p>
<p>The difference is `$dpt - $dpc ~~ $dd`: an additional 8% of patients in the treatment group had a stroke. This is contrary to what doctors expected, which was that stents would reduce the rate of strokes.</p>""")

write("1.1", "reading_check_1.1b_stent_conclusions.txt", "Reading Check 1.1b, Stents: what can we conclude?", R,
"""- Three parts, equally weighted, all multiple choice: why a difference
  between groups might not be "real" (natural variation), what the
  published analysis concluded, and why the results should not be
  generalized to all patients and all stents.""",
"choices,choices,choices",
mc(0, ["Some fluctuation happens in almost any data, just as 100 coin flips rarely give exactly 50 heads, so the difference might be due to natural variation.",
       "The treatment group was smaller than the control group, so its proportion is automatically larger.",
       "Proportions cannot be compared between groups of different sizes.",
       "The patients chose which group to join, so the groups are different."], 0)
+ mc(1, ["There was compelling evidence of harm by stents in this study of stroke patients.",
         "Stents reduced the risk of stroke, as doctors expected.",
         "There was no difference at all between the two groups.",
         "Stents reduced strokes at 30 days but not at 365 days."], 0)
+ mc(2, ["The patients were volunteers with very specific characteristics who may not represent all stroke patients, and only one type of stent was studied.",
         "The study was not randomized.",
         "The study had too few patients to say anything.",
         "The control group received no medical care at all."], 0),
STENT + "\n" + STENT_T + """
<p>After one year, about 20% of the treatment group and 12% of the control group had a stroke.</p>

<p>Why can&rsquo;t we immediately conclude that the 8% difference is &ldquo;real&rdquo;?<br/>[AB0]</p>

<p>What did the published analysis of this study conclude?<br/>[AB1]</p>

<p>Why should we not generalize the results to all patients and all stents?<br/>[AB2]</p>""",
"""<p>Suppose you flip a coin 100 times. While the chance a coin lands heads in any given coin flip is 50%, we probably won&rsquo;t observe exactly 50 heads. This type of fluctuation is part of almost any type of data generating process, so it is possible that the 8% difference in the stent study is due to this natural variation. However, the larger the difference we observe (for a particular sample size), the less believable it is that the difference is due to chance.</p>
<p>The published analysis found compelling evidence of harm by stents in this study of stroke patients.</p>
<p>Be careful: do not generalize the results of this study to all patients and all stents. This study looked at patients with very specific characteristics who volunteered to be a part of this study and who may not be representative of all stroke patients. In addition, there are many types of stents and this study only considered the self-expanding Wingspan stent (Boston Scientific).</p>""")

setup("1.1", "Case study: using stents to prevent strokes", "ch_intro_to_data/HTML/1-1-case-study-using-stents-to-prevent-strokes.html",
 [("Guided Practice 1.1", "Proportion of strokes, treatment group"),
  ("Reading Check 1.1a", "Reading the table; comparing the groups"),
  ("Reading Check 1.1b", "What can (and can't) we conclude?")],
 "The section has no Examples and one Guided Practice, so two Reading\nChecks were written from its text.", software=False)

# ======================= 1.2 =======================
LOAN_T = T([["1","22000","10.90","60","B","NJ","59000","rent"],["2","6000","9.92","36","B","CA","60000","rent"],
            ["3","25000","26.30","36","E","SC","75000","mortgage"],["&vellip;"]*8,["50","15000","6.08","36","A","TX","77500","mortgage"]],
           ["","loan_amount","interest_rate","term","grade","state","total_income","homeownership"])
write("1.2", "guided_practice_1.2_loan50_first_loan.txt", "Guided Practice 1.2, loan50: reading the first row", G,
"""- Two parts, equally weighted, both drop-downs: the first loan's grade
  and the borrower's home ownership status.""",
"choices,choices",
sel(0, 'array("A","B","C","D","E","F","G")', 1) + sel(1, 'array("rent","mortgage","own")', 0),
"""<p>The table below displays rows 1, 2, 3, and 50 of a data set for 50 randomly sampled loans offered through Lending Club, a peer-to-peer lending company. These observations are called the <code>loan50</code> data set. Each row represents a single loan (a <em>case</em>), and each column is a <em>variable</em>.</p>
""" + LOAN_T + """
<p>What is the grade of the first loan? [AB0]</p>

<p>What is the home ownership status of the borrower for that first loan? [AB1]</p>""",
"""<p>The loan&rsquo;s grade is B, and the borrower rents their residence.</p>""")

write("1.2", "guided_practice_1.3_gradebook_data_matrix.txt", "Guided Practice 1.3, Organizing a gradebook as a data matrix", G,
"""- Two parts, equally weighted: a sensible data-matrix layout (multiple
  choice; the book notes several strategies work, so the wrong answers
  are layouts that are not data matrices) and what each row represents
  in that layout (drop-down).""",
"choices,choices",
mc(0, ["Each student is a row, with a column for each assignment, quiz, or exam, plus columns for student information such as the student's name.",
       "One row for the whole course, with every student's scores listed together in a single cell.",
       "A separate table for each assignment, each with one row and no columns.",
       "One column holding a list of all scores, with no indication of which student or assignment each score belongs to."], 0)
+ sel(1, 'array("a case (observational unit): one student","a variable: one assignment","a summary statistic")', 0),
"""<p>In a <em>data matrix</em>, each row corresponds to a unique case (observational unit), and each column corresponds to a variable. The grades for assignments, quizzes, and exams in a course are often recorded in a gradebook that takes the form of a data matrix.</p>

<p>How might you organize grade data using a data matrix?<br/>[AB0]</p>

<p>In that layout, each row represents [AB1].</p>""",
"""<p>There are multiple strategies that can be followed. One common strategy is to have each student represented by a row, and then add a column for each assignment, quiz, or exam. Under this setup, it is easy to review a single line to understand a student&rsquo;s grade history. There should also be columns to include student information, such as one column to list student names.</p>""")

write("1.2", "guided_practice_1.4_county_data_matrix.txt", "Guided Practice 1.4, Organizing the county data as a data matrix", G,
"""- Three parts, equally weighted: the number of rows and columns
  (exact) and what each row represents (drop-down).""",
"number,number,choices",
exact(0, 3142) + exact(1, 11) + sel(2, 'array("a county","a state","a variable","a year")', 0),
"""<p>We consider data for 3,142 counties in the United States, which includes each county&rsquo;s name, the state where it resides, its population in 2017, how its population changed from 2010 to 2017, poverty rate, and six additional characteristics. How might these data be organized in a data matrix?</p>

<p>Number of rows: [AB0]</p>

<p>Number of columns: [AB1]</p>

<p>Each row represents [AB2].</p>""",
"""<p>Each county may be viewed as a case, and there are eleven pieces of information recorded for each case. A table with 3,142 rows and 11 columns could hold these data, where each row represents a county and each column represents a particular piece of information.</p>""")

VT = 'array("continuous numerical","discrete numerical","categorical")'
write("1.2", "example_1.5_classify_student_variables.txt", "Example 1.5, Classifying variables: siblings, height, previous statistics course", E,
"""- Three parts, equally weighted, all the same drop-down (continuous
  numerical, discrete numerical, categorical; not shuffled).""",
"choices,choices,choices",
sel(0, VT, 1) + sel(1, VT, 0) + sel(2, VT, 2),
"""<p>Data were collected about students in a statistics course. Three variables were recorded for each student: number of siblings, student height, and whether the student had previously taken a statistics course. Classify each of the variables as continuous numerical, discrete numerical, or categorical.</p>

<p>Number of siblings: [AB0]</p>

<p>Student height: [AB1]</p>

<p>Whether the student had previously taken a statistics course: [AB2]</p>""",
"""<p>The number of siblings and student height represent numerical variables. Because the number of siblings is a count, it is discrete. Height varies continuously, so it is a continuous numerical variable. The last variable classifies students into two categories &ndash; those who have and those who have not taken a statistics course &ndash; which makes this variable categorical.</p>""")

write("1.2", "guided_practice_1.6_migraine_variables.txt", "Guided Practice 1.6, Classifying variables: migraine experiment", G,
"""- Three parts, equally weighted: each variable numerical or categorical
  (drop-downs), then discrete or continuous for the numerical one, as
  in the book's answer.""",
"choices,choices,choices",
sel(0, 'array("numerical","categorical")', 1) + sel(1, 'array("numerical","categorical")', 0) + sel(2, 'array("discrete","continuous")', 0),
"""<p>An experiment is evaluating the effectiveness of a new drug in treating migraines. A <code>group</code> variable is used to indicate the experiment group for each patient: treatment or control. The <code>num_migraines</code> variable represents the number of migraines the patient experienced during a 3-month period. Classify each variable as either numerical or categorical.</p>

<p><code>group</code>: [AB0]</p>

<p><code>num_migraines</code>: [AB1]</p>

<p>More specifically, <code>num_migraines</code> is [AB2].</p>""",
"""<p>The <code>group</code> variable can take just one of two group names, making it categorical. The <code>num_migraines</code> variable describes a count of the number of migraines, which is an outcome where basic arithmetic is sensible, which means this is a numerical outcome; more specifically, since it represents a count, <code>num_migraines</code> is a discrete numerical variable.</p>""")

POP_IMG = ("pop_change_v_med_income.png", "popincome",
  "Scatterplot of population change from 2010 to 2017 (percent, vertical axis) against median household income (horizontal axis) for US counties, with Owsley County, Kentucky highlighted. Counties with higher median household income tend to have higher population growth.")
write("1.2", "example_1.8_population_change_and_income.txt", "Example 1.8, County data: are population change and income associated?", E,
"""- Three parts, equally weighted: associated or independent (drop-down),
  the direction (drop-down; the book names it a positive association
  just after the example), and the description in context (multiple
  choice).""",
"choices,choices,choices",
sel(0, 'array("associated","independent")', 0) + sel(1, 'array("positive","negative")', 0)
+ mc(2, ["Counties with higher median household income tend to have higher population growth, though not every county follows the trend.",
         "Every county with a higher median household income had a larger population increase.",
         "Counties with higher median household income tend to have lower population growth.",
         "Higher median household income causes a county's population to grow."], 0),
"""<p>This example examines the relationship between a county&rsquo;s population change from 2010 to 2017 and median household income, which is visualized in the scatterplot below. Owsley County, Kentucky, is highlighted: it lost 3.63% of its population from 2010 to 2017 and had a median household income of $22,736.</p>
<p style="text-align:center;">$popincome</p>

<p>Are these variables associated or independent? [AB0]</p>

<p>The association is [AB1].</p>

<p>Which statement best describes the relationship?<br/>[AB2]</p>""",
"""<p>The larger the median household income for a county, the higher the population growth observed for the county. While this trend isn&rsquo;t true for every county, the trend in the plot is evident. Since there is some relationship between the variables, they are associated.</p>
<p>Counties with higher median household income tend to have higher rates of population growth, so this is a positive association. (Association alone does not show that income causes population growth; that would require an experiment.)</p>""",
images=[POP_IMG])

# GP 1.7 as a text segment
out12 = os.path.join(RA, "section_1.2")
open(os.path.join(out12, "text_segment_gp_1.7_loan50_questions.txt"), "w").write(
f"""MyOpenMath TEXT SEGMENT (not a question): Guided Practice 1.7, loan50 questions
{SRC[:-1]}
{BAR}

HOW TO ADD
Add this as a text segment in the assessment, placed between
Guided Practice 1.6 and Example 1.8 (see 00_assignment_setup.txt).
Guided Practice 1.7 asks students to write their own questions, so it
has no auto-graded version; it is shown here as a prompt with the
book's example answers. (An essay version could replace it later.)

{BAR}
TEXT SEGMENT HTML
{BAR}
<p style="background:#f6f1e7; border-left:4px solid #b07d2e; padding:0.4em 0.8em;"><em>Guided Practice 1.7 (not graded): think about it before reading the book&rsquo;s examples.</em></p>
<p>Examine the variables in the <code>loan50</code> data set: <code>loan_amount</code> (amount of the loan, in US dollars), <code>interest_rate</code> (annual percentage), <code>term</code> (length of the loan in months), <code>grade</code> (A through G, the quality of the loan and its likelihood of being repaid), <code>state</code> (where the borrower resides), <code>total_income</code> (borrower&rsquo;s total income, in US dollars), and <code>homeownership</code> (own, mortgage, or rent). Create two questions about possible relationships between variables in <code>loan50</code> that are of interest to you.</p>
<p><strong>The book&rsquo;s examples:</strong> (1) What is the relationship between loan amount and total income? (2) If someone&rsquo;s income is above the average, will their interest rate tend to be above or below the average?</p>
<p><small>Guided Practice 1.7, OpenIntro Statistics Section 1.2. {SRC}</small></p>
""")

setup("1.2", "Data basics", "ch_intro_to_data/HTML/1-2-data-basics.html",
 [("Guided Practice 1.2", "loan50: reading the first row"),
  ("Guided Practice 1.3", "A gradebook as a data matrix"),
  ("Guided Practice 1.4", "The county data as a data matrix"),
  ("Example 1.5", "Classifying three student variables"),
  ("Guided Practice 1.6", "Classifying the migraine variables"),
  ("[text segment]", "Guided Practice 1.7 (loan50 questions; not graded)"),
  ("Example 1.8", "Population change vs. income: associated?")],
 "Guided Practice 1.7 (write your own questions) cannot be auto-graded,\nso it is a text segment: see text_segment_gp_1.7_loan50_questions.txt.\nExample 1.8 needs pop_change_v_med_income.png.", software=False)

# ======================= 1.3 =======================
write("1.3", "guided_practice_1.9_target_populations_and_cases.txt", "Guided Practice 1.9, Target populations and cases", G,
"""- Four parts, equally weighted, all multiple choice: the target
  population and an individual case for research questions 2 and 3.""",
"choices,choices,choices,choices",
mc(0, ["Duke undergraduates who graduated in the last five years",
       "All Duke undergraduates currently enrolled",
       "All college graduates in the United States in the last five years",
       "Duke undergraduates who took more than four years to graduate"], 0)
+ mc(1, ["One Duke undergraduate who graduated in the last five years",
         "The average time to complete a degree",
         "Duke University",
         "One year of graduations"], 0)
+ mc(2, ["All people with severe heart disease",
         "Only the patients who receive the new drug in a study",
         "All people who died of heart disease",
         "The doctors who prescribe the new drug"], 0)
+ mc(3, ["A person with severe heart disease",
         "The new drug",
         "The number of deaths",
         "A hospital that treats heart disease"], 0),
"""<p>Consider the following three research questions:</p>
<ol>
<li>What is the average mercury content in swordfish in the Atlantic Ocean?</li>
<li>Over the last 5 years, what is the average time to complete a degree for Duke undergrads?</li>
<li>Does a new drug reduce the number of deaths in patients with severe heart disease?</li>
</ol>
<p>Each research question refers to a <em>target population</em>. In the first question, the target population is all swordfish in the Atlantic Ocean, and each fish represents a case. For the second and third questions, identify the target population and what represents an individual case.</p>

<p>Question 2, target population:<br/>[AB0]</p>

<p>Question 2, an individual case:<br/>[AB1]</p>

<p>Question 3, target population:<br/>[AB2]</p>

<p>Question 3, an individual case:<br/>[AB3]</p>""",
"""<p>(2) The question is only relevant to students who complete their degree; the average cannot be computed using a student who never finished her degree. Thus, only Duke undergrads who graduated in the last five years represent cases in the population under consideration. Each such student is an individual case.</p>
<p>(3) A person with severe heart disease represents a case. The population includes all people with severe heart disease.</p>""")

write("1.3", "example_1.10_nutrition_major_picks_sample.txt", "Example 1.10, A sample picked by hand", E,
"""- Two parts, equally weighted, both multiple choice: the risk of a
  hand-picked sample, and how sampling randomly addresses it (from the
  paragraph after the example).""",
"choices,choices",
mc(0, ["She might pick a disproportionate number of graduates from health-related fields, so the sample could be biased even if she doesn't intend it.",
       "Her sample is guaranteed to represent all graduates, since she is a student herself.",
       "Her sample would be too large to analyze.",
       "Her sample would only include graduates who took more than 7 years to graduate."], 0)
+ mc(1, ["Take a simple random sample, like drawing names in a raffle, so each graduate has an equal chance of being chosen.",
         "Ask a student from a different major to pick the graduates instead.",
         "Pick the graduates the researcher knows best.",
         "Survey only the graduates who are easiest to reach."], 0),
"""<p>We would like to estimate the time to graduation for Duke undergraduates in the last 5 years by collecting a sample of graduates. Suppose we ask a student who happens to be majoring in nutrition to select several graduates for the study.</p>

<p>What kind of students might she collect? Would her sample be representative of all graduates?<br/>[AB0]</p>

<p>How can researchers reduce this problem?<br/>[AB1]</p>""",
"""<p>Perhaps she would pick a disproportionate number of graduates from health-related fields. Or perhaps her selection would be a good representation of the population. When selecting samples by hand, we run the risk of picking a biased sample, even if their bias isn&rsquo;t intended.</p>
<p>Sampling randomly helps resolve this problem. The most basic random sample is called a simple random sample, which is equivalent to using a raffle to select cases: each case in the population has an equal chance of being included.</p>""")

write("1.3", "guided_practice_1.11_online_product_ratings.txt", "Guided Practice 1.11, Online product ratings", G,
"""- One multiple-choice part with five choices (the book's answer is an
  opinion with reasoning, so the key is the reasoning: reviewers choose
  themselves and may not represent all buyers).""",
"choices",
mc(0, ["Not necessarily: only people who go out of their way to rate the product are included, and they may not represent all buyers (for example, unhappy buyers may be more likely to post).",
       "Yes: 50% of reviews being negative means 50% of buyers are dissatisfied.",
       "Yes, as long as the product has at least 30 reviews.",
       "No: online reviews are always more positive than buyers' true opinions.",
       "No: the reviews describe products, not buyers, so they tell us nothing at all."], 0),
"""<p>We can easily access ratings for products, sellers, and companies through websites. These ratings are based only on those people who go out of their way to provide a rating. If 50% of online reviews for a product are negative, does this mean that 50% of buyers are dissatisfied with the product?</p>

<p>[AB0]</p>""",
"""<p>Answers will vary. From our own anecdotal experiences, we believe people tend to rant more about products that fell below expectations than rave about those that perform as expected. For this reason, we suspect there is a negative bias in product ratings on sites like Amazon. However, since our experiences may not be representative, we also keep an open mind.</p>""")

write("1.3", "guided_practice_1.12_sunscreen_and_skin_cancer.txt", "Guided Practice 1.12, Sunscreen and skin cancer", G,
"""- Three parts, equally weighted: whether the study shows causation
  (drop-down), a variable that could explain the association (multiple
  choice), and the name for such a variable (drop-down). The last two
  come from the paragraph after the exercise, which the book's answer
  points to.""",
"choices,choices,choices",
sel(0, 'array("Yes","No")', 1)
+ mc(1, ["Sun exposure: people who are out in the sun all day are more likely to use sunscreen and more likely to get skin cancer.",
         "The brand of sunscreen used.",
         "The color of the sunscreen bottle.",
         "The number of people in the study."], 0)
+ sel(2, 'array("a confounding variable","a response variable","a placebo","a summary statistic")', 0),
"""<p>Suppose an observational study tracked sunscreen use and skin cancer, and it was found that the more sunscreen someone used, the more likely the person was to have skin cancer.</p>

<p>Does this mean sunscreen causes skin cancer? [AB0]</p>

<p>Which variable could explain this association?<br/>[AB1]</p>

<p>A variable that is associated with both the explanatory and response variables is called [AB2].</p>""",
"""<p>No. Some previous research tells us that using sunscreen actually reduces skin cancer risk, so maybe there is another variable that can explain this hypothetical association between sunscreen usage and skin cancer. One important piece of information that is absent is sun exposure. If someone is out in the sun all day, she is more likely to use sunscreen and more likely to get skin cancer. Exposure to the sun is unaccounted for in the simple investigation.</p>
<p>Sun exposure is what is called a confounding variable, which is a variable that is correlated with both the explanatory and response variables.</p>""")

MU_IMG = ("multiunitsVsOwnership.png", "multiunit",
  "Scatterplot of homeownership rate (vertical axis, percent) against percent of units in multi-unit structures (horizontal axis) for US counties, with Chattahoochee County, Georgia highlighted (39.4% multi-unit, 31.3% homeownership). Counties with more multi-unit structures tend to have lower homeownership.")
write("1.3", "guided_practice_1.13_homeownership_confounder.txt", "Guided Practice 1.13, Homeownership and multi-unit structures: a possible confounder", G,
"""- Two parts, equally weighted, both multiple choice: a variable that
  might explain the negative association (recognizing the book's
  population density; the wrong answers are the two plotted variables
  themselves and a constant), and why it could explain it.""",
"choices,choices",
mc(0, ["Population density of the county",
       "The percent of units in multi-unit structures",
       "The homeownership rate",
       "The year the data were collected (every county was measured in the same year)"], 0)
+ mc(1, ["Dense counties need more multi-unit housing, and high density can raise property values, making homeownership harder for many residents.",
         "Dense counties have more people, so they automatically have higher homeownership.",
         "Density only affects homeownership, not the number of multi-unit structures.",
         "Density causes the scatterplot to have more points."], 0),
"""<p>The scatterplot below shows a negative association between the homeownership rate and the percentage of multi-unit structures (such as apartments and condos) in US counties. However, it is unreasonable to conclude that there is a causal relationship between the two variables.</p>
<p style="text-align:center;">$multiunit</p>

<p>Which variable might explain the negative relationship?<br/>[AB0]</p>

<p>How could that variable explain the relationship?<br/>[AB1]</p>""",
"""<p>Answers will vary. Population density may be important. If a county is very dense, then this may require a larger fraction of residents to live in multi-unit structures. Additionally, the high density may contribute to increases in property value, making homeownership infeasible for many residents.</p>
<p>(The percent of multi-unit structures and the homeownership rate are the two variables in the plot, so neither can be the third variable that explains their relationship.)</p>""",
images=[MU_IMG])

write("1.3", "example_1.14_similar_cases_within_strata.txt", "Example 1.14, Why cases within a stratum should be similar", E,
"""- Two parts, equally weighted: the strata in the book's baseball
  salary example (drop-down) and why similar cases within each stratum
  help (multiple choice).""",
"choices,choices",
sel(0, 'array("the 30 teams","the individual players","the salaries","the 120 players in the sample")', 0)
+ mc(1, ["Similar cases give more stable, precise estimates within each stratum, so the combined estimate for the whole population is more precise.",
         "Similar cases make the sample a simple random sample.",
         "Similar cases mean we only need to sample from one stratum.",
         "Similar cases remove the need to sample randomly within each stratum."], 0),
"""<p>In <em>stratified sampling</em>, the population is divided into groups called strata, chosen so that similar cases are grouped together, and then a simple random sample is taken within each stratum. For example, to study the salaries of Major League Baseball players, where each player is on one of the league&rsquo;s 30 teams (and some teams have a lot more money than others), we might randomly sample 4 players from each team for a total of 120 players.</p>

<p>In the baseball example, the strata are [AB0].</p>

<p>Why would it be good for cases within each stratum to be very similar?<br/>[AB1]</p>""",
"""<p>In the baseball salary example, the teams represent the strata.</p>
<p>We might get a more stable estimate for the subpopulation in a stratum if the cases are very similar, leading to more precise estimates within each group. When we combine these estimates into a single estimate for the full population, that population estimate will tend to be more precise since each individual group estimate is itself more precise.</p>""")

write("1.3", "example_1.15_malaria_sampling_method.txt", "Example 1.15, Malaria in rural villages: choosing a sampling method", E,
"""- Three parts, equally weighted: the sampling method (drop-down), why
  a simple random sample is a poor choice here (multiple choice), and
  the number of people per village in the book's multistage plan
  (exact: 150 people from 15 villages is 10 each).""",
"choices,choices,number",
sel(0, 'array("simple random sampling","stratified sampling","cluster or multistage sampling")', 2)
+ mc(1, ["It would likely draw individuals from all 30 villages, making data collection extremely expensive.",
         "It would give a biased sample.",
         "It cannot be used when the population is in villages.",
         "It would include too few people."], 0)
+ exact(2, 10),
"""<p>Suppose we are interested in estimating the malaria rate in a densely tropical portion of rural Indonesia. We learn that there are 30 villages in that part of the Indonesian jungle, each more or less similar to the next. Our goal is to test 150 individuals for malaria.</p>

<p>What sampling method should be employed? [AB0]</p>

<p>Why is a simple random sample a poor choice here?<br/>[AB1]</p>

<p>In a multistage sample, suppose we randomly select half of the villages and then randomly select the same number of people from each selected village, for 150 people in all. How many people would be selected from each village? [AB2]</p>""",
"""<p>A simple random sample would likely draw individuals from all 30 villages, which could make data collection extremely expensive. Stratified sampling would be a challenge since it is unclear how we would build strata of similar individuals. However, cluster sampling or multistage sampling seem like very good ideas. If we decided to use multistage sampling, we might randomly select half of the villages (15), then randomly select 10 people from each. This would probably reduce our data collection costs substantially in comparison to a simple random sample, and the cluster sample would still give us reliable information, even if we would need to analyze the data with slightly more advanced methods than we discuss in this book.</p>""")

setup("1.3", "Sampling principles and strategies", "ch_intro_to_data/HTML/1-3-sampling-principles-and-strategies.html",
 [("Guided Practice 1.9", "Target populations and cases"),
  ("Example 1.10", "A sample picked by hand"),
  ("Guided Practice 1.11", "Online product ratings"),
  ("Guided Practice 1.12", "Sunscreen and skin cancer (confounding)"),
  ("Guided Practice 1.13", "Homeownership vs. multi-unit: a confounder"),
  ("Example 1.14", "Why strata should be similar"),
  ("Example 1.15", "Malaria villages: which sampling method?")],
 "Guided Practice 1.13 needs multiunitsVsOwnership.png.", software=False)

# ======================= 1.4 =======================
PR = 'array("Controlling","Randomization","Replication","Blocking")'
write("1.4", "reading_check_1.4a_principles_of_experimental_design.txt", "Reading Check 1.4a, The four principles of experimental design", R,
"""- Four parts, equally weighted: match each scenario (all from the
  section's own examples) to a principle, using the same drop-down
  (not shuffled).""",
"choices,choices,choices,choices",
sel(0, PR, 0) + sel(1, PR, 1) + sel(2, PR, 2) + sel(3, PR, 3),
"""<p>Randomized experiments are generally built on four principles: controlling, randomization, replication, and blocking. Which principle does each of the following describe?</p>

<p>A doctor asks all patients to drink a 12 ounce glass of water with the pill, so water consumption is the same for everyone: [AB0]</p>

<p>A coin flip decides whether each patient is placed in the treatment group or the control group: [AB1]</p>

<p>Researchers collect a sufficiently large sample, and later another group of scientists repeats the entire study: [AB2]</p>

<p>Patients are first split into low-risk and high-risk groups, and then half of each group is randomly assigned to treatment and half to control: [AB3]</p>""",
"""<p><strong>Controlling.</strong> Researchers assign treatments to cases, and they do their best to control any other differences in the groups, such as asking all patients to drink a 12 ounce glass of water with the pill.</p>
<p><strong>Randomization.</strong> Researchers randomize patients into treatment groups to account for variables that cannot be controlled. Randomizing helps even out such differences, and it also prevents accidental bias from entering the study.</p>
<p><strong>Replication.</strong> The more cases researchers observe, the more accurately they can estimate the effect of the explanatory variable on the response. In a single study, we replicate by collecting a sufficiently large sample; a group of scientists may also replicate an entire study to verify an earlier finding.</p>
<p><strong>Blocking.</strong> When researchers suspect another variable influences the response, they may first group individuals into blocks based on this variable (such as low-risk and high-risk patients) and then randomize cases within each block to the treatment groups.</p>""")

write("1.4", "reading_check_1.4b_blinding_and_placebos.txt", "Reading Check 1.4b, Reducing bias: blinding and placebos", R,
"""- Four parts, equally weighted: the meanings of blind, placebo, and
  placebo effect (multiple choice / drop-down), and the meaning of
  double-blind (multiple choice).""",
"choices,choices,choices,choices",
mc(0, ["The patients do not know which group (treatment or control) they are in.",
       "The researchers do not know what the study is testing.",
       "The patients are randomly assigned to groups.",
       "The study does not include a control group."], 0)
+ sel(1, 'array("a fake treatment, such as a sugar pill made to look like the real pill","a treatment that is known to work","a patient in the control group","a variable that cannot be controlled")', 0)
+ mc(2, ["A placebo often results in a slight but real improvement in patients.",
         "A placebo always makes patients feel worse.",
         "Patients who receive a placebo always know it is fake.",
         "A placebo has no effect of any kind on patients."], 0)
+ mc(3, ["Both the patients and the doctors or researchers who interact with them are unaware of who is receiving the treatment.",
         "The patients are told twice which group they are in.",
         "The study is repeated twice to check the results.",
         "Two different placebos are used in the control group."], 0),
"""<p>Randomized experiments are the gold standard for data collection, but bias can still arise in human studies. For example, a patient who knows she is receiving a new drug may anticipate that it will help her, while a patient who knows she receives nothing may worry. Researchers usually want to remove this emotional effect.</p>

<p>A study is said to be <em>blind</em> when:<br/>[AB0]</p>

<p>A <em>placebo</em> is [AB1].</p>

<p>The <em>placebo effect</em> refers to the fact that:<br/>[AB2]</p>

<p>A study is <em>double-blind</em> when:<br/>[AB3]</p>""",
"""<p>When researchers keep the patients uninformed about their treatment, the study is said to be blind. But if a patient doesn&rsquo;t receive a treatment, she will know she is in the control group. The solution is to give fake treatments to patients in the control group. A fake treatment is called a placebo, and an effective placebo is the key to making a study truly blind. A classic example of a placebo is a sugar pill that is made to look like the actual treatment pill. Often times, a placebo results in a slight but real improvement in patients. This effect has been dubbed the placebo effect.</p>
<p>Doctors and researchers can also accidentally bias a study, for example by giving more attention to patients they know are receiving the real treatment. To guard against this, most modern studies employ a double-blind setup where doctors or researchers who interact with patients are, just like the patients, unaware of who is or is not receiving the treatment.</p>""")

STENT_SHORT = ("<p>In Section 1.1, researchers tested whether stents were effective at reducing strokes in at-risk patients. Each patient was randomly assigned to a treatment group, "
               "which received a stent (a device placed inside a blood vessel) plus medical management, or a control group, which received the same medical management but no stent.</p>")
write("1.4", "guided_practice_1.16_stent_study_blinding.txt", "Guided Practice 1.16, The stent study: experiment? blind? double-blind?", G,
"""- Three parts, equally weighted: experiment or observational study
  (drop-down), and whether the study was blinded and double-blinded
  (multiple choice with the reasoning built in).""",
"choices,choices,choices",
sel(0, 'array("An experiment","An observational study")', 0)
+ mc(1, ["No: the patients could tell whether they received a stent.",
         "Yes: the patients were randomly assigned to groups.",
         "Yes: both groups received the same medical management.",
         "No: it was an observational study."], 0)
+ mc(2, ["No: the study could not be double-blind, since it was not even blind.",
         "Yes: the doctors did not know which patients received stents.",
         "Yes: every randomized experiment is double-blind.",
         "No: double-blind studies cannot have a control group."], 0),
STENT_SHORT + """
<p>Is this an experiment or an observational study? [AB0]</p>

<p>Was the study blinded?<br/>[AB1]</p>

<p>Was it double-blinded?<br/>[AB2]</p>""",
"""<p>The researchers assigned the patients into their treatment groups, so this study was an experiment. However, the patients could distinguish what treatment they received, so this study was not blind. The study could not be double-blind since it was not blind.</p>""")

write("1.4", "guided_practice_1.17_stent_study_placebo.txt", "Guided Practice 1.17, The stent study: could a placebo be used?", G,
"""- Two parts, equally weighted, both multiple choice: what a placebo
  would look like (a sham surgery), and the ethical concern the section
  raises right after the exercise.""",
"choices,choices",
mc(0, ["Yes: a sham surgery, where the patient undergoes surgery but does not receive the full treatment (no stent).",
       "No: a placebo must be a pill.",
       "Yes: give the control group a sugar pill.",
       "No: a control group can never receive a placebo."], 0)
+ mc(1, ["A sham surgery creates additional risk for the patient, while withholding a treatment only maintains the patient's risk.",
         "A sham surgery is more expensive than a sugar pill.",
         "A sham surgery would make the study observational.",
         "A sham surgery would let patients know which group they are in."], 0),
STENT_SHORT + """
<p>Could the researchers have employed a placebo? If so, what would that placebo have looked like?<br/>[AB0]</p>

<p>What ethical concern does the section raise about this kind of placebo?<br/>[AB1]</p>""",
"""<p>Ultimately, can we make patients think they got treated from a surgery? In fact, we can, and some experiments use what&rsquo;s called a sham surgery. In a sham surgery, the patient does undergo surgery, but the patient does not receive the full treatment, though they will still get a placebo effect.</p>
<p>The main ethical difference from withholding a treatment in an ordinary experiment is that a sham surgery tends to create additional risk, while withholding a treatment only maintains a person&rsquo;s risk.</p>""")

setup("1.4", "Experiments", "ch_intro_to_data/HTML/1-4-experiments.html",
 [("Reading Check 1.4a", "The four principles of experimental design"),
  ("Reading Check 1.4b", "Blinding, placebos, double-blind"),
  ("Guided Practice 1.16", "Stent study: experiment? blind? double-blind?"),
  ("Guided Practice 1.17", "Stent study: could a placebo be used?")],
 "The section has no Examples and two Guided Practices (both about the\nstent study), so two Reading Checks were written from its text; they\ncome first because the section covers those ideas before the\nGuided Practices.", software=False)
print("done")
