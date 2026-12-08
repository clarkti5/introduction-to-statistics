import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oi_reading_lib import *
E, G, R = "Example", "Guided Practice", "Reading Check"
def T(rows, head=None):
    s = '<table style="border-collapse:collapse; margin:0.5em auto;">\n'
    if head: s += "<tr>" + "".join(f'<th style="padding:0.2em 0.7em;">{h}</th>' for h in head) + "</tr>\n"
    for r in rows: s += "<tr>" + "".join(f'<td style="padding:0.2em 0.7em; text-align:center;">{c}</td>' for c in r) + "</tr>\n"
    return s + "</table>"
def IMG(v): return f'<p style="text-align:center;">${v}</p>'

# images: (file, variable, description)
I_POV = ("medianHHIncomePoverty.png","incpov","Scatterplot of median household income (vertical axis, $0 to $120k) against poverty rate (horizontal axis, 0% to 50%) for US counties, with a dashed curve fit to the data. Income falls steeply as poverty rises from 0% to about 20%, then levels off.")
I_DOT = ("loan_int_rate_dot_plot.png","dotplot","Dot plot of interest_rate for the 50 loans (5% to 27%), with the mean marked by a red triangle near 11.6%.")
I_STK = ("loan_int_rate_dot_plot_stacked.png","stacked","Stacked dot plot of interest_rate for the 50 loans, rounded to the nearest percent; most dots are between 5% and 13%, with a few between 15% and 21% and two near 25% to 26%. The mean is marked by a red triangle.")
I_HIST = ("loan50IntRateHist.png","hist","Histogram of interest_rate for the 50 loans with bins of width 2.5%: counts 11, 15, 8, 4, 5, 4, 1, 1, 1 from 5% to 27.5%.")
I_SD = ("severalDiffDistWithSdOf1.png","threedist","Three distributions stacked top to bottom, each with mean 0 and standard deviation 1: top, two spikes at -1 and 1; middle, a symmetric bell shape; bottom, a unimodal shape with a long right tail.")
I_BOX = ("loan_int_rate_box_plot_layout.png","boxplot","Vertical dot plot of the 50 interest rates beside a labeled box plot: lower whisker about 5.3%, Q1 about 8%, median about 10%, Q3 about 14%, upper whisker about 21.5%, and two suspected outliers near 25% and 26%.")
I_POP = ("county_pop_transformed_i.png","pophist","Histogram of the populations of all US counties (0 to 10 million): nearly all of the roughly 3,000 counties fall in the left-most bin.")
I_LOG = ("county_pop_transformed_log.png","loghist","Histogram of log base 10 of county populations: roughly symmetric, centered near 4.5 (about 30,000 people).")
I_PMAP = ("countyPovertyMap.png","povmap","Intensity map of the poverty rate (percent) for US counties; darker colors show higher poverty.")
I_UMAP = ("countyUnemploymentRateMap.png","unempmap","Intensity map of the unemployment rate (percent) for US counties; darker colors show higher unemployment.")
I_IMAP = ("countyMedIncomeMap.png","incmap","Intensity map of median household income ($1000s) for US counties; darker colors show higher income.")
I_SEG = ("loan_app_type_home_seg_bar.png","segbar","Stacked bar plot of homeownership (rent, mortgage, own), each bar divided into individual and joint applications.")
I_SBS = ("loan_app_type_home_sbs_bar.png","sbsbar","Side-by-side bar plot: for each homeownership level (rent, mortgage, own), one bar for individual and one for joint applications.")
I_STD = ("loan_app_type_home_seg_bar_standardized.png","stdbar","Standardized stacked bar plot: each homeownership bar has height 1, split into the proportions of individual and joint applications.")
I_INC = ("countyIncomeSplitByPopGain.png","incsplit","Left: side-by-side box plots of county median household income for counties with a population gain (median about $53k) and no gain (median about $45k). Right: hollow histograms of the same two groups; both are unimodal and right skewed, with the gain group shifted to the right.")
I_MAL = ("malaria_rand_dot_plot.png","maldot","Stacked dot plot of 100 simulated differences in infection rates (control minus treatment), centered near 0, with values from about -0.55 to 0.64; only 2 dots are at 0.64.")

LOAN_FIRST = "The <code>loan50</code> data set has the interest rates of 50 loans; the first three are 10.90%, 9.92%, and 26.30%, and the last is 6.08%."
# ======================= 2.1 =======================
S = "2.1"
write(S,"example_2.1_income_vs_poverty.txt","Example 2.1, Median household income vs. poverty rate",E,
"- Two parts, equally weighted: linear or nonlinear (drop-down) and the\n  description of the trend (multiple choice, from the plot).","choices,choices",
sel(0,'array("nonlinear (curved)","linear")',0)
+ mc(1,["Income tends to decrease as the poverty rate increases, falling steeply at first and then leveling off.",
        "Income tends to increase as the poverty rate increases.",
        "Income decreases at a constant rate as the poverty rate increases.",
        "There is no relationship between income and poverty rate."],0),
"<p>The plot below shows median household income against the poverty rate for 3,142 counties. A statistical model has been fit to the data and is shown as a dashed line.</p>\n"+IMG("incpov")+"""
<p>Is the relationship linear or nonlinear? [AB0]</p>

<p>Which best describes the relationship?<br/>[AB1]</p>""",
"<p>The relationship is evidently nonlinear, as highlighted by the dashed line. This is different from previous scatterplots we&rsquo;ve seen, which show relationships that do not show much, if any, curvature in the trend. Counties with higher poverty rates tend to have lower median household income, with the decrease leveling off at higher poverty rates.</p>",
images=[I_POV])

write(S,"guided_practice_2.2_what_scatterplots_reveal.txt","Guided Practice 2.2, What scatterplots reveal",G,
"- One multiple-choice part with five choices.","choices",
mc(0,["They give a case-by-case view of two numerical variables, which helps us quickly spot associations, whether simple trends or more complex relationships.",
      "They show the distribution of a single categorical variable.",
      "They prove that one variable causes changes in the other.",
      "They show only the mean of each variable.",
      "They are only useful when the relationship is linear."],0),
"<p>A scatterplot provides a case-by-case view of data for two numerical variables, where each point represents a single case.</p>\n\n<p>What do scatterplots reveal about the data, and how are they useful?<br/>[AB0]</p>",
"<p>Answers may vary. Scatterplots are helpful in quickly spotting associations relating variables, whether those associations come in the form of simple trends or whether those relationships are more complex.</p>")

write(S,"guided_practice_2.3_horseshoe_association.txt","Guided Practice 2.3, A horseshoe-shaped association",G,
"- One multiple-choice part with five choices (students recognize the\n  book's example instead of inventing one; the wrong answers all have\n  steadily increasing relationships).","choices",
mc(0,["Health (vertical axis) and daily water consumption (horizontal axis)",
      "Total cost (vertical axis) and number of identical items bought (horizontal axis)",
      "Temperature in degrees Fahrenheit (vertical axis) and in degrees Celsius (horizontal axis)",
      "Distance traveled (vertical axis) and time spent driving at a constant speed (horizontal axis)",
      "Adult height (vertical axis) and shoe size (horizontal axis)"],0),
"<p>Which pair of variables would most likely have a horseshoe-shaped association (`nn` or &#8994;) in a scatterplot?<br/>[AB0]</p>",
"<p>Consider the case where your vertical axis represents something &ldquo;good&rdquo; and your horizontal axis represents something that is only good in moderation. Health and water consumption fit this description: we require some water to survive, but consume too much and it becomes toxic and can kill a person. The other pairs all increase together steadily.</p>")

write(S,"guided_practice_2.4_meaning_of_x_i.txt","Guided Practice 2.4, What x₁, x₂ and xᵢ represent",G,
"- Three parts, equally weighted: what x₁ is (multiple choice), the value\n  of x₂ (within 0.01), and what xᵢ means (multiple choice).","choices,number,choices",
mc(0,["The interest rate of the first loan in the sample, 10.90%","The mean interest rate of the sample","The number of loans in the sample","The smallest interest rate in the sample"],0)
+ num(1,9.92,0.01)
+ mc(2,["The interest rate of the i-th loan in the data set","The i-th smallest interest rate","The mean of the first i interest rates","The number of loans with interest rate i%"],0),
"<p>"+LOAN_FIRST+" The sample mean is</p>\n<p style=\"text-align:center;\">`bar(x) = (x_1 + x_2 + cdots + x_n)/n = (10.90% + 9.92% + 26.30% + cdots + 6.08%)/50 = 11.57%`</p>"+"""

<p>What does `x_1` correspond to?<br/>[AB0]</p>

<p>What is the value of `x_2` (in percent)? [AB1]</p>

<p>What might `x_i` represent in general?<br/>[AB2]</p>""",
"<p>`x_1` corresponds to the interest rate for the first loan in the sample (10.90%), `x_2` to the second loan&rsquo;s interest rate (9.92%), and `x_i` corresponds to the interest rate for the `i^(th)` loan in the data set. For example, if `i = 4`, then we&rsquo;re examining `x_4`, which refers to the fourth observation in the data set.</p>")

write(S,"guided_practice_2.5_sample_size_n.txt","Guided Practice 2.5, The sample size n",G,"- One part (exact).","number",exact(0,50),
"<p>"+LOAN_FIRST+" The mean is computed as `bar(x) = (x_1 + x_2 + cdots + x_n)/n`.</p>\n\n<p>What was `n` in this sample of loans? [AB0]</p>",
"<p>The sample size was `n = 50`.</p>")

write(S,"example_2.6_estimate_population_mean.txt","Example 2.6, Estimating the population mean interest rate",E,
"- Three parts, equally weighted: the estimate of μ (within 0.01), the\n  symbol for that estimate (drop-down), and the effect of sample size\n  (multiple choice).","number,choices,choices",
num(0,11.57,0.01) + sel(1,'array("x̄","μ","s","n")',0)
+ mc(2,["Point estimates based on larger samples tend to be more accurate.","Point estimates based on smaller samples tend to be more accurate.","The sample size does not affect accuracy.","A sample mean is always exactly equal to the population mean."],0),
"<p>The <code>loan50</code> data set is a sample from a larger population of loans made through Lending Club. The mean interest rate of the 50 loans in the sample is 11.57%. The population mean has a special label, `mu` (here `mu_x`), and it is often too expensive to measure precisely.</p>"+"""

<p>Based on the sample of 50 loans, what would be a reasonable estimate of `mu_x`, the mean interest rate for all loans in the full data set (in percent)? [AB0]</p>

<p>This estimate is the sample mean, labeled [AB1].</p>

<p>Which is true about point estimates like this one?<br/>[AB2]</p>""",
"<p>The sample mean, 11.57%, provides a rough estimate of `mu_x`. While it&rsquo;s not perfect, this is our single best guess of the average interest rate of all the loans in the population under study. In Chapter 5 and beyond, we will develop tools to characterize the accuracy of point estimates like the sample mean. As you might have guessed, point estimates based on larger samples tend to be more accurate than those based on smaller samples.</p>")

write(S,"example_2.7_means_for_comparisons.txt","Example 2.7, Using means to make comparisons",E,
"- Four parts, equally weighted: the asthma attacks per patient for each\n  drug (within 0.0001), which drug has fewer per patient (drop-down),\n  and Emilio's hourly earnings (within 0.01).","number,number,choices,number",
num(0,0.4,0.0001)+num(1,0.3,0.0001)+sel(2,'array("the new drug","the standard drug")',1)+num(3,17.60,0.01),
"<p>The mean is useful because it allows us to rescale or standardize a metric into something more easily interpretable and comparable.</p>\n<p><strong>1.</strong> A trial of 1500 adults compares a new drug for asthma attacks with a standard drug:</p>\n"
+T([["Number of patients","500","1000"],["Total asthma attacks","200","300"]],["","New drug","Standard drug"])+"""
<p>Average asthma attacks per patient, new drug: [AB0]</p>
<p>Average asthma attacks per patient, standard drug: [AB1]</p>
<p>Which drug has the lower average number of attacks per patient? [AB2]</p>

<p><strong>2.</strong> Emilio opened a food truck where he sells burritos. Over the last 3 months, he made $11,000 while working 625 hours. What were his average hourly earnings, in dollars? [AB3]</p>""",
"<p>1. Comparing the raw counts of 200 to 300 asthma attacks would make it appear that the new drug is better, but this is an artifact of the imbalanced group sizes. Instead, we should look at the average number of asthma attacks per patient in each group: new drug `200/500 = 0.4`, standard drug `300/1000 = 0.3`. The standard drug has a lower average number of asthma attacks per patient than the average in the treatment group.</p>\n<p>2. `($11000)/(625 text( hours)) = $17.60` per hour. By knowing his average hourly wage, Emilio now has put his earnings into a standard unit that is easier to compare with many other jobs that he might consider.</p>")

write(S,"example_2.8_weighted_mean_income.txt","Example 2.8, Average income per person: a weighted mean",E,
"- Two parts, equally weighted: the better approach (multiple choice)\n  and its name (drop-down).","choices,choices",
mc(0,["Compute each county's total income, add up all the counties' totals, and divide by the number of people in all the counties.",
      "Take the simple mean of the per capita incomes of the 3,142 counties.",
      "Take the median of the per capita incomes of the 3,142 counties.",
      "Average the per capita incomes of only the largest counties."],0)
+ sel(1,'array("a weighted mean","a median","a robust statistic","a standard deviation")',0),
"<p>Suppose we want to compute the average income per person in the US. We might first think to take the mean of the per capita incomes across the 3,142 counties in the county data set, but counties range from about 5,000 to 5,000,000 residents.</p>\n\n<p>What would be a better approach?<br/>[AB0]</p>\n\n<p>This approach is called [AB1].</p>",
"<p>The county data set is special in that each county actually represents many individual people. If we were to simply average across the income variable, we would be treating counties with 5,000 and 5,000,000 residents equally in the calculations. Instead, we should compute the total income for each county, add up all the counties&rsquo; totals, and then divide by the number of people in all the counties. If we completed these steps with the county data, we would find that the per capita income for the US is $30,861. Had we computed the simple mean of per capita income across counties, the result would have been just $26,093! This is called a weighted mean.</p>")

write(S,"guided_practice_2.9_skew_in_dot_plots.txt","Guided Practice 2.9, Seeing skew in dot plots and histograms",G,
"- Two parts, equally weighted: the direction of skew and the least\n  useful plot for seeing it (drop-downs).","choices,choices",
sel(0,'array("right skewed","left skewed","symmetric")',0)+sel(1,'array("the (flat) dot plot","the stacked dot plot","the histogram")',0),
"<p>The interest rates of the 50 loans in <code>loan50</code> are shown three ways: a dot plot, a stacked dot plot (rates rounded to the nearest percent), and a histogram.</p>\n"+IMG("dotplot")+"\n"+IMG("stacked")+"\n"+IMG("hist")+"""

<p>What is the skew of the data? [AB0]</p>

<p>Which plot is least useful for seeing the skew? [AB1]</p>""",
"<p>The skew is visible in all three plots, though the flat dot plot is the least useful. The stacked dot plot and histogram are helpful visualizations for identifying skew. The data trail off to the right, so the distribution is right skewed.</p>",
images=[I_DOT,I_STK,I_HIST])

write(S,"guided_practice_2.10_dot_plots_vs_histogram.txt","Guided Practice 2.10, What dot plots show that histograms don't",G,
"- One multiple-choice part.","choices",
mc(0,["The interest rates for individual loans","The number of loans in each bin","The shape of the distribution","Whether the data are skewed"],0),
IMG("dotplot")+"\n"+IMG("hist")+"\n\n<p>Besides the mean (since it was labeled), what can you see in the dot plot that you cannot see in the histogram?<br/>[AB0]</p>",
"<p>The interest rates for individual loans.</p>",images=[I_DOT,I_HIST])

MODES='array("unimodal","bimodal","multimodal")'
write(S,"example_2.11_modality_of_interest_rates.txt","Example 2.11, How many modes?",E,"- One drop-down part.","choices",sel(0,MODES,0),
"<p>A mode is represented by a prominent peak in a distribution. Distributions with one, two, or more than two prominent peaks are called unimodal, bimodal, and multimodal.</p>\n"+IMG("hist")+"\n\n<p>The histogram of interest rates reveals only one prominent mode. Is the distribution unimodal, bimodal, or multimodal? [AB0]</p>",
"<p>Unimodal. Remember that uni stands for 1 (think unicycles). Similarly, bi stands for 2 (think bicycles). We&rsquo;re hoping a multicycle will be invented to complete this analogy.</p>",images=[I_HIST])

write(S,"guided_practice_2.12_heights_students_teachers.txt","Guided Practice 2.12, Heights of students and teachers",G,
"- Two parts, equally weighted: the modality (drop-down) and the reason\n  (multiple choice).","choices,choices",
sel(0,MODES,1)+mc(1,["There are two groups with different typical heights: young students and adult teachers.","Heights are always bimodal.","Heights are measured in two units.","There are more students than teachers."],0),
"<p>Height measurements of young students and adult teachers at a K&ndash;3 elementary school were taken.</p>\n\n<p>How many modes would you expect in this height data set? [AB0]</p>\n\n<p>Why?<br/>[AB1]</p>",
"<p>There might be two height groups visible in the data set: one of the students and one of the adults. That is, the data are probably bimodal.</p>")

SHP='array("unimodal and symmetric","unimodal and right skewed","unimodal and left skewed","bimodal")'
write(S,"guided_practice_2.13_why_describe_shape.txt","Guided Practice 2.13, Why describe the shape of a distribution?",G,
"- Four parts, equally weighted: the shape of each of the three\n  distributions (same drop-down, not shuffled) and why a description\n  of shape matters (multiple choice).","choices,choices,choices,choices",
sel(0,SHP,3)+sel(1,SHP,0)+sel(2,SHP,1)
+ mc(3,["They have the same mean and standard deviation but look very different, so center and variability alone don't describe a distribution.","They have different means, so the shape is not needed.","They have different standard deviations, so the shape is not needed.","The shape tells us the mean and standard deviation."],0),
"<p>A good description of the shape of a distribution should include modality and whether the distribution is symmetric or skewed to one side. The three distributions below all have mean `mu = 0` and standard deviation `sigma = 1`.</p>\n"+IMG("threedist")+"""

<p>Top distribution: [AB0]</p>
<p>Middle distribution: [AB1]</p>
<p>Bottom distribution: [AB2]</p>

<p>Why is a description of shape important?<br/>[AB3]</p>""",
"<p>The figure shows three distributions that look quite different, but all have the same mean, variance, and standard deviation. Using modality, we can distinguish between the first plot (bimodal) and the last two (unimodal). Using skewness, we can distinguish between the last plot (right skewed) and the first two. While a picture, like a histogram, tells a more complete story, we can use modality and shape (symmetry/skew) to characterize basic information about a distribution.</p>",images=[I_SD])

write(S,"example_2.14_describe_interest_rate_distribution.txt","Example 2.14, Describing the interest rate distribution",E,
"- Four parts, equally weighted: the shape (drop-down), the interval\n  within one standard deviation of the mean (each bound within 0.01),\n  and the unusual cases (drop-down).","choices,number,number,choices",
sel(0,SHP,1)+num(1,6.52,0.01)+num(2,16.62,0.01)
+ sel(3,'array("a few loans with rates above 20%","a few loans with rates below 5%","no unusual cases")',0),
"<p>The histogram shows the interest rates of the 50 loans in <code>loan50</code>. The mean is 11.57% and the standard deviation is 5.05%. A description of a distribution should include its center, variability, and shape, placed in context, and should note any especially unusual cases.</p>\n"+IMG("hist")+"""

<p>Shape: [AB0]</p>

<p>Most rates fall within one standard deviation of the mean, that is, between [AB1]% and [AB2]%.</p>

<p>Especially unusual cases: [AB3]</p>""",
"<p>The distribution of interest rates is unimodal and skewed to the high end. Many of the rates fall near the mean at 11.57%, and most fall within one standard deviation (5.05%) of the mean, between `11.57 - 5.05 = 6.52`% and `11.57 + 5.05 = 16.62`%. There are a few exceptionally large interest rates in the sample that are above 20%.</p>",images=[I_HIST])

write(S,"guided_practice_2.15_percent_between_quartiles.txt","Guided Practice 2.15, Percent of data between the quartiles and the median",G,
"- Two parts, equally weighted (exact).","number,number",exact(0,25)+exact(1,25),
"<p>The first quartile `Q_1` is the 25th percentile, the median is the 50th percentile, and the third quartile `Q_3` is the 75th percentile.</p>\n\n<p>What percent of the data fall between `Q_1` and the median? [AB0]%</p>\n\n<p>What percent is between the median and `Q_3`? [AB1]%</p>",
"<p>Since `Q_1` and `Q_3` capture the middle 50% of the data and the median splits the data in the middle, 25% of the data fall between `Q_1` and the median, and another 25% falls between the median and `Q_3`.</p>")

write(S,"guided_practice_2.16_estimate_quartiles_from_box_plot.txt","Guided Practice 2.16, Estimating the quartiles from a box plot",G,
"- Three parts, equally weighted: visual estimates of Q1, Q3 and the IQR.\n  The key is the true values (7.96, 13.72, 5.76); estimates are\n  accepted within 0.5 for the quartiles and 0.75 for the IQR, so the\n  book's visual estimates (8, 14, 6) are accepted.","number,number,number",
num(0,7.96,0.5,"about 8 (true value 7.96)")+num(1,13.72,0.5,"about 14 (true value 13.72)")+num(2,5.76,0.75,"about 6 (true value 5.76)"),
"<p>The plot shows a vertical dot plot of the interest rates of the 50 loans next to a labeled box plot.</p>\n"+IMG("boxplot")+"""

<p>Estimate `Q_1` (in percent): [AB0]</p>
<p>Estimate `Q_3` (in percent): [AB1]</p>
<p>Estimate the IQR (in percent): [AB2]</p>""",
"<p>These visual estimates will vary a little from one person to the next: `Q_1 = 8`%, `Q_3 = 14`%, `IQR = Q_3 - Q_1 = 6`%. (The true values: `Q_1 = 7.96`%, `Q_3 = 13.72`%, `IQR = 5.76`%.)</p>",images=[I_BOX])

ROB = T([["original interest_rate data","9.93%","5.76%","11.57%","5.05%"],["move 26.3% &rarr; 15%","9.93%","5.76%","11.34%","4.61%"],["move 26.3% &rarr; 35%","9.93%","5.76%","11.74%","5.68%"]],["scenario","median","IQR","`bar(x)`","`s`"])
write(S,"guided_practice_2.17_which_affected_by_extremes.txt","Guided Practice 2.17, Which statistics are affected by extreme observations?",G,
"- Two parts, equally weighted (drop-downs).","choices,choices",
sel(0,'array("the mean","the median")',0)+sel(1,'array("the standard deviation","the IQR")',0),
"<p>The table shows how summary statistics of the interest rates change if the largest observation, 26.3%, had instead been 15% or 35%.</p>\n"+ROB+"""

<p>Which is more affected by extreme observations? [AB0]</p>

<p>Which is more affected by extreme observations? [AB1]</p>""",
"<p>(a) The mean is affected more. (b) The standard deviation is affected more. The median and IQR are called robust statistics because extreme observations have little effect on their values; the mean and standard deviation are more heavily influenced by changes in extreme observations.</p>")

write(S,"example_2.18_why_median_iqr_stable.txt","Example 2.18, Why the median and IQR didn't change",E,
"- Two parts, equally weighted: the reason (multiple choice) and the\n  name for such statistics (drop-down).","choices,choices",
mc(0,["The median and IQR depend only on values near Q1, the median, and Q3, and those values were the same in all three data sets.",
      "The median and IQR are always equal to each other.",
      "Changing one observation never changes any statistic.",
      "The median and IQR ignore the largest half of the data."],0)
+ sel(1,'array("robust statistics","weighted means","outliers","modes")',0),
ROB+"\n<p>The median and IQR did not change under the three scenarios.</p>\n\n<p>Why might this be the case?<br/>[AB0]</p>\n\n<p>Statistics like the median and IQR, which extreme observations have little effect on, are called [AB1].</p>",
"<p>The median and IQR are only sensitive to numbers near `Q_1`, the median, and `Q_3`. Since values in these regions are stable in the three data sets, the median and IQR estimates are also stable. They are called robust statistics.</p>")

MM='array("the mean","the median")'
write(S,"guided_practice_2.19_mean_or_median_loan_size.txt","Guided Practice 2.19, Mean or median for loan amounts?",G,
"- Two parts, equally weighted (drop-downs). The book says answers will\n  vary and gives one goal for each, so each part names a goal.","choices,choices",
sel(0,MM,1)+sel(1,MM,0),
"<p>The distribution of loan amounts in the <code>loan50</code> data set is right skewed, with a few large loans lingering out into the right tail.</p>\n\n<p>To understand what a typical individual loan looks like, which is more useful? [AB0]</p>\n\n<p>To understand something that scales, such as the total amount of money needed on hand to offer 1,000 loans, which is more useful? [AB1]</p>",
"<p>Answers will vary! If we&rsquo;re looking to simply understand what a typical individual loan looks like, the median is probably more useful. However, if the goal is to understand something that scales well, such as the total amount of money we might need to have on hand if we were to offer 1,000 loans, then the mean would be more useful.</p>")

write(S,"example_2.20_extremely_skewed_histogram.txt","Example 2.20, An extremely skewed histogram",E,
"- Two parts, equally weighted: what isn't useful (multiple choice) and\n  the remedy the section introduces next (drop-down).","choices,choices",
mc(0,["Nearly all of the data fall into the left-most bin, so the extreme skew hides potentially interesting details.","The histogram has too many bins.","The histogram shows the data are symmetric.","The populations are not numerical data."],0)
+ sel(1,'array("transform the data (for example, take the logarithm)","remove the largest counties","use a pie chart","compute the mean instead")',0),
"<p>The histogram below shows the populations of all US counties.</p>\n"+IMG("pophist")+"\n\n<p>What isn&rsquo;t useful about this plot?<br/>[AB0]</p>\n\n<p>A standard fix for strongly right skewed data like these is to [AB1].</p>",
"<p>Nearly all of the data fall into the left-most bin, and the extreme skew obscures many of the potentially interesting details in the data.</p>\n<p>A transformation is a rescaling of the data using a function. A plot of the logarithm (base 10) of county populations is symmetric, and any potential outliers appear much less extreme than in the original data set:</p>\n"+IMG("loghist"),
images=[I_POP,I_LOG])

write(S,"example_2.21_poverty_and_unemployment_maps.txt","Example 2.21, Poverty and unemployment intensity maps",E,
"- Three parts, equally weighted, from the book's solution: a region with\n  high poverty (multiple choice), how the maps compare (drop-down), and\n  what the higher poverty rates suggest (multiple choice).","choices,choices,choices",
mc(0,["The deep South","New England","The Pacific Northwest","The upper Midwest"],0)
+ sel(1,'array("they show similar patterns","they show opposite patterns","they show no relationship")',0)
+ mc(2,["Poverty rates are much higher than unemployment rates, so many people who are working still are not earning enough to break out of poverty.","Unemployment rates are higher than poverty rates everywhere.","Poverty and unemployment rates are exactly equal.","Poverty is unrelated to employment."],0),
"<p>Intensity maps use colors to show higher and lower values of a variable for geographic data. Below are maps of the poverty rate and the unemployment rate (both in percent) for US counties.</p>\n"+IMG("povmap")+"\n"+IMG("unempmap")+"""

<p>Which region shows notably high poverty rates?<br/>[AB0]</p>

<p>Comparing the two maps, [AB1].</p>

<p>Comparing the values of the two rates, what stands out?<br/>[AB2]</p>""",
"<p>Poverty rates are evidently higher in a few locations. Notably, the deep south shows higher poverty rates, as does much of Arizona and New Mexico. High poverty rates are evident in the Mississippi flood plains a little north of New Orleans and also in a large section of Kentucky.</p>\n<p>The unemployment rate follows similar trends, and we can see correspondence between the two variables. In fact, it makes sense for higher rates of unemployment to be closely related to poverty rates. One observation that stands out when comparing the two maps: the poverty rate is much higher than the unemployment rate, meaning while many people may be working, they are not making enough to break out of poverty.</p>",
images=[I_PMAP,I_UMAP])

write(S,"guided_practice_2.22_median_income_map.txt","Guided Practice 2.22, The median household income map",G,
"- One multiple-choice part (the book says answers will vary; the key is\n  the feature its answer points out).","choices",
mc(0,["Higher-income (darker) areas tend to correspond to metropolitan areas, though there are several exceptions.","Income is the same in every county.","The highest incomes are in the most rural counties.","Income is highest in the deep South."],0),
"<p>Below is an intensity map of median household income (in $1000s) for US counties.</p>\n"+IMG("incmap")+"\n\n<p>What interesting feature is evident in the map?<br/>[AB0]</p>",
"<p>Note: answers will vary. There is some correspondence between high earning and metropolitan areas, where we can see darker spots (higher median household income), though there are several exceptions. You might look for large cities you are familiar with and try to spot them on the map as dark spots.</p>",images=[I_IMAP])

items21 = [("Example 2.1","Income vs. poverty: nonlinear"),("Guided Practice 2.2","What scatterplots reveal"),("Guided Practice 2.3","A horseshoe-shaped association"),
 ("Guided Practice 2.4","What x1, x2, xi represent"),("Guided Practice 2.5","The sample size n"),("Example 2.6","Estimating the population mean"),
 ("Example 2.7","Means for comparisons (asthma, food truck)"),("Example 2.8","Weighted mean income"),("Guided Practice 2.9","Skew in dot plots vs. histogram"),
 ("Guided Practice 2.10","What dot plots show"),("Example 2.11","Unimodal, bimodal, multimodal?"),("Guided Practice 2.12","Heights of students and teachers"),
 ("Guided Practice 2.13","Why describe shape"),("Example 2.14","Describing the interest rate distribution"),("Guided Practice 2.15","Percent between quartiles"),
 ("Guided Practice 2.16","Quartiles from a box plot"),("Guided Practice 2.17","Mean/median, SD/IQR and extremes"),("Example 2.18","Why the median and IQR are robust"),
 ("Guided Practice 2.19","Mean or median for loan amounts"),("Example 2.20","An extremely skewed histogram (special topic)"),("Example 2.21","Poverty and unemployment maps (special topic)"),
 ("Guided Practice 2.22","Median income map (special topic)")]
setup(S,"Examining numerical data","ch_summarizing_data/HTML/2-1-examining-numerical-data.html",items21,
"""This is a heavy section (22 items), so here is a suggested CORE assignment
of 13 items; the other 9 work as extra reading/practice.

  CORE:  Example 2.1, GP 2.4, Example 2.6, Example 2.7, GP 2.9,
         Example 2.11, GP 2.12, Example 2.14, GP 2.16, GP 2.17,
         Example 2.18, GP 2.19, Example 2.20
  EXTRA: GP 2.2, GP 2.3, GP 2.5, Example 2.8, GP 2.10, GP 2.13,
         GP 2.15, Example 2.21, GP 2.22

Alternatively, split it in two at Section 2.1.5: Part A = items 1-14,
Part B = items 15-22. Images: each question's file lists its images,
all in this folder.""",software=False)

# ======================= 2.2 =======================
S = "2.2"
CT = T([["individual","3496","3839","1170","8505"],["joint","362","950","183","1495"],["Total","3858","4789","1353","10000"]],["app_type","rent","mortgage","own","Total"])
ROWP = T([["individual","0.411","0.451","0.138","1.000"],["joint","0.242","0.635","0.122","1.000"],["Total","0.386","0.479","0.135","1.000"]],["","rent","mortgage","own","Total"])
COLP = T([["individual","0.906","0.802","0.865","0.851"],["joint","0.094","0.198","0.135","0.150"],["Total","1.000","1.000","1.000","1.000"]],["","rent","mortgage","own","Total"])
CTX = ("<p>The <code>loans</code> data set contains 10,000 loans made through Lending Club. The contingency table summarizes <code>app_type</code> (individual or joint application) and <code>homeownership</code> (rent, mortgage, or own):</p>\n"
       + CT + "\n<p><strong>Row proportions</strong> (each count divided by its row total):</p>\n" + ROWP
       + "\n<p><strong>Column proportions</strong> (each count divided by its column total):</p>\n" + COLP)
write(S,"guided_practice_2.23_row_and_column_proportions.txt","Guided Practice 2.23, Interpreting row and column proportions",G,
"- Two parts, equally weighted, multiple choice (the same four choices,\n  so students must tell row and column proportions apart).","choices,choices",
mc(0,["The proportion of individual applicants who have a mortgage","The proportion of applicants with a mortgage who applied as individuals","The proportion of all 10,000 loans that are individual applications with a mortgage","The proportion of all applicants who have a mortgage"],0)
+ mc(1,["The proportion of individual applicants who have a mortgage","The proportion of applicants with a mortgage who applied as individuals","The proportion of all 10,000 loans that are individual applications with a mortgage","The proportion of all applicants who have a mortgage"],1),
CTX+"\n\n<p>What does 0.451 represent in the row proportions table?<br/>[AB0]</p>\n\n<p>What does 0.802 represent in the column proportions table?<br/>[AB1]</p>",
"<p>(a) 0.451 represents the proportion of individual applicants who have a mortgage. (b) 0.802 represents the fraction of applicants with mortgages who applied as individuals.</p>")

write(S,"guided_practice_2.24_more_row_and_column_proportions.txt","Guided Practice 2.24, More row and column proportions",G,
"- Two parts, equally weighted, multiple choice (the same four choices).","choices,choices",
mc(0,["The proportion of joint applicants who own their home","The proportion of home owners who applied jointly","The proportion of all 10,000 loans that are joint applications by home owners","The proportion of all applicants who own their home"],0)
+ mc(1,["The proportion of joint applicants who own their home","The proportion of home owners who applied jointly","The proportion of all 10,000 loans that are joint applications by home owners","The proportion of all applicants who own their home"],1),
CTX+"\n\n<p>What does 0.122 at the intersection of joint and own represent in the row proportions table?<br/>[AB0]</p>\n\n<p>What does 0.135 at the intersection of joint and own represent in the column proportions table?<br/>[AB1]</p>",
"<p>(a) 0.122 represents the fraction of joint borrowers who own their home. (b) 0.135 represents the home-owning borrowers who had a joint application for the loan.</p>")

SPAM = T([["spam","209","158","367"],["not spam","986","2568","3554"],["Total","1195","2726","3921"]],["","text","HTML","Total"])
write(S,"example_2.25_spam_and_email_format.txt","Example 2.25, Spam and email format: row or column proportions?",E,
"- Four parts, equally weighted: row or column proportions (drop-down),\n  the proportion of spam for each format (four decimal places, within\n  0.0001; the book gives 17.5% and 5.8%), and which format has more\n  spam (drop-down).","choices,number,number,choices",
"$a = 209/1195\n$b = 158/2726\n$da = prettyreal($a,4,\"\")\n$db = prettyreal($b,4,\"\")\n"+sel(0,'array("column proportions","row proportions")',0)+num(1,"$a",0.0001,"`209/1195 ~~ $da`")+num(2,"$b",0.0001,"`158/2726 ~~ $db`")+sel(3,'array("plain text emails","HTML emails")',0),
"<p>Data scientists use statistics to filter spam from incoming email messages. One characteristic of an email is its format: whether or not it has any HTML content, such as bolded text. The table summarizes email format and spam status for 3,921 emails.</p>\n"+SPAM+"""

<p>Which would be more helpful to someone hoping to classify email as spam or regular email: row or column proportions? [AB0]</p>

<p>Proportion of plain text emails that are spam (four decimal places): [AB1]</p>

<p>Proportion of HTML emails that are spam (four decimal places): [AB2]</p>

<p>Which format has a higher fraction of spam? [AB3]</p>""",
"<p>A data scientist would be interested in how the proportion of spam changes within each email format. This corresponds to column proportions: the proportion of spam in plain text emails and the proportion of spam in HTML emails.</p>\n<p>If we generate the column proportions, we can see that a higher fraction of plain text emails are spam (`209/1195 ~~ $da`, about 17.5%) than compared to HTML emails (`158/2726 ~~ $db`, about 5.8%). This information on its own is insufficient to classify an email as spam or not spam, as over 80% of plain text emails are not spam. Yet, when we carefully combine this information with many other characteristics, we stand a reasonable chance of being able to classify some emails as spam or not spam with confidence.</p>")

write(S,"example_2.26_row_vs_column_for_loans.txt","Example 2.26, Row or column proportions for the loans table?",E,
"- Two parts, equally weighted: whether either table is obviously more\n  useful (multiple choice) and which variable to condition on\n  (drop-down).","choices,choices",
mc(0,["Neither is obviously more useful, since app_type and homeownership don't have a clear explanatory-response relationship.","Row proportions are always more useful.","Column proportions are always more useful.","Neither is useful, since the variables are categorical."],0)
+ sel(1,'array("the explanatory variable","the response variable","the variable with more levels")',0),
CTX+"\n\n<p>In the spam example, the email format was a possible explanatory variable for whether a message was spam, so column proportions were more useful. For the loans tables above, is there an obvious scenario where one is more useful than the other?<br/>[AB0]</p>\n\n<p>Usually it is most useful to &ldquo;condition&rdquo; on [AB1].</p>",
"<p>None that we thought were obvious! What is distinct about app_type and homeownership vs the email example is that these two variables don&rsquo;t have a clear explanatory-response variable relationship that we might hypothesize (see Section 1.2.4 for these terms). Usually it is most useful to &ldquo;condition&rdquo; on the explanatory variable. For instance, in the email example, the email format was seen as a possible explanatory variable of whether the message was spam, so we would find it more interesting to compute the relative frequencies (proportions) for each email format.</p>")

BP='array("stacked bar plot","side-by-side bar plot","standardized stacked bar plot")'
write(S,"example_2.27_which_bar_plot.txt","Example 2.27, Stacked, side-by-side, or standardized bar plots?",E,
"- Four parts, equally weighted: match three situations to a plot type\n  (same drop-down, not shuffled), and the main downside of the\n  standardized version (multiple choice).","choices,choices,choices,choices",
sel(0,BP,0)+sel(1,BP,1)+sel(2,BP,2)
+ mc(3,["We lose all sense of how many cases each bar represents.","It cannot show more than two groups.","It hides the proportions in each group.","It requires a lot of horizontal space."],0),
"<p>Three bar plots of <code>homeownership</code> and <code>app_type</code> are shown: (a) a stacked bar plot, (b) a side-by-side bar plot, and (c) a standardized stacked bar plot.</p>\n"+IMG("segbar")+"\n"+IMG("sbsbar")+"\n"+IMG("stdbar")+"""

<p>It is reasonable to treat one variable as explanatory and the other as the response: [AB0]</p>

<p>There is no clear explanatory variable, and you want to easily see the number of cases in each of the six group combinations: [AB1]</p>

<p>The primary variable&rsquo;s groups are very different in size, and you want to check for an association: [AB2]</p>

<p>What is the major downside of the standardized stacked bar plot?<br/>[AB3]</p>""",
"<p>The stacked bar plot is most useful when it&rsquo;s reasonable to assign one variable as the explanatory variable and the other variable as the response, since we are effectively grouping by one variable first and then breaking it down by the others.</p>\n<p>Side-by-side bar plots are more agnostic in their display about which variable, if any, represents the explanatory and which the response variable. It is also easy to discern the number of cases in the six different group combinations. However, one downside is that it tends to require more horizontal space. Additionally, when two groups are of very different sizes, as we see in the own group relative to either of the other two groups, it is difficult to discern if there is an association between the variables.</p>\n<p>The standardized stacked bar plot is helpful if the primary variable in the stacked bar plot is relatively imbalanced, e.g. the own category has only a third of the observations in the mortgage category, making the simple stacked bar plot less useful for checking for an association. The major downside of the standardized version is that we lose all sense of how many cases each of the bars represents.</p>",
images=[I_SEG,I_SBS,I_STD])

write(S,"guided_practice_2.28_compare_incomes_across_groups.txt","Guided Practice 2.28, Comparing county incomes across two groups",G,
"""- Five parts, equally weighted: which group has the higher center
  (drop-down), estimates of each group's median from the box plots,
  which group is more variable (drop-down), and the shape (drop-down).
- NOTE: the book's answer says medians of about $45,000 (gain) and
  $40,000 (no gain), but the figure shows about $53,000 and $45,000.
  The key follows the figure: estimates are accepted within $3,000
  (50-56 and 42-48, in $1000s). The Detailed Solution says so.""","choices,number,number,choices,choices",
sel(0,'array("counties with a population gain","counties with no gain","about the same")',0)+num(1,53,3,"about 53")+num(2,45,3,"about 45")
+ sel(3,'array("counties with a population gain","counties with no gain","about the same")',0)
+ sel(4,'array("both unimodal and right skewed","both unimodal and symmetric","both bimodal","one symmetric and one skewed")',0),
"<p>The plots compare the median household income of US counties that had a population gain from 2010 to 2017 with counties that had no gain: side-by-side box plots on the left and hollow histograms on the right.</p>\n"+IMG("incsplit")+"""

<p>Which group tends to have the higher center? [AB0]</p>

<p>Estimate each group&rsquo;s median from the box plots, in $1000s: gain [AB1] &nbsp; no gain [AB2]</p>

<p>Which group is more variable? [AB3]</p>

<p>Shape: [AB4]</p>""",
"<p>Answers may vary a little. The counties with population gains tend to have higher income (median of about $53,000 in the figure) versus counties without a gain (median of about $45,000). (The book&rsquo;s printed answer gives about $45,000 and $40,000, which does not match the figure.) The variability is also slightly larger for the population gain group, which is evident in its larger IQR. Both distributions show slight to moderate right skew and are unimodal. The box plots indicate there are many observations far above the median in each group, though we should anticipate that many observations will fall beyond the whiskers when examining any data set that contain more than a couple hundred data points.</p>",
images=[I_INC])

PL='array("the side-by-side box plots","the hollow histograms")'
write(S,"guided_practice_2.29_most_useful_plot_components.txt","Guided Practice 2.29, Which plot is most useful for what?",G,
"- Two parts, equally weighted (drop-downs; the book says answers will\n  vary and gives a use for each plot).","choices,choices",sel(0,PL,0)+sel(1,PL,1),
IMG("incsplit")+"\n\n<p>Comparing centers and spreads across the groups is easiest with [AB0].</p>\n\n<p>Seeing distribution shape, skew, and potential anomalies is easiest with [AB1].</p>",
"<p>Answers will vary. The side-by-side box plots are especially useful for comparing centers and spreads, while the hollow histograms are more useful for seeing distribution shape, skew, and potential anomalies.</p>",images=[I_INC])

setup(S,"Considering categorical data","ch_summarizing_data/HTML/2-2-considering-categorical-data.html",
 [("Guided Practice 2.23","Interpreting 0.451 and 0.802"),("Guided Practice 2.24","Interpreting 0.122 and 0.135"),("Example 2.25","Spam: row or column proportions?"),
  ("Example 2.26","Row or column for the loans table?"),("Example 2.27","Which bar plot when?"),("Guided Practice 2.28","Comparing county incomes across groups"),
  ("Guided Practice 2.29","Box plots vs. hollow histograms")],
 "Guided Practice 2.28: the book's printed answer gives medians that don't\nmatch its own figure; the key follows the figure (see that file).", software=False)

# ======================= 2.3 =======================
S = "2.3"
write(S,"example_2.30_apple_products_left_right.txt","Example 2.30, Apple products on the left and right of the room",E,
"- One multiple-choice part.","choices",
mc(0,["No: the proportions would probably be close, but a small difference due to chance is expected.","Yes: the two proportions should be exactly equal.","Yes: any difference proves that seating is related to owning an Apple product.","No: the two proportions are unrelated to the class."],0),
"<p>Suppose your professor splits the students in class into two groups: students on the left and students on the right. If `hat(p)_L` and `hat(p)_R` represent the proportion of students who own an Apple product on the left and right, respectively, would you be surprised if `hat(p)_L` did not exactly equal `hat(p)_R`?<br/>[AB0]</p>",
"<p>While the proportions would probably be close to each other, it would be unusual for them to be exactly the same. We would probably observe a small difference due to chance.</p>")

write(S,"guided_practice_2.31_independence_assumption.txt","Guided Practice 2.31, The independence assumption",G,"- One drop-down part.","choices",
sel(0,'array("the two variables are independent","the two variables are associated","one variable causes the other")',0),
"<p>If we don&rsquo;t think the side of the room a person sits on in class is related to whether the person owns an Apple product, we are assuming that [AB0].</p>",
"<p>We would be assuming that these two variables are independent.</p>")

MAL = T([["vaccine","5","9","14"],["placebo","6","0","6"],["Total","11","9","20"]],["treatment","infection","no infection","Total"])
MCTX = ("<p>In a study of a new malaria vaccine called PfSPZ, volunteer patients were randomized into one of two experiment groups: 14 patients received an experimental vaccine and 6 patients received a placebo vaccine. "
        "Nineteen weeks later, all 20 patients were exposed to a drug-sensitive malaria parasite strain.</p>\n" + MAL)
write(S,"guided_practice_2.32_malaria_study_type.txt","Guided Practice 2.32, Malaria vaccine: observational study or experiment?",G,
"- Two parts, equally weighted: the study type (drop-down) and what can\n  be inferred (multiple choice).","choices,choices",
sel(0,'array("an experiment","an observational study")',0)
+ mc(1,["The results can be used to evaluate a causal relationship between the vaccine and infection.","The results can only show an association, not causation.","Nothing can be inferred because the sample is small.","The results apply to all diseases, not just malaria."],0),
MCTX+"\n\n<p>Is this an observational study or an experiment? [AB0]</p>\n\n<p>What does the study type imply about what can be inferred?<br/>[AB1]</p>",
"<p>The study is an experiment, as patients were randomly assigned an experiment group. Since this is an experiment, the results can be used to evaluate a causal relationship between the malaria vaccine and whether patients showed signs of an infection.</p>")

write(S,"example_2.33_is_the_difference_real.txt","Example 2.33, Malaria vaccine: is the difference real?",E,
"- Four parts, equally weighted: the infection rate in each group and the\n  difference (placebo minus vaccine), all four decimal places within\n  0.0001, and why the difference may not be convincing (multiple\n  choice).","number,number,number,choices",
"$v = 5/14\n$d = 1 - $v\n$dv = prettyreal($v,4,\"\")\n$dd = prettyreal($d,4,\"\")\n"+num(0,"$v",0.0001,"`5/14 ~~ $dv`")+num(1,1,0.0001,"`6/6 = 1`")+num(2,"$d",0.0001,"`1 - $dv ~~ $dd`")
+ mc(3,["Sample data fluctuate, and with such small samples, a large difference might come from random chance alone.","The difference is too small to matter.","The vaccine group was larger, so its rate is automatically lower.","Infection rates can never be compared between groups."],0),
MCTX+"""

<p>Infection rate in the vaccine group (four decimal places): [AB0]</p>

<p>Infection rate in the placebo group: [AB1]</p>

<p>Difference (placebo minus vaccine): [AB2]</p>

<p>Why can&rsquo;t we be sure the difference shows the vaccine works?<br/>[AB3]</p>""",
"<p>The observed infection rates (`5/14 ~~ $dv`, about 35.7%, for the treatment group versus 100% for the control group, a difference of about 64.3%) suggest the vaccine may be effective. However, we cannot be sure if the observed difference represents the vaccine&rsquo;s efficacy or is just from random chance. Generally there is a little bit of fluctuation in sample data, and we wouldn&rsquo;t expect the sample proportions to be exactly equal, even if the truth was that the infection rates were independent of getting the vaccine. Additionally, with such small samples, perhaps it&rsquo;s common to observe such large differences when we randomly split a group due to chance alone!</p>")

SIM = T([["vaccine","7","7","14"],["placebo","4","2","6"],["Total","11","9","20"]],["treatment (simulated)","infection","no infection","Total"])
write(S,"guided_practice_2.34_simulated_difference.txt","Guided Practice 2.34, One simulated difference",G,
"- Two parts, equally weighted: the simulated difference (placebo minus\n  vaccine, four decimal places within 0.0001; the book gives 0.167) and\n  how it compares with 0.643 (drop-down).","number,choices",
"$d = 4/6 - 7/14\n$dd = prettyreal($d,4,\"\")\n"+num(0,"$d",0.0001,"`4/6 - 7/14 ~~ $dd`")+sel(1,'array("much smaller","about the same","much larger")',0),
"<p>To see what differences chance alone produces, suppose the vaccine had no effect: the 11 patients who got infections would have been infected in either group. We write &ldquo;infection&rdquo; on 11 notecards and &ldquo;no infection&rdquo; on 9, shuffle, and deal 14 into a vaccine pile and 6 into a placebo pile. One such simulation gave:</p>\n"+SIM+"""

<p>Difference in infection rates between the simulated groups (placebo minus vaccine): [AB0]</p>

<p>Compared with the observed difference of 64.3% (0.643), this simulated difference is [AB1].</p>""",
"<p>`4/6 - 7/14 ~~ $dd`, or about 16.7% in favor of the vaccine. This difference due to chance is much smaller than the difference observed in the actual groups.</p>")

write(S,"example_2.35_how_often_by_chance.txt","Example 2.35, How often would chance produce a 64.3% difference?",E,
"- Three parts, equally weighted: how often (drop-down), the percent of\n  simulations (exact: 2 of 100), and the conclusion (multiple choice;\n  from the discussion after the example).","choices,number,choices",
sel(0,'array("often","sometimes","rarely","never")',2)+exact(1,2)
+ mc(2,["A difference this large is rare under the independence model, so we reject that model and conclude the vaccine was effective.","A difference this large happens often by chance, so the vaccine had no effect.","The simulation proves the vaccine works in every patient.","We cannot draw any conclusion from a simulation."],0),
"<p>The dot plot shows the differences in infection rates (placebo minus vaccine) from 100 simulations in which the vaccine had no effect (the independence model). In the actual study, the difference was 64.3% (0.643).</p>\n"+IMG("maldot")+"""

<p>How often would you observe a difference of at least 0.643 due to chance alone? [AB0]</p>

<p>In what percent of the simulations was the difference at least 0.643? [AB1]%</p>

<p>Which conclusion does this support?<br/>[AB2]</p>""",
"<p>It appears that a difference of at least 64.3% due to chance alone would only happen about 2% of the time (2 of the 100 simulations). Such a low probability indicates a rare event.</p>\n<p>The difference of 64.3% being a rare event suggests two possible interpretations: either the vaccine has no effect and we just happened to observe a rare difference, or the vaccine has an effect. When we conduct formal studies, we usually reject the notion that we just happened to observe a rare event, so here we would reject the independence model and conclude the vaccine was effective at combatting malaria.</p>",
images=[I_MAL])

setup(S,"Case study: malaria vaccine","ch_summarizing_data/HTML/2-3-case-study-malaria-vaccine.html",
 [("Example 2.30","Apple products, left vs. right"),("Guided Practice 2.31","The independence assumption"),("Guided Practice 2.32","Experiment or observational?"),
  ("Example 2.33","Is the difference real?"),("Guided Practice 2.34","One simulated difference"),("Example 2.35","How often by chance?")],
 "Example 2.35 needs malaria_rand_dot_plot.png.", software=False)
print("done")
