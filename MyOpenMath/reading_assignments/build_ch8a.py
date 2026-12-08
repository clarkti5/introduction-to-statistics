import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oi_reading_lib import setup
from oi_q import Q
E, G, R = "Example", "Guided Practice", "Reading Check"
def T(rows, head=None):
    s = '<table style="border-collapse:collapse; margin:0.5em auto;">\n'
    if head: s += "<tr>" + "".join(f'<th style="padding:0.2em 0.7em;">{h}</th>' for h in head) + "</tr>\n"
    for r in rows: s += "<tr>" + "".join(f'<td style="padding:0.2em 0.7em; text-align:center;">{c}</td>' for c in r) + "</tr>\n"
    return s + "</table>"
def IMG(v): return f'<p style="text-align:center;">${v}</p>'
DEC = ["Reject H₀","Do not reject H₀"]
SYB = ["β₁","b₁","β₀","b₀","ρ","R"]
def hypb(q):
    a=q.sel(SYB,0,"syb"); b=q.sel(Q.RL,0,"rels"); c=q.num(0,0.0001)
    d=q.sel(SYB,0,"syb"); e=q.sel(Q.RL,1,"rels"); f=q.num(0,0.0001)
    return f"<p>`H_0`: {a} {b} {c}</p>\n<p>`H_A`: {d} {e} {f}</p>"
ABOUT_HB = "- Slope hypotheses as in the Chapter 8 exercises: a symbol drop-down (β₁,\n  b₁, β₀, b₀, ρ, R), a relation drop-down (= or ≠), and the null value."
REGT = lambda rows, df: T(rows,["","Estimate","Std. Error","t value","Pr(&gt;|t|)"]) + f'<p style="text-align:center;">`df = {df}`</p>'

# ======================= 8.1 =======================
S = "8.1"
I_POS = ("scattHeadLTotalLLineResiduals.png","possum","Scatterplot of head length (mm, about 83 to 103) against total length (cm, about 75 to 97) for 104 possums, with an upward line. Three points are marked: an × near (77, 85.3) just below the line, a + near (85, 98.6) well above the line, and a triangle near (95.5, 94) below the line.")
I_RES = ("sampleLinesAndResPlots.png","resplots","Three scatterplots with fitted lines (top row) and their residual plots (bottom row). Left: a strong downward linear trend; residuals scattered randomly around 0. Middle: a strong downward trend with some curvature; residuals form a clear curved (arch) pattern. Right: very weak upward trend; residuals scattered randomly around 0.")
I_NL = ("corForNonLinearPlots.png","nonlin","Three scatterplots with strong but nonlinear relationships: an upside-down U shape (R = -0.23), a wave shape (R = 0.31), and a step-like pattern (R = 0.50).")
POS = "<p>Researchers measured 104 brushtail possums. A line fit by eye to predict head length (`y`, mm) from total length (`x`, cm) is `hat(y) = 41 + 0.59x`.</p>\n"

q=Q(); a=q.mc(["The possum's sex, or the region of Australia it came from","The possum's total length, measured a second time","The head length itself","The number of possums in the study"],0)
q.write(S,"example_8.1_other_predictors_of_head_length.txt","Example 8.1, What else might predict head length?",E,"- One multiple-choice part (a quick check on a narrative example).",
 POS+f"<p>What other variables might help us predict the head length of a possum besides its length?<br/>{a}</p>",
 "<p>Perhaps the relationship would be a little different for male possums than female possums, or perhaps it would differ for possums from one region of Australia versus another region. In Chapter 9, we&rsquo;ll learn about how we can include more than one predictor. Before we get there, we first need to better understand how to best build a simple linear model with one predictor.</p>")

q=Q(); y=q.rng(86.4,86.43,"41 + 0.59 × 77.0 = 86.43 (the book: 86.4)"); e=q.rng(-1.1,-1.13,"85.3 - 86.43 = -1.13 (the book: -1.1)")
s=q.sel(["overpredicted","underpredicted"],0)
q.write(S,"example_8.2_residual_of_the_x_point.txt","Example 8.2, The residual of the × observation",E,
 "- Three parts, equally weighted: the prediction (accepts 86.43 and the\n  book's 86.4), the residual (accepts -1.13 and the book's -1.1), and\n  over/underprediction.",
 POS+IMG("possum")+"\n<p>The residual of an observation `(x_i, y_i)` is `e_i = y_i - hat(y)_i`.</p>\n"+f"<p>Using `hat(y) = 41 + 0.59x`, compute the residual of the observation `(77.0, 85.3)`, marked &ldquo;&times;&rdquo; in the figure. (Check it against the visual estimate, &minus;1.)</p>\n\n<p>Predicted head length `hat(y)_(xx)` = {y} mm</p>\n<p>Residual `e_(xx)` = {e} mm</p>\n<p>The negative residual means the model {s} this possum&rsquo;s head length.</p>",
 "<p>We first compute the predicted value of point &ldquo;&times;&rdquo; based on the model: `hat(y)_(xx) = 41 + 0.59 xx 77.0 = 86.4`. Next we compute the difference of the actual head length and the predicted head length: `e_(xx) = 85.3 - 86.4 = -1.1`. The model&rsquo;s error is `e_(xx) = -1.1` mm, which is very close to the visual estimate of &minus;1 mm. The negative residual indicates that the linear model overpredicted head length for this particular possum.</p>",
 images=[I_POS])

PN = ["positive","negative","zero"]
q=Q(); a=q.sel(PN,0); b=q.sel(PN,1)
q.write(S,"guided_practice_8.3_residual_sign.txt","Guided Practice 8.3, The sign of a residual",G,"- Two drop-downs, equally weighted.",
 f"<p>If a model underestimates an observation, the residual will be {a}.</p>\n<p>If a model overestimates an observation, the residual will be {b}.</p>",
 "<p>If a model underestimates an observation, then the model estimate is below the actual. The residual, which is the actual observation value minus the model estimate, must then be positive. The opposite is true when the model overestimates the observation: the residual is negative.</p>")

q=Q(); y1=q.num(91.15,0.01,"41 + 0.59 × 85.0 = 91.15"); e1=q.num(7.45,0.01,"98.6 - 91.15 = 7.45")
y2=q.rng(97.3,97.345,"41 + 0.59 × 95.5 = 97.345 (the book: 97.3)"); e2=q.rng(-3.3,-3.345,"94.0 - 97.345 = -3.345 (the book: -3.3)")
q.write(S,"guided_practice_8.4_residuals_plus_and_triangle.txt","Guided Practice 8.4, Residuals for the + and triangle observations",G,
 "- Four parts, equally weighted: each prediction and residual (within 0.01,\n  or the range from the book's rounded value to the exact value).",
 POS+IMG("possum")+f"\n<p>Compute the residuals for the &ldquo;+&rdquo; observation `(85.0, 98.6)` and the &ldquo;&#9651;&rdquo; observation `(95.5, 94.0)` using `hat(y) = 41 + 0.59x`.</p>\n\n<p>&ldquo;+&rdquo;: `hat(y)_+` = {y1}, residual `e_+` = {e1}</p>\n<p>&ldquo;&#9651;&rdquo;: `hat(y)_triangle` = {y2}, residual `e_triangle` = {e2}</p>",
 "<p>(+) First compute the predicted value based on the model: `hat(y)_+ = 41 + 0.59 xx 85.0 = 91.15`. Then the residual is given by `e_+ = y_+ - hat(y)_+ = 98.6 - 91.15 = 7.45`. This was close to the earlier estimate of 7.</p>\n<p>(&#9651;) `hat(y)_triangle = 41 + 0.59 x_triangle = 97.3`. `e_triangle = y_triangle - hat(y)_triangle = -3.3`, close to the estimate of &minus;4.</p>",
 images=[I_POS])

PAT = ["No obvious pattern: residuals scattered randomly around 0","A curved pattern: a straight line should not be used"]
q=Q(); a=q.sel(PAT,0); b=q.sel(PAT,1); c=q.sel(PAT,0)
d=q.mc(["It is reasonable to fit a line, but it is unclear whether the slope is really different from zero.","The data should not be modeled with a line because of the curvature.","The slope is clearly far from zero.","The residuals show the variability is increasing."],0)
q.write(S,"example_8.5_patterns_in_residual_plots.txt","Example 8.5, Patterns in residual plots",E,"- Four parts, equally weighted: a drop-down per data set and a comment on\n  the third (multiple choice).",
 "<p>One purpose of residual plots is to identify characteristics or patterns still apparent in data after fitting a model. The figure shows three scatterplots with linear models in the first row and residual plots in the second row.</p>\n"+IMG("resplots")+f"\n<p>Can you identify any patterns remaining in the residuals?</p>\n<p>First data set (left): {a}</p>\n<p>Second data set (middle): {b}</p>\n<p>Third data set (right): {c}</p>\n<p>What else is true of the third data set?<br/>{d}</p>",
 "<p>In the first data set (first column), the residuals show no obvious patterns. The residuals appear to be scattered randomly around the dashed line that represents 0.</p>\n<p>The second data set shows a pattern in the residuals. There is some curvature in the scatterplot, which is more obvious in the residual plot. We should not use a straight line to model these data. Instead, a more advanced technique should be used.</p>\n<p>The last plot shows very little upwards trend, and the residuals also show no obvious patterns. It is reasonable to try to fit a linear model to the data. However, it is unclear whether there is statistically significant evidence that the slope parameter is different from zero. The point estimate of the slope parameter, labeled `b_1`, is not zero, but we might wonder if this could just be due to chance. We will address this sort of scenario in Section 8.4.</p>",
 images=[I_RES])

q=Q(); a=q.mc(["A curve that stays close to most of the points and follows the overall trend (rising then falling, a wave, or steps)","A straight line through the middle of each plot","A horizontal line at the mean of y","A curve that passes exactly through every point"],0)
q.write(S,"guided_practice_8.6_nonlinear_curves.txt","Guided Practice 8.6, Fitting curves by eye",G,"- One multiple-choice part (the book says answers will vary; students pick\n  the reasonable description).",
 "<p>No straight line is a good fit for the data sets below; in each case there is a strong but nonlinear relationship, so the correlation is relatively weak.</p>\n"+IMG("nonlin")+f"\n<p>Imagine drawing a nonlinear curve on each plot. What is important in a good fit?<br/>{a}</p>",
 "<p>We&rsquo;ll leave it to you to draw the lines. In general, the lines you draw should be close to most points and reflect overall trends in the data.</p>",
 images=[I_NL])

q=Q(); y=q.num(88.2,0.01,"41 + 0.59 × 80 = 88.2")
r1=q.sel(["between -1 and 1","between 0 and 1","any real number"],0)
r2=q.sel(["near +1","near -1","near 0"],0); r3=q.sel(["near +1","near -1","near 0"],2)
r4=q.sel(["strong linear relationships","any strong relationship, linear or not"],0)
q.write(S,"reading_check_8.1_prediction_and_correlation.txt","Reading Check 8.1, Predictions and correlation",R,
 "- Five parts, equally weighted: a prediction from the possum line (within\n  0.01) and four drop-downs on correlation, all from the section text.",
 POS+f"<p>What head length does the line predict, on average, for possums with a total length of 80 cm? {y} mm</p>\n\n<p>Correlation, `R`, always takes values {r1}.</p>\n<p>A strong, positive linear relationship has a correlation {r2}; no apparent linear relationship gives a correlation {r3}.</p>\n<p>Correlation is intended to measure the strength of {r4}.</p>",
 "<p>`hat(y) = 41 + 0.59 xx 80 = 88.2`: the equation predicts that possums with a total length of 80 cm will have an average head length of 88.2 mm.</p>\n<p>Correlation, which always takes values between &minus;1 and 1, describes the strength of the linear relationship between two variables. If the relationship is strong and positive, the correlation will be near +1; if it is strong and negative, near &minus;1; if there is no apparent linear relationship, near zero. Nonlinear trends, even when strong, sometimes produce correlations that do not reflect the strength of the relationship.</p>")

setup(S,"Fitting a line, residuals, and correlation","ch_regr_simple_linear/HTML/8-1-fitting-a-line-residuals-and-correlation.html",
 [("Example 8.1","Other predictors of head length"),("Example 8.2","Residual of the × point"),("Reading Check 8.1","Predictions and correlation"),("Guided Practice 8.3","Sign of a residual"),
  ("Guided Practice 8.4","Residuals of + and triangle"),("Example 8.5","Patterns in residual plots"),("Guided Practice 8.6","Fitting curves by eye")],
 "All 7 items fit one reading assignment. The Reading Check covers the\nprediction at 80 cm and the correlation subsection, which have no Guided\nPractice of their own; it can go anywhere after Example 8.2.", software=False)

# ======================= 8.2 =======================
S = "8.2"
I_E2 = ("elmhurstScatterW2Lines.png","elm2","Scatterplot of gift aid from the university ($0 to about $33k) against family income ($0 to about $270k) for 50 Elmhurst freshmen, with a solid least squares line and a dashed line, both decreasing. The points scatter around the lines with no obvious outliers and roughly constant spread.")
I_MK = ("marioKartNewUsed.png","mk","Total auction prices for Mario Kart (about $30 to $75), in two columns: used (x = 0) and new (x = 1). The line price-hat = 42.87 + 10.90 × cond_new is drawn; new games sell higher.")
ELM = "<p>The Elmhurst data: family income (`x`) and gift aid from the university (`y`) for a random sample of 50 freshman students at Elmhurst College.</p>\n"
STATS = T([["mean","`bar(x)` = &#36;101,780","`bar(y)` = &#36;19,940"],["sd","`s_x` = &#36;63,200","`s_y` = &#36;5,460"],["","`R = -0.499`",""]],["","Family income (`x`)","Gift aid (`y`)"])
ELMOUT = REGT([["(Intercept)","24319.3","1291.5","18.83","&lt;0.0001"],["family_income","-0.0431","0.0108","-3.98","0.0002"]],48)

q=Q(); a=q.sel(["negative","positive"],0)
q.write(S,"guided_practice_8.7_elmhurst_correlation_sign.txt","Guided Practice 8.7, Is the correlation positive or negative?",G,"- One drop-down.",
 ELM+IMG("elm2")+f"\n<p>Is the correlation positive or negative? {a}</p>",
 "<p>Larger family incomes are associated with lower amounts of aid, so the correlation will be negative. Using a computer, the correlation can be computed: &minus;0.499.</p>",
 images=[I_E2])

YN = ["Yes","No"]
q=Q(); a=q.sel(YN,0); b=q.sel(YN,0); c=q.sel(YN,0); d=q.sel(YN,0); e=q.sel(["Least squares regression can be applied to these data","We should not apply least squares regression to these data"],0)
q.write(S,"guided_practice_8.8_elmhurst_conditions.txt","Guided Practice 8.8, Can we apply least squares to the Elmhurst data?",G,"- Five drop-downs, equally weighted: the four conditions and the verdict.",
 ELM+IMG("elm2")+"\n<p>Least squares requires linearity, nearly normal residuals (no clear outliers), constant variability, and independent observations (be wary of time series data).</p>\n"+f"<p>Does the trend appear linear? {a}</p>\n<p>Do the data fall around the line with no obvious outliers? {b}</p>\n<p>Is the variability roughly constant? {c}</p>\n<p>Are the observations reasonably independent (not a time series)? {d}</p>\n<p>Verdict: {e}</p>",
 "<p>The trend appears to be linear, the data fall around the line with no obvious outliers, the variance is roughly constant. These are also not time series observations. Least squares regression can be applied to these data.</p>",
 images=[I_E2])

q=Q(); b1=q.num(-0.0431,0.0001,"(5,460/63,200)(-0.499) ≈ -0.0431")
q.write(S,"guided_practice_8.9_elmhurst_slope.txt","Guided Practice 8.9, The slope from summary statistics",G,"- One part (four decimal places, within 0.0001).",
 ELM+STATS+f"<p>The least squares slope is `b_1 = (s_y)/(s_x) R`. Using the summary statistics, compute the slope for the regression line of gift aid against family income. Round to four decimal places. `b_1` = {b1}</p>",
 "<p>`b_1 = (s_y)/(s_x) R = (5460)/(63200)(-0.499) = -0.0431`</p>")

q=Q(); b0=q.rng(24319,24328,"24,327 (the book; 24,319 with unrounded software values)"); b1=q.num(-0.0431,0.0001,"-0.0431")
q.write(S,"example_8.10_elmhurst_least_squares_line.txt","Example 8.10, The least squares line",E,
 "- Two parts, equally weighted: the intercept (accepts 24,319 through\n  24,328, which covers the book's 24,327 from b1 = -0.0431 and the\n  software's 24,319.3) and the slope.",
 ELM+STATS+f"<p>The least squares line passes through the point of sample means, `(bar(x), bar(y)) = (101780, 19940)`. Using that point and the slope estimate `b_1 = -0.0431`, find the least-squares line for predicting aid from family income (point-slope form: `y - y_0 = b_1(x - x_0)`). Round the intercept to the nearest dollar.</p>\n\n<p>`hat(aid)` = {b0} + ( {b1} ) &times; family_income</p>",
 "<p>Apply the point-slope equation using `(101780, 19940)` and the slope `b_1 = -0.0431`: `y - 19940 = -0.0431(x - 101780)`. Expanding the right side and then adding 19,940 to each side, the equation simplifies: `hat(aid) = 24327 - 0.0431 xx family_income`. Here we have replaced `y` with `hat(aid)` and `x` with family_income to put the equation in context. The final equation should always include a &ldquo;hat&rdquo; on the variable being predicted, whether it is a generic &ldquo;`y`&rdquo; or a named variable like &ldquo;aid&rdquo;.</p>\n<p>(Software, using unrounded values, gives an intercept of 24,319.3.)</p>")

COLS = ["the point estimate","the standard error of the estimate","the t-test statistic for H₀: β₁ = 0","the two-sided p-value for H₀: β₁ = 0"]
q=Q(); a=q.sel(COLS,1,"cols"); b=q.sel(COLS,2,"cols"); c=q.sel(COLS,3,"cols")
q.write(S,"example_8.11_regression_output_columns.txt","Example 8.11, Reading regression output",E,"- Three drop-downs, equally weighted.",
 ELM+"<p>Summary of the least squares fit for the Elmhurst data:</p>\n"+ELMOUT+f"\n<p>The first column (Estimate) gives the point estimates `b_0` and `b_1`. Can you guess what the other columns represent, using the family_income row?</p>\n<p>Std. Error (0.0108): {a}</p>\n<p>t value (&minus;3.98): {b}</p>\n<p>Pr(&gt;|t|) (0.0002): {c}</p>",
 "<p>We&rsquo;ll describe the meaning of the columns using the second row, which corresponds to `beta_1`. The first column provides the point estimate for `beta_1`, as we calculated in an earlier example: `b_1 = -0.0431`. The second column is a standard error for this point estimate: `SE_(b_1) = 0.0108`. The third column is a `t`-test statistic for the null hypothesis that `beta_1 = 0`: `T = -3.98`. The last column is the p-value for the `t`-test statistic for the null hypothesis `beta_1 = 0` and a two-sided alternative hypothesis: 0.0002. We will get into more of these details in Section 8.4.</p>")

q=Q(); a=q.mc(["She may use it as an estimate, but the data come from one freshman class (aid rules may change), and no individual student's aid is predicted perfectly.","Yes, the equation gives her exact aid.","No, the equation is useless for any individual student.","Yes, but only if her family income is exactly the mean."],0)
q.write(S,"example_8.12_using_the_line_for_one_student.txt","Example 8.12, Can a high school senior use the line?",E,"- One multiple-choice part (a quick check on a narrative example).",
 ELM+f"<p>The least squares line is `hat(aid) = 24319 - 0.0431 xx family_income`. Suppose a high school senior is considering Elmhurst College. Can she simply use this linear equation to calculate her financial aid from the university?<br/>{a}</p>",
 "<p>She may use it as an estimate, though some qualifiers on this approach are important. First, the data all come from one freshman class, and the way aid is determined by the university may change from year to year. Second, the equation will provide an imperfect estimate. While the linear equation is good at capturing the trend in the data, no individual student&rsquo;s aid will be perfectly predicted.</p>")

q=Q(); s=q.num(-43.10,0.01,"1,000 × (-0.0431) = -43.10"); ld=q.sel(["less","more"],0)
c=q.sel(["No: the data are observational, so this is an association, not a causal effect","Yes: raising a family's income would cause aid to drop"],0)
i=q.sel(["the average aid for a student whose family had no income","the average family income of a student with no aid","the slope of the line"],0)
r=q.sel(["Yes: some Elmhurst students have a family income of &#36;0","No: no student could have a family income near &#36;0"],0)
q.write(S,"example_8.13_interpreting_elmhurst_slope_and_intercept.txt","Example 8.13, What do the slope and intercept mean?",E,
 "- Five parts, equally weighted: the change in aid per $1,000 (within\n  0.01), less/more, causation, and the meaning and relevance of the\n  intercept (drop-downs).",
 ELM+f"<p>The intercept and slope estimates for the Elmhurst data are `b_0 = 24319` and `b_1 = -0.0431`. What do these numbers really mean?</p>\n\n<p>For each additional &#36;1,000 of family income, we would expect a student&rsquo;s aid to change on average by &#36;{s}, i.e. {ld} aid.</p>\n<p>Can we conclude that increasing a student&rsquo;s family income causes the aid to drop? {c}</p>\n<p>The intercept, &#36;24,319, describes {i}.</p>\n<p>Is the intercept meaningful in this application? {r}</p>",
 "<p>Interpreting the slope parameter is helpful in almost any application. For each additional &#36;1,000 of family income, we would expect a student to receive a net difference of &#36;1,000 &times; (&minus;0.0431) = &minus;&#36;43.10 in aid on average, i.e. &#36;43.10 less. Note that a higher family income corresponds to less aid because the coefficient of family income is negative in the model. We must be cautious in this interpretation: while there is a real association, we cannot interpret a causal connection between the variables because these data are observational. That is, increasing a student&rsquo;s family income may not cause the student&rsquo;s aid to drop. (It would be reasonable to contact the college and ask if the relationship is causal, i.e. if Elmhurst College&rsquo;s aid decisions are partially based on students&rsquo; family income.)</p>\n<p>The estimated intercept `b_0 = 24319` describes the average aid if a student&rsquo;s family had no income. The meaning of the intercept is relevant to this application since the family income for some students at Elmhurst is &#36;0. In other applications, the intercept may have little or no practical value if there are no observations where `x` is near zero.</p>")

q=Q(); a=q.num(-18781,1,"24,319 - 0.0431 × 1,000,000 = -18,781")
b=q.mc(["The prediction is unreasonable: $1 million is far outside the incomes in the data (extrapolation), and the college does not give negative aid.","The student will have to pay the college $18,781 extra.","The prediction is reasonable because the line fits the data well.","The prediction is reasonable because the slope is negative."],0)
q.write(S,"example_8.14_extrapolation_million_dollar_income.txt","Example 8.14, A family income of $1 million",E,"- Two parts, equally weighted: the prediction (within $1) and a comment on\n  it (multiple choice).",
 ELM+IMG("elm2")+f"\n<p>Use the model `hat(aid) = 24319 - 0.0431 xx family_income` to estimate the aid of another freshman student whose family had income of &#36;1 million.</p>\n\n<p>Predicted aid: &#36;{a}</p>\n<p>Comment:<br/>{b}</p>",
 "<p>We want to calculate the aid for family_income = 1,000,000: `24319 - 0.0431 xx 1000000 = -18781`. The model predicts this student will have &minus;&#36;18,781 in aid (!). However, Elmhurst College does not offer negative aid where they select some students to pay extra on top of tuition to attend.</p>\n<p>Applying a model estimate to values outside of the realm of the original data is called <em>extrapolation</em>, and it is treacherous.</p>",
 images=[I_E2])

q=Q(); a=q.rng(0.94,0.9409,"(-0.97)² = 0.9409, about 94%")
q.write(S,"guided_practice_8.15_r_squared.txt","Guided Practice 8.15, R-squared from a correlation",G,"- One part: R² as a decimal (accepts the book's 0.94 and the exact 0.9409).",
 f"<p>The `R^2` of a linear model describes the amount of variation in the response that is explained by the least squares line. If a linear model has a very strong negative relationship with a correlation of &minus;0.97, how much of the variation in the response is explained by the explanatory variable? Give `R^2` as a decimal. {a}</p>",
 "<p>About `R^2 = (-0.97)^2 = 0.94` or 94% of the variation is explained by the linear model.</p>")

q=Q(); a=q.sel(["the average selling price of a used game","the average selling price of a new game","the difference in average price between new and used games"],0,"mkint")
b=q.sel(["the average selling price of a used game","the average selling price of a new game","the difference in average price between new and used games"],2,"mkint")
c=q.num(53.77,0.01,"42.87 + 10.90 = 53.77")
q.write(S,"example_8.16_mario_kart_indicator_variable.txt","Example 8.16, Mario Kart: a two-level categorical predictor",E,
 "- Three parts, equally weighted: the meaning of each estimate (drop-downs)\n  and the predicted price of a new game (within 0.01; a small extension of\n  the book's answer).",
 "<p>Ebay auctions of the video game Mario Kart record the total price and the condition of the game. The indicator variable cond_new is 1 when the game is new and 0 when it is used. The least squares model is `hat(price) = 42.87 + 10.90 xx` cond_new.</p>\n"+IMG("mk")+f"\n<p>Interpret the two parameters estimated in the model.</p>\n<p>The intercept, &#36;42.87, is {a}.</p>\n<p>The slope, &#36;10.90, is {b}.</p>\n<p>What average price does the model give for a new game? &#36;{c}</p>",
 "<p>The intercept is the estimated price when cond_new takes value 0, i.e. when the game is in used condition. That is, the average selling price of a used version of the game is &#36;42.87.</p>\n<p>The slope indicates that, on average, new games sell for about &#36;10.90 more than used games. (So the model&rsquo;s average for a new game is 42.87 + 10.90 = &#36;53.77.)</p>",
 images=[I_MK])

setup(S,"Least squares regression","ch_regr_simple_linear/HTML/8-2-least-squares-regression.html",
 [("Guided Practice 8.7","Elmhurst: sign of the correlation"),("Guided Practice 8.8","Elmhurst: conditions"),("Guided Practice 8.9","Slope from summary statistics"),
  ("Example 8.10","The least squares line"),("Example 8.11","Reading regression output"),("Example 8.12","Using the line for one student"),
  ("Example 8.13","Interpreting slope and intercept"),("Example 8.14","Extrapolation"),("Guided Practice 8.15","R-squared"),("Example 8.16","Mario Kart indicator variable")],
 "All 10 items fit one reading assignment. A lighter core: GP 8.8, GP 8.9,\nExample 8.10, Example 8.13, Example 8.14, GP 8.15, Example 8.16.\nExample 8.11 previews Section 8.4 (the book says to skip it if no\ninference chapter has been covered yet).", software=False)

# ======================= 8.4 =======================
S = "8.4"
I_UN = ("unemploymentAndChangeInHouse.png","unemp","Scatterplot of the percent change in House seats for the President's party (about -27% to +4%) against the unemployment rate (about 3.5% to 11.5%) for midterm elections from 1898 to 2018, marked Democrat or Republican, with a slightly decreasing least squares line. A few points are labeled (McKinley 1898, Reagan 1982, Obama 2010, Clinton 1994, Bush 2002, Trump 2018).")
I_E1 = ("elmhurstScatterWLSROnly.png","elm1","Scatterplot of gift aid against family income for 50 Elmhurst freshmen, with a decreasing least squares line.")
MID = ("<p>We consider every midterm election from 1898 to 2018, except those during the Great Depression, and model the percent change in House seats for the President&rsquo;s party against the unemployment rate. One political theory suggests the higher the unemployment rate, the worse the President&rsquo;s party will do in the midterm elections.</p>\n")
MIDOUT = REGT([["(Intercept)","-7.3644","5.1553","-1.43","0.1646"],["unemp","-0.8897","0.8350","-1.07","0.2961"]],27)

q=Q(); a=q.mc(["Each point would have very high leverage on the line, and such extreme years may not help us understand years with modest unemployment; on the other hand, they are exceptional cases, and removing them discards important information.","They should be removed because they do not fit the theory.","They must be kept because removing any data is never allowed.","They should be removed because the sample size is too large."],0)
q.write(S,"guided_practice_8.18_great_depression_points.txt","Guided Practice 8.18, Should the Great Depression be removed?",G,"- One multiple-choice part (the book gives two considerations rather than a\n  single answer; the key states both).",
 MID+IMG("unemp")+f"\n<p>The data for the Great Depression (1934 and 1938) were removed because the unemployment rate was 21% and 18%, respectively. Which is a reasonable view of whether they should be removed for this investigation?<br/>{a}</p>",
 "<p>We will provide two considerations. Each of these points would have very high leverage on any least-squares regression line, and years with such high unemployment may not help us understand what would happen in other years where the unemployment is only modestly high. On the other hand, these are exceptional cases, and we would be discarding important information if we exclude them from a final analysis.</p>",
 images=[I_UN])

q=Q(); h=hypb(q); c1=q.sel(["the least squares estimates b₀ and b₁","the standard errors of the estimates"],0,"c12"); c2=q.sel(["the least squares estimates b₀ and b₁","the standard errors of the estimates"],1,"c12")
b0=q.num(-7.3644,0.00005,"-7.3644"); b1=q.num(-0.8897,0.00005,"-0.8897"); t=q.num(-1.07,0.01,"(-0.8897 - 0)/0.8350 ≈ -1.07")
q.write(S,"example_8.19_midterm_regression_output.txt","Example 8.19, Midterm elections: reading the output",E,
 "- Eleven parts, equally weighted: the hypotheses (six parts), what the\n  first two columns represent (drop-downs), b0 and b1 (exact to four\n  decimal places), and T (within 0.01).\n"+ABOUT_HB,
 MID+IMG("unemp")+"\n"+MIDOUT+f"\n<p>State the hypotheses for testing whether the true linear model has a slope different from zero.</p>\n{h}\n<p>What do the first and second columns of the output represent?</p>\n<p>Estimate: {c1}</p>\n<p>Std. Error: {c2}</p>\n<p>Write the least squares line: `hat(y)` = {b0} + ( {b1} ) `x`, where `x` is the unemployment rate.</p>\n<p>Compute the test statistic `T = (\"estimate\" - \"null value\")/(SE)` for the slope (two decimal places): {t}</p>",
 "<p>`H_0: beta_1 = 0`: the true linear model has slope zero. `H_A: beta_1 != 0`: the true linear model has a slope different than zero; the unemployment is predictive of whether the President&rsquo;s party wins or loses seats in the House of Representatives.</p>\n<p>The entries in the first column represent the least squares estimates, `b_0` and `b_1`, and the values in the second column correspond to the standard errors of each estimate. Using the estimates, we could write the equation for the least square regression line as `hat(y) = -7.3644 - 0.8897x`, where `hat(y)` in this case represents the predicted change in the number of seats for the president&rsquo;s party, and `x` represents the unemployment rate.</p>\n<p>`T = (-0.8897 - 0)/0.8350 = -1.07`. This corresponds to the third column of the output.</p>",
 images=[I_UN])

q=Q(); p=q.num(0.2961,0.002,"0.2961"); d=q.sel(DEC,1)
cc=q.mc(["The data do not provide convincing evidence that a higher unemployment rate corresponds with smaller or larger losses for the President's party in midterm elections.","The data provide strong evidence that higher unemployment causes larger losses for the President's party.","The data prove unemployment has no relationship with midterm results.","The data provide strong evidence of a positive slope."],0,shuffle=False)
q.write(S,"example_8.20_midterm_p_value.txt","Example 8.20, Midterm elections: the p-value",E,"- Three parts, equally weighted: the p-value (within 0.002), the decision\n  at alpha = 0.05, and the conclusion.",
 MID+MIDOUT+f"\n<p>Use the table to determine the p-value for the test of `H_0: beta_1 = 0` versus `H_A: beta_1 != 0`, and give a conclusion at `alpha = 0.05`.</p>\n\n<p>p-value: {p}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>The last column of the table gives the p-value for the two-sided hypothesis test for the coefficient of the unemployment rate: 0.2961. That is, the data do not provide convincing evidence that a higher unemployment rate has any correspondence with smaller or larger losses for the President&rsquo;s party in the House of Representatives in midterm elections.</p>")

q=Q(); a=q.sel(["Yes: there is an evident decreasing trend, so the test will likely reject the claim that the slope is zero","No: the relationship is not perfect, so the test will not reject"],0)
q.write(S,"example_8.21_elmhurst_predict_the_test.txt","Example 8.21, Elmhurst: predict the test",E,"- One drop-down (a prediction before GP 8.22).",
 ELM+IMG("elm1")+f"\n<p>How sure are you that the slope is statistically significantly different from zero? Do you think a formal hypothesis test would reject the claim that the true slope of the line is zero? {a}</p>",
 "<p>While the relationship between the variables is not perfect, there is an evident decreasing trend in the data. This suggests the hypothesis test will reject the null claim that the slope is zero.</p>",
 images=[I_E1])

q=Q(); h=hypb(q); t=q.rng(-3.98,-3.99,"-3.98 (from the output; -0.0431/0.0108 ≈ -3.99)"); p=q.num(0.0002,0.002,"0.0002"); d=q.sel(DEC,0)
cc=q.mc(["Family income and gift aid at Elmhurst are negatively associated: the true slope is less than 0.","There is no evidence of a relationship between family income and gift aid.","Higher family income causes students to receive less aid.","The true slope is exactly -0.0431."],0,shuffle=False)
q.write(S,"guided_practice_8.22_elmhurst_slope_test.txt","Guided Practice 8.22, Elmhurst: testing the slope",G,
 "- Ten parts, equally weighted: the hypotheses (six parts), T (accepts the\n  output's -3.98 and -3.99 from the rounded estimate and SE), the p-value\n  (within 0.002), the decision, and the conclusion.\n"+ABOUT_HB,
 ELM+"<p>Software output from fitting the least squares regression line:</p>\n"+ELMOUT+f"\n<p>Use this output to formally evaluate the hypotheses that the true coefficient for family income is zero versus not zero, using `alpha = 0.05`.</p>\n\n{h}\n<p>`T` = {t}</p>\n<p>p-value: {p}</p>\n<p>Decision: {d}</p>\n<p>Conclusion:<br/>{cc}</p>",
 "<p>We look in the second row corresponding to the family income variable. We see the point estimate of the slope of the line is &minus;0.0431, the standard error of this estimate is 0.0108, and the `t`-test statistic is `T = -3.98`. The p-value corresponds exactly to the two-sided test we are interested in: 0.0002. The p-value is so small that we reject the null hypothesis and conclude that family income and financial aid at Elmhurst College for freshman entering in the year 2011 are negatively correlated and the true slope parameter is indeed less than 0, just as we believed in Example 8.21.</p>")

SUBJ = ["the change in average gift aid (in dollars) for each additional dollar of family income, for Elmhurst freshmen","the gift aid of 95% of Elmhurst freshmen","the sample slope for these 50 students"]
q=Q(); ts=q.num(2.0106,0.01,"2.0106 (the book: 2.01)"); lo=q.rng(-0.0648,-0.064815,"-0.0648"); hi=q.rng(-0.0214,-0.021385,"-0.0214"); it=q.ci(95,SUBJ,-0.0648,-0.0214,tol=0.0001,lo2=-0.064815,hi2=-0.021385)
q.write(S,"example_8.23_elmhurst_slope_95_ci.txt","Example 8.23, Elmhurst: a 95% confidence interval for the slope",E,
 "- Seven parts, equally weighted: t* (within 0.01), the bounds (four\n  decimal places; accepts the book's -0.0648/-0.0214 and the unrounded\n  -0.064815/-0.021385), and the fill-in interpretation.",
 ELM+ELMOUT+"<p>Confidence intervals for model coefficients use the `t`-distribution with the model&rsquo;s degrees of freedom: `b_i +- t_(df)^** xx SE_(b_i)`. Use software (such as GeoGebra&rsquo;s probability calculator) for `t^**`.</p>\n"+f"<p>Compute the 95% confidence interval for the family_income coefficient. Round to four decimal places.</p>\n\n<p>`t_(48)^**` = {ts}</p>\n<p>Confidence interval: ( {lo} , {hi} )</p>\n\n{it}",
 "<p>The point estimate is &minus;0.0431 and the standard error is `SE = 0.0108`. When constructing a confidence interval for a model coefficient, we generally use a `t`-distribution. The degrees of freedom for the distribution are noted in the regression output, `df = 48`, allowing us to identify `t_(48)^** = 2.01` for use in the confidence interval. We can now construct the confidence interval in the usual way: `-0.0431 +- 2.01 xx 0.0108 -> (-0.0648, -0.0214)`. We are 95% confident that with each dollar increase in family_income, the university&rsquo;s gift aid is predicted to decrease on average by &#36;0.0214 to &#36;0.0648.</p>")

setup(S,"Inference for linear regression","ch_regr_simple_linear/HTML/8-4-inference-for-linear-regression.html",
 [("Guided Practice 8.18","Remove the Great Depression?"),("Example 8.19","Midterms: reading the output"),("Example 8.20","Midterms: the p-value"),
  ("Example 8.21","Elmhurst: predict the test"),("Guided Practice 8.22","Elmhurst: testing the slope"),("Example 8.23","Elmhurst: 95% CI for the slope")],
 "All 6 items fit one reading assignment. Example 8.19 also asks for the\nsection's hypotheses (stated in the text just before it) and the T\ncomputation that follows it.")
print("done")
