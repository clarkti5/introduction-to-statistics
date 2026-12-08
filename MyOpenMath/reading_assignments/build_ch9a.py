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
REGT = lambda rows, df: T(rows,["","Estimate","Std. Error","t value","Pr(&gt;|t|)"]) + f'<p style="text-align:center;">`df = {df}`</p>'
LT = "&lt;0.0001"
S = "9.1"
LOANS = "<p>The <code>loans</code> data set has 10,000 loans from the peer-to-peer lender Lending Club. The outcome is the loan&rsquo;s interest rate (in percent). The variable <code>income_ver</code> describes whether the borrower&rsquo;s income source and amount have been verified (levels <code>verified</code>, <code>source_only</code>, and <code>not</code>), and <code>bankruptcy</code> is 1 if the borrower has a past bankruptcy in their record and 0 if not.</p>\n"
BKOUT = REGT([["(Intercept)","12.3380","0.0533","231.49",LT],["bankruptcy","0.7368","0.1529","4.82",LT]],9998)
IVOUT = REGT([["(Intercept)","11.0995","0.0809","137.18",LT],["income_ver: source_only","1.4160","0.1107","12.79",LT],["income_ver: verified","3.2543","0.1297","25.09",LT]],9998)
IVEQ = "<p>The fitted model is `hat(rate) = 11.10 + 1.42 xx` income_ver<sub>source_only</sub> `+ 3.25 xx` income_ver<sub>verified</sub>, where each indicator is 1 if income_ver takes that level and 0 otherwise. The level <code>not</code> is the reference level.</p>\n"
FULL = REGT([["(Intercept)","1.9251","0.2102","9.16",LT],["income_ver: source_only","0.9750","0.0991","9.83",LT],["income_ver: verified","2.5374","0.1172","21.65",LT],
  ["debt_to_income","0.0211","0.0029","7.18",LT],["credit_util","4.8959","0.1619","30.24",LT],["bankruptcy","0.3864","0.1324","2.92","0.0035"],["term","0.1537","0.0039","38.96",LT],
  ["issued: Jan2018","0.0276","0.1081","0.26","0.7981"],["issued: Mar2018","-0.0397","0.1065","-0.37","0.7093"],["credit_checks","0.2282","0.0182","12.51",LT]],9990)
FULLINTRO = LOANS+"<p>The other predictors: <code>debt_to_income</code> (total debt as a percent of income), <code>credit_util</code> (the fraction of available credit in use), <code>term</code> (loan length in months), <code>issued</code> (month issued: Jan2018, Feb2018, or Mar2018), and <code>credit_checks</code> (credit checks in the last 12 months). Output for the multiple regression of interest rate on all of these predictors:</p>\n"+FULL

q=Q(); a=q.sel(["0.74% higher, on average, for borrowers with a past bankruptcy","0.74% lower, on average, for borrowers with a past bankruptcy","12.34% for borrowers with a past bankruptcy"],0)
b=q.sel(["Yes: the p-value is very close to zero","No: the p-value is large"],0)
q.write(S,"example_9.1_bankruptcy_coefficient.txt","Example 9.1, Interpreting the bankruptcy coefficient",E,"- Two drop-downs, equally weighted.",
 LOANS+"<p>A model for interest rate with the single predictor bankruptcy:</p>\n"+BKOUT+f"\n<p>Interpret the coefficient for the past bankruptcy variable: the model predicts an interest rate {a}.</p>\n<p>Is this coefficient significantly different from 0? {b}</p>",
 "<p>The bankruptcy variable takes one of two values: 1 when the borrower has a bankruptcy in their history and 0 otherwise. A slope of 0.74 means that the model predicts a 0.74% higher interest rate for those borrowers with a bankruptcy in their record. (See Section 8.2.8 for a review of the interpretation for two-level categorical predictor variables.) Examining the regression output, we can see that the p-value for bankruptcy is very close to zero, indicating there is strong evidence the coefficient is different from zero when using this simple one-predictor model.</p>")

q=Q(); b0=q.rng(11.0995,11.10,"11.10"); b1=q.rng(1.416,1.42,"1.42"); b2=q.rng(3.2543,3.25,"3.25")
q.write(S,"example_9.2_income_ver_equation.txt","Example 9.2, Writing the income_ver model",E,"- Three parts, equally weighted (accepts the output's four-decimal values\n  and the book's two-decimal values).",
 LOANS+"<p>Software output for a model predicting interest rate from the 3-level variable income_ver:</p>\n"+IVOUT+f"\n<p>The missing level, <code>not</code>, is the <em>reference level</em>. Write the equation for this regression model (two decimal places):</p>\n<p>`hat(rate)` = {b0} + {b1} &times; income_ver<sub>source_only</sub> + {b2} &times; income_ver<sub>verified</sub></p>",
 "<p>The equation for the regression model may be written as a model with two predictors: `hat(rate) = 11.10 + 1.42 xx` income_ver<sub>source_only</sub> `+ 3.25 xx` income_ver<sub>verified</sub>. We use the notation variable<sub>level</sub> to represent indicator variables for when the categorical variable takes a particular value. For example, income_ver<sub>source_only</sub> would take a value of 1 if income_ver was source_only for a loan, and it would take a value of 0 otherwise. Likewise, income_ver<sub>verified</sub> would take a value of 1 if income_ver took a value of verified and 0 if it took any other value.</p>")

for fn,ttl,kind,lvl,v,val,sol in [
 ("example_9.3_rate_not_verified.txt","Example 9.3, Average rate: income not verified",E,"whose income source and amount are both unverified (<code>not</code>)",(0,0),11.10,
  "<p>When income_ver takes a value of not, then both indicator functions are set to zero: `hat(rate) = 11.10 + 1.42 xx 0 + 3.25 xx 0 = 11.10`. The average interest rate for these borrowers is 11.1%. Because the not level does not have its own coefficient and it is the reference value, the indicators for the other levels for this variable all drop out.</p>"),
 ("example_9.4_rate_source_only.txt","Example 9.4, Average rate: source verified only",E,"whose income source is verified but the amount is not (<code>source_only</code>)",(1,0),12.52,
  "<p>When income_ver takes a value of source_only, then the corresponding variable takes a value of 1 while the other (income_ver<sub>verified</sub>) is 0: `hat(rate) = 11.10 + 1.42 xx 1 + 3.25 xx 0 = 12.52`. The average interest rate for these borrowers is 12.52%.</p>"),
 ("guided_practice_9.5_rate_verified.txt","Guided Practice 9.5, Average rate: income verified",G,"whose income source and amount are both verified (<code>verified</code>)",(0,1),14.35,
  "<p>When income_ver takes a value of verified, then the corresponding variable takes a value of 1 while the other (income_ver<sub>source_only</sub>) is 0: `hat(rate) = 11.10 + 1.42 xx 0 + 3.25 xx 1 = 14.35`. The average interest rate for these borrowers is 14.35%.</p>")]:
    q=Q(); x1=q.exact(v[0]); x2=q.exact(v[1]); r=q.num(val,0.01,f"{val:.2f}")
    q.write(S,fn,ttl,kind,"- Three parts, equally weighted: the two indicator values (exact) and the\n  average rate (within 0.01).",
     LOANS+IVEQ+f"<p>Compute the average interest rate for borrowers {lvl}.</p>\n\n<p>income_ver<sub>source_only</sub> = {x1}, income_ver<sub>verified</sub> = {x2}</p>\n<p>`hat(rate)` = {r} %</p>",sol)

q=Q(); a=q.mc(["Each coefficient is the incremental interest rate for that level relative to the not (reference) level: e.g. verified borrowers are predicted to have a 3.25% higher rate than borrowers with nothing verified.","Each coefficient is the average interest rate for that level.","Each coefficient is the rate relative to the verified level.","The coefficients are the probabilities of each level."],0)
q.write(S,"guided_practice_9.6_interpret_income_ver_coefficients.txt","Guided Practice 9.6, Interpreting the income_ver coefficients",G,"- One multiple-choice part.",
 LOANS+IVEQ+f"<p>How should the coefficients in the income_ver model be interpreted?<br/>{a}</p>",
 "<p>Each of the coefficients gives the incremental interest rate for the corresponding level relative to the not level, which is the reference level. For example, for a borrower whose income source and amount have been verified, the model predicts that they will have a 3.25% higher interest rate than a borrower who has not had their income source or amount verified.</p>")

q=Q(); a=q.num(1.83,0.01,"3.25 - 1.42 = 1.83")
q.write(S,"guided_practice_9.7_verified_vs_source_only.txt","Guided Practice 9.7, Verified vs. source only",G,"- One part (within 0.01).",
 LOANS+IVEQ+f"<p>How much larger of an interest rate would we expect for a borrower who has verified their income source and amount vs a borrower whose income source has only been verified? {a} percentage points</p>",
 "<p>Relative to the not category, the verified category has an interest rate of 3.25% higher, while the source_only category is only 1.42% higher. Thus, verified borrowers will tend to get an interest rate about 3.25% &minus; 1.42% = 1.83% higher than source_only borrowers.</p>")

q=Q(); k=q.exact(9); p=q.sel(["p − 1","p","p + 1","1"],0)
q.write(S,"example_9.8_full_model_number_of_predictors.txt","Example 9.8, How many predictors?",E,"- Two parts, equally weighted: k (exact) and the number of terms for a\n  p-level categorical predictor (drop-down).",
 FULLINTRO+f"\n<p>Writing out the regression model with these point estimates, how many predictor coefficients are in the model? `k` = {k}</p>\n<p>In general, a categorical predictor with `p` different levels is represented by {p} terms in a multiple regression model.</p>",
 "<p>The fitted model for the interest rate is given by</p>\n<p>`hat(rate) = 1.925 + 0.975 xx` income_ver<sub>source_only</sub> `+ 2.537 xx` income_ver<sub>verified</sub> `+ 0.021 xx` debt_to_income `+ 4.896 xx` credit_util `+ 0.386 xx` bankruptcy `+ 0.154 xx` term `+ 0.028 xx` issued<sub>Jan2018</sub> `- 0.040 xx` issued<sub>Mar2018</sub> `+ 0.228 xx` credit_checks</p>\n<p>If we count up the number of predictor coefficients, we get the effective number of predictors in the model: `k = 9`. Notice that the issued categorical predictor counts as two, once for the two levels shown in the model. In general, a categorical predictor with `p` different levels will be represented by `p - 1` terms in a multiple regression model.</p>")

q=Q(); a=q.sel(["the change in interest rate expected if credit utilization went from 0 to 1, all other factors held even","the interest rate for a borrower with credit utilization 1","the correlation between credit utilization and interest rate"],0); b=q.rng(4.8959,4.90,"4.90")
q.write(S,"guided_practice_9.9_credit_util_coefficient.txt","Guided Practice 9.9, The credit_util coefficient",G,"- Two parts, equally weighted: the meaning (drop-down) and the estimate\n  (accepts 4.8959 and the book's 4.90).",
 FULLINTRO+f"\n<p>Let `beta_4` be the coefficient of credit_util.</p>\n<p>`beta_4` represents {a}.</p>\n<p>The point estimate `b_4` = {b}</p>",
 "<p>`beta_4` represents the change in interest rate we would expect if someone&rsquo;s credit utilization was 0 and went to 1, all other factors held even. The point estimate is `b_4 = 4.90%`.</p>")

ROW1 = T([["14.07","verified","18.01","0.55","0","60","Mar2018","6"]],["interest_rate","income_ver","debt_to_income","credit_util","bankruptcy","term","issued","credit_checks"])
q=Q(); y=q.rng(18.087,18.101,"18.09"); e=q.rng(-4.017,-4.031,"14.07 - 18.09 = -4.02")
q.write(S,"example_9.10_residual_first_loan.txt","Example 9.10, The residual of the first loan",E,
 "- Two parts, equally weighted: the prediction (accepts 18.087, from the\n  four-decimal estimates, through 18.101, from the three-decimal ones; the\n  book: 18.09) and the residual (-4.017 through -4.031; the book: -4.02).",
 FULLINTRO+f"\n<p>The first observation in the data set:</p>\n{ROW1}\n<p>Compute the predicted interest rate and the residual for this loan. (Remember the indicator variables: this loan is verified and was issued in Mar2018.) Round to two decimal places.</p>\n\n<p>`hat(rate)_1` = {y}</p>\n<p>`e_1` = {e}</p>",
 "<p>To compute the residual, we first need the predicted value, which we compute by plugging values into the equation. For example, income_ver<sub>source_only</sub> takes a value of 0, income_ver<sub>verified</sub> takes a value of 1 (since the borrower&rsquo;s income source and amount were verified), debt_to_income was 18.01, and so on:</p>\n<p>`1.9251 + 2.5374(1) + 0.0211(18.01) + 4.8959(0.55) + 0.3864(0) + 0.1537(60) + 0.0276(0) - 0.0397(1) + 0.2282(6) ~~ 18.09`</p>\n<p>The observed interest rate was 14.07%, which leads to a residual of `e_1 = 14.07 - 18.09 = -4.02`.</p>")

q=Q(); a=q.mc(["Some predictors are correlated; the simple model could not control for other variables (like income verification and debt-to-income), so it absorbed their effects.","The multiple regression was computed incorrectly.","The bankruptcy variable changed between the two models.","Adding variables always cuts every coefficient in half."],0)
q.write(S,"example_9.11_bankruptcy_coefficient_changes.txt","Example 9.11, Why did the bankruptcy coefficient change?",E,"- One multiple-choice part.",
 f"<p>In the simple linear regression, the coefficient for bankruptcy was `b = 0.74` (SE 0.15). In the multiple regression with all nine predictors, it is 0.39. Why is there a difference between the two estimates?<br/>{a}</p>",
 "<p>If we examined the data carefully, we would see that some predictors are correlated. For instance, when we estimated the connection of the outcome interest_rate and predictor bankruptcy using simple linear regression, we were unable to control for other variables like whether the borrower had her income verified, the borrower&rsquo;s debt-to-income ratio, and other variables. That original model was constructed in a vacuum and did not consider the full context. When we include all of the variables, underlying and unintentional bias that was missed by these other variables is reduced or eliminated. Of course, bias can still exist from other confounding variables.</p>")

q=Q(); a=q.sel(["term (the length of the loan, in months)","debt_to_income","credit_util","bankruptcy"],0)
b=q.sel(["No: the interpretation is not insightful here","Yes: it is the rate for a typical loan"],0)
q.write(S,"guided_practice_9.12_interpreting_the_intercept.txt","Guided Practice 9.12, Is the intercept meaningful?",G,"- Two drop-downs, equally weighted.",
 FULLINTRO+f"\n<p>The estimated intercept is 1.925. One might be tempted to interpret it as the model&rsquo;s predicted rate when every variable takes the value zero: income not verified, no debt, and so on.</p>\n<p>Which variable never takes the value zero in the data? {a}</p>\n<p>Is there value in interpreting the intercept? {b}</p>",
 "<p>Many of the variables do take a value 0 for at least one data point, and for those variables, it is reasonable. However, one variable never takes a value of zero: term, which describes the length of the loan, in months. If term is set to zero, then the loan must be paid back immediately; the borrower must give the money back as soon as she receives it, which means it is not a real loan. Ultimately, the interpretation of the intercept in this setting is not insightful.</p>")

RSQ = "<p>For multiple regression, `R^2 = 1 - (Var(e_i))/(Var(y_i))`, and the adjusted `R^2` is `R_(adj)^2 = 1 - (Var(e_i))/(Var(y_i)) xx (n-1)/(n-k-1)`, where `n` is the number of cases and `k` the number of predictors.</p>\n"
q=Q(); a=q.num(0.2591,0.0001,"1 - 18.53/25.01 = 0.2591")
q.write(S,"guided_practice_9.13_r_squared.txt","Guided Practice 9.13, R-squared for the interest rate model",G,"- One part (four decimal places, within 0.0001).\n- The book's wording says \"total price in all the auctions\" (left over\n  from the Mario Kart example); this version says interest rate.",
 RSQ+f"<p>The variance of the residuals for the interest rate model (nine predictors) is 18.53, and the variance of the interest rate for all 10,000 loans is 25.01. Calculate `R^2` for this model. Round to four decimal places. {a}</p>",
 "<p>`R^2 = 1 - 18.53/25.01 = 0.2591`.</p>")

q=Q(); a=q.num(0.2584,0.0001,"1 - (18.53/25.01)(9999/9990) = 0.2584")
q.write(S,"guided_practice_9.14_adjusted_r_squared.txt","Guided Practice 9.14, Adjusted R-squared",G,"- One part (four decimal places, within 0.0001).\n- The book's solution prints 1000 - 9 - 1 in the denominator; its answer,\n  0.2584, matches 10000 - 9 - 1, which the solution here uses.",
 RSQ+f"<p>There were `n = 10000` loans in the data set and `k = 9` predictor variables in the model. The variance of the residuals is 18.53 and the variance of the interest rate is 25.01. Calculate `R_(adj)^2` for the interest rate model. Round to four decimal places. {a}</p>",
 "<p>`R_(adj)^2 = 1 - 18.53/25.01 xx (10000-1)/(10000-9-1) = 0.2584`. While the difference from `R^2` is very small, it will be important when we fine tune the model in the next section.</p>")

q=Q(); a=q.sel(["stay the same","go up","go down"],0); b=q.sel(["stay the same","go up","go down"],2)
q.write(S,"guided_practice_9.15_adding_a_useless_predictor.txt","Guided Practice 9.15, Adding a predictor that doesn't help",G,"- Two drop-downs, equally weighted.",
 RSQ+f"<p>Suppose you added another predictor to the model, but the variance of the errors `Var(e_i)` didn&rsquo;t go down.</p>\n<p>The `R^2` would {a}.</p>\n<p>The adjusted `R^2` would {b}.</p>",
 "<p>The unadjusted `R^2` would stay the same and the adjusted `R^2` would go down.</p>")

setup(S,"Introduction to multiple regression","ch_regr_mult_and_log/HTML/9-1-introduction-to-multiple-regression.html",
 [("Example 9.1","Bankruptcy coefficient"),("Example 9.2","Writing the income_ver model"),("Example 9.3","Rate: not verified"),("Example 9.4","Rate: source only"),
  ("Guided Practice 9.5","Rate: verified"),("Guided Practice 9.6","Interpreting income_ver"),("Guided Practice 9.7","Verified vs. source only"),
  ("Example 9.8","How many predictors?"),("Guided Practice 9.9","The credit_util coefficient"),("Example 9.10","Residual of the first loan"),
  ("Example 9.11","Why the bankruptcy coefficient changed"),("Guided Practice 9.12","Is the intercept meaningful?"),("Guided Practice 9.13","R-squared"),
  ("Guided Practice 9.14","Adjusted R-squared"),("Guided Practice 9.15","Adding a useless predictor")],
 "Heavy section (15 items). Suggested CORE (9): Example 9.1, Example 9.2,\nExample 9.4, GP 9.6, Example 9.8, Example 9.10, Example 9.11, GP 9.13,\nGP 9.14. EXTRA: Example 9.3, GP 9.5, GP 9.7, GP 9.9, GP 9.12, GP 9.15.", software=False)

# ======================= 9.3 (no Examples or GPs) =======================
S = "9.3"
q=Q(); C=["the residuals are nearly normal (check a histogram for outliers)","the variability of the residuals is nearly constant","the residuals are independent","each variable is linearly related to the outcome"]
PL=["a histogram of the residuals","absolute values of the residuals against the fitted values","residuals in the order the data were collected","residuals against each predictor"]
a=q.sel(PL,0,"plots"); b=q.sel(PL,1,"plots"); c=q.sel(PL,2,"plots"); d=q.sel(PL,3,"plots")
e=q.sel(["only particularly extreme observations would be a concern","any skew at all means the model must be abandoned"],0)
f=q.sel(["more variability for larger fitted values","less variability for larger fitted values","no change at all"],0)
q.write(S,"reading_check_9.3a_four_conditions_and_diagnostic_plots.txt","Reading Check 9.3a, Four conditions and their diagnostic plots",R,
 "- Six drop-downs, equally weighted: match each condition to the plot the\n  section uses for it, then two findings from the loans model.",
 "<p>Multiple regression generally depends on four conditions. Match each to the diagnostic plot the section uses to check it.</p>\n"+
 f"<p>The residuals are nearly normal: {a}</p>\n<p>The variability of the residuals is nearly constant: {b}</p>\n<p>The residuals are independent: {c}</p>\n<p>Each variable is linearly related to the outcome: {d}</p>\n"+
 f"<p>For the loans model (10,000 loans), when checking the histogram of residuals for outliers, {e}.</p>\n<p>The plot of absolute residuals against fitted values showed {f}.</p>",
 "<p>Multiple regression methods generally depend on four conditions: the residuals of the model are nearly normal (less important for larger data sets), the variability of the residuals is nearly constant, the residuals are independent, and each variable is linearly related to the outcome.</p>\n<p>To check them, the section uses a histogram of the residuals (looking for outliers; with a very large data set, only particularly extreme observations would be a concern), the absolute values of the residuals against the fitted values (for constant variance; there was more evident variability for larger fitted values), the residuals in the order of their data collection (for independence; the month issued was not important), and the residuals against each predictor (for linearity, and for differences in variability between groups).</p>")

q=Q(); a=q.sel(["debt_to_income","credit_util","term","bankruptcy"],0)
b=q.sel(["it takes the value 0 for some loans, and log(0) and 1/0 are undefined","they would make the model too accurate","they only work for categorical variables"],0)
c=q.sel(["truncating the values at 50","a square root transformation"],0)
d=q.sel(["more than doubled","was cut in half","stayed the same"],0)
e=q.sel(["the large values were influential points, dramatically impacting the coefficient","the truncation was a mistake","the variable is not related to the interest rate"],0)
f=q.mc(["Report it, but clearly describe its shortcomings; don't report results when conditions are grossly violated.","Never report a model unless it is perfect.","Report it without mentioning the problems.","Delete the observations that don't fit."],0)
q.write(S,"reading_check_9.3b_improving_the_model.txt","Reading Check 9.3b, Improving the model fit",R,
 "- Six parts, equally weighted: five drop-downs and one multiple choice,\n  all from the section text.",
 "<p>The diagnostic plots for the loans model showed a clear nonlinear pattern for one predictor, which was also very strongly right skewed. That predictor was {a}.</p>\n".format(a=a)+
 f"<p>The log and inverse (`1/x`) transformations were ruled out because {b}.</p>\n<p>The approach that made the fit look much more reasonable was {c}.</p>\n<p>In the final model, that predictor&rsquo;s coefficient {d} compared with the earlier model.</p>\n<p>This suggests {e}.</p>\n<p>&ldquo;All models are wrong, but some are useful.&rdquo; What does the section recommend when a model is imperfect?<br/>{f}</p>",
 "<p>The main concern for the initial model was a notable nonlinear relationship for debt_to_income, a variable that is extremely right skewed, so its upper values have a lot of leverage on the fit. The options considered were log, square root, and inverse transformations, and truncation. Since debt_to_income takes the value 0 for some loans, and `log(0)` and `1/x` are undefined at `x = 0`, those two were excluded. The square root pulled in the higher values a bit, but the fit still didn&rsquo;t look great; truncating at 50 made the fit look much more reasonable.</p>\n<p>The coefficient for debt_to_income_50 is more than twice as large as the coefficient for debt_to_income in the earlier model, which suggests those larger values were not only high leverage points but influential points that were dramatically impacting the coefficient.</p>\n<p>No model is perfect, but even imperfect models can be useful. Reporting a flawed model can be reasonable so long as we are clear and report the model&rsquo;s shortcomings. But don&rsquo;t report results when conditions are grossly violated: consider a new model instead.</p>")

setup(S,"Checking model conditions using graphs","ch_regr_mult_and_log/HTML/9-3-checking-model-conditions-using-graphs.html",
 [("Reading Check 9.3a","Four conditions and diagnostic plots"),("Reading Check 9.3b","Improving the model fit")],
 "This section has no Examples or Guided Practices, so both items are\nReading Checks written from the section text. They ask about the text\nrather than the figures, so no images are needed.", software=False)
print("done")
