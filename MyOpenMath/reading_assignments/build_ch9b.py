import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oi_reading_lib import setup
from oi_q import Q
from build_ch9a import T, REGT, LT, LOANS, FULL
E, G = "Example", "Guided Practice"
def RT(cells, lab):
    return T([[c for c,_ in cells[:4]],[f"`R_(adj)^2 = {v}`" for _,v in cells[:4]]]+([[c for c,_ in cells[4:]],[f"`R_(adj)^2 = {v}`" for _,v in cells[4:]]] if len(cells)>4 else []),None).replace("<table",f"<p style=\"text-align:center;\">{lab}</p>\n<table",1)

S = "9.2"
NOISS = REGT([["(Intercept)","1.9213","0.1982","9.69",LT],["income_ver: source_only","0.9740","0.0991","9.83",LT],["income_ver: verified","2.5355","0.1172","21.64",LT],
  ["debt_to_income","0.0211","0.0029","7.19",LT],["credit_util","4.8958","0.1619","30.25",LT],["bankruptcy","0.3869","0.1324","2.92","0.0035"],["term","0.1537","0.0039","38.97",LT],["credit_checks","0.2283","0.0182","12.51",LT]],9992)
TWO = (LOANS+"<p>Two models for the loans data. The <em>full model</em> includes all predictors (also debt_to_income, credit_util, term, issued, and credit_checks):</p>\n"+FULL+'<p style="text-align:center;">`R_(adj)^2 = 0.25843`</p>\n'
       +"<p>The second model drops the issued variable (the month the loan was issued):</p>\n"+NOISS+'<p style="text-align:center;">`R_(adj)^2 = 0.25854`</p>\n')
q=Q(); a=q.sel(["the second model (without issued)","the full model"],0); b=q.sel(["it has the larger adjusted R²","it has more predictors","it has the smaller adjusted R²"],0)
q.write(S,"example_9.16_which_model_is_better.txt","Example 9.16, Which of the two models is better?",E,"- Two drop-downs, equally weighted.",
 TWO+f"<p>Which of the two models is better? {a}, because {b}.</p>",
 "<p>We compare the adjusted `R^2` of each model to determine which to choose. Since the first model has an `R_(adj)^2` smaller than the `R_(adj)^2` of the second model, we prefer the second model to the first.</p>")

PRED = ["income_ver","debt_to_income","credit_util","bankruptcy","term","issued","credit_checks"]
s1 = RT(list(zip(PRED,["0.22380","0.25468","0.19063","0.25787","0.14581","0.25854","0.24689"])),"Exclude &hellip;")
s2 = RT(list(zip(["income_ver","debt_to_income","credit_util","bankruptcy","term","credit_checks"],["0.22395","0.25479","0.19074","0.25798","0.14592","0.24701"])),"Exclude issued and &hellip;")
q=Q(); a=q.sel(PRED,5,"preds"); b=q.sel(["Yes: 0.25854 is higher than the full model's 0.25843","No: it is lower than the full model's"],0)
c=q.sel(["No: none of these improve on the new baseline of 0.25854","Yes: drop term","Yes: drop bankruptcy"],0)
q.write(S,"example_9.17_backward_elimination_loans.txt","Example 9.17, Backward elimination for the loans model",E,"- Three drop-downs, equally weighted: one per step of the procedure.",
 LOANS+"<p>Under <em>backward elimination</em>, we start with the full model (`R_(adj)^2 = 0.25843`) and fit models that each drop one predictor, dropping the one whose removal gives the highest adjusted `R^2`, as long as that improves on the baseline. We repeat until no removal helps.</p>\n"
 +s1+f"\n<p>Step 1. Which predictor&rsquo;s removal gives the highest adjusted `R^2`? {a}</p>\n<p>Should we drop it? {b}</p>\n"+s2+f"\n<p>Step 2. Should we eliminate any additional predictors? {c}</p>",
 "<p>Our baseline adjusted `R^2` from the full model is `R_(adj)^2 = 0.25843`, and we need to determine whether dropping a predictor will improve the adjusted `R^2`. The model without issued has the highest adjusted `R^2` of 0.25854, higher than the adjusted `R^2` for the full model. Because eliminating issued leads to a model with a higher adjusted `R^2`, we drop issued from the model.</p>\n<p>Since we eliminated a predictor from the model in the first step, we see whether we should eliminate any additional predictors. Our baseline adjusted `R^2` is now `R_(adj)^2 = 0.25854`. None of the models that also drop one of the remaining predictors lead to an improvement in adjusted `R^2`, so we do not eliminate any of the remaining predictors. That is, after backward elimination, we are left with the model that keeps all predictors except issued:</p>\n<p>`hat(rate) = 1.921 + 0.974 xx` income_ver<sub>source_only</sub> `+ 2.535 xx` income_ver<sub>verified</sub> `+ 0.021 xx` debt_to_income `+ 4.896 xx` credit_util `+ 0.387 xx` bankruptcy `+ 0.154 xx` term `+ 0.228 xx` credit_check</p>")

f1 = RT(list(zip(PRED,["0.05926","0.01946","0.06452","0.00222","0.12855","0.00018","0.01711"])),"Add &hellip;")
f2 = RT(list(zip(["income_ver","debt_to_income","credit_util","bankruptcy","issued","credit_checks"],["0.16851","0.14368","0.20046","0.13070","0.12840","0.14294"])),"Add term and &hellip;")
f3 = RT(list(zip(["income_ver","debt_to_income","bankruptcy","issued","credit_checks"],["0.24183","0.20810","0.20169","0.20031","0.21629"])),"Add term, credit_util, and &hellip;")
q=Q(); a=q.exact(0); b=q.sel(PRED,4,"preds"); c=q.sel(PRED,2,"preds"); d=q.sel(PRED,0,"preds")
e=q.sel(["No: excluding it gives the higher adjusted R² (0.25854 vs. 0.25843)","Yes: adding it improves the adjusted R²"],0)
f=q.sel(["the same model","a different model"],0)
q.write(S,"example_9.18_forward_selection_loans.txt","Example 9.18, Forward selection for the loans model",E,"- Six parts, equally weighted: the baseline adjusted R² (exact) and five\n  drop-downs following the procedure.",
 LOANS+"<p>Under <em>forward selection</em>, we start with a model with no predictors and add one predictor at a time: at each step, add the predictor that gives the highest adjusted `R^2`, as long as it improves on the current baseline.</p>\n"
 +f"<p>What is the adjusted `R^2` of the model with no predictors? {a}</p>\n"+f1+f"\n<p>Step 1: add {b}</p>\n"+f2+f"\n<p>Step 2: add {c}</p>\n"+f3+f"\n<p>Step 3: add {d}</p>\n"
 +f"<p>Continuing, we next add debt_to_income, then credit_checks, then bankruptcy. Finally, adding issued gives `R_(adj)^2 = 0.25843`, while the model with every other variable has `R_(adj)^2 = 0.25854`. Do we add issued? {e}</p>\n<p>Compared with backward elimination (Example 9.17), forward selection arrives at {f}.</p>",
 "<p>We start with the model that includes no variables; the no-predictors model always has `R_(adj)^2 = 0`. Then we fit each of the possible models with just one variable. The model with one predictor that has the largest adjusted `R^2` is the model with the term predictor (0.12855), and because this is larger than 0, we add this variable to our model.</p>\n<p>We repeat the process with a new baseline of `R_(adj)^2 = 0.12855`. The best second predictor, credit_util, has a higher adjusted `R^2` (0.20046) than the baseline, so we also add credit_util. Adding income_ver then improves the adjusted `R^2` (from 0.20046 to 0.24183), so we add income_ver to the model.</p>\n<p>We continue on in this way, next adding debt_to_income, then credit_checks, and bankruptcy. At this point, we come again to the issued variable: adding this variable leads to `R_(adj)^2 = 0.25843`, while keeping all the other variables but excluding issued leads to a higher `R_(adj)^2 = 0.25854`. This means we do not add issued. In this example, we have arrived at the same model that we identified from backward elimination.</p>")

q=Q(); a=q.sel(["income_ver","debt_to_income","credit_util","bankruptcy","term","credit_checks"],3); b=q.sel(["Keep it: its p-value (0.0035) is smaller than 0.05","Drop it: it has the largest p-value"],0)
q.write(S,"guided_practice_9.19_p_value_backward_elimination.txt","Guided Practice 9.19, Backward elimination with p-values",G,"- Two drop-downs, equally weighted.",
 LOANS+"<p>Under the p-value approach to backward elimination, we identify the predictor with the largest p-value; if that p-value is above the significance level (usually 0.05), we drop it and refit, and otherwise we stop. The model with all variables except issued:</p>\n"+NOISS+f"\n<p>Which variable would be up for elimination? {a}</p>\n<p>Would we drop that variable? {b}</p>",
 "<p>The bankruptcy predictor is up for elimination since it has the largest p-value. However, since that p-value is smaller than 0.05, we would still keep it in the model.</p>")

setup(S,"Model selection","ch_regr_mult_and_log/HTML/9-2-model-selection.html",
 [("Example 9.16","Which model is better?"),("Example 9.17","Backward elimination"),("Example 9.18","Forward selection"),("Guided Practice 9.19","Backward elimination with p-values")],
 "All 4 items fit one reading assignment. Examples 9.17 and 9.18 walk\nthrough the book's adjusted R² tables one step at a time.", software=False)

# ======================= 9.4 =======================
S = "9.4"
MK = ("<p>The <code>mariokart</code> data set has 141 Ebay auctions of Mario Kart for the Nintendo Wii. Variables: <code>price</code> (final price plus shipping, &#36;), <code>cond_new</code> (1 if new, 0 if used), <code>stock_photo</code> (1 if the auction&rsquo;s main photo is a stock photo), <code>duration</code> (auction length in days, 1 to 10), and <code>wheels</code> (number of Wii wheels included).</p>\n")
MKFULL = REGT([["(Intercept)","36.2110","1.5140","23.92",LT],["cond_new","5.1306","1.0511","4.88",LT],["stock_photo","1.0803","1.0568","1.02","0.3085"],["duration","-0.0268","0.1904","-0.14","0.8882"],["wheels","7.2852","0.5547","13.13",LT]],136)
MKF = MK+"<p>Output for the full model, with price as the outcome:</p>\n"+MKFULL

q=Q(); b0=q.rng(42.8711,42.87,"42.87"); b1=q.rng(10.8996,10.90,"10.90"); s=q.sel(["Yes: the p-value is very close to zero","No"],0)
i=q.sel(["new games sell for about $10.90 more than used games, on average","used games sell for about $10.90 more than new games","every new game sells for exactly $10.90"],0)
q.write(S,"guided_practice_9.20_condition_only_model.txt","Guided Practice 9.20, A model with only the game's condition",G,
 "- Four parts, equally weighted: the two estimates (accepts the output's\n  four decimals and the book's two), significance, and the interpretation.",
 MK+"<p>A linear regression model with the game&rsquo;s condition as the only predictor of auction price:</p>\n"+REGT([["(Intercept)","42.8711","0.8140","52.67",LT],["cond_new","10.8996","1.2583","8.66",LT]],139)
 +f"\n<p>Write down the equation (two decimal places): `hat(price)` = {b0} + {b1} &times; cond_new</p>\n<p>Is the slope statistically different from zero? {s}</p>\n<p>Interpretation of the coefficient: {i}</p>",
 "<p>The equation for the line may be written as `hat(price) = 42.87 + 10.90 xx` cond_new. Examining the regression output, we can see that the p-value for cond_new is very close to zero, indicating there is strong evidence that the coefficient is different from zero when using this simple one-variable model. The cond_new is a two-level categorical variable that takes value 1 when the game is new and value 0 when the game is used. This means the 10.90 model coefficient predicts an extra &#36;10.90 for those games that are new versus those that are used.</p>")

q=Q(); vals=[(36.2110,36.21),(5.1306,5.13),(1.0803,1.08),(-0.0268,-0.03),(7.2852,7.29)]
bs=[q.rng(a,b,f"{b:.2f}") for a,b in vals]; k=q.exact(4)
q.write(S,"guided_practice_9.21_full_model_equation.txt","Guided Practice 9.21, The full model's equation",G,
 "- Six parts, equally weighted: the five estimates (accepts the output's\n  four decimals and two-decimal rounding) and k (exact).",
 MKF+f"\n<p>Write out the model&rsquo;s equation using the point estimates (two decimal places):</p>\n<p>`hat(price)` = {bs[0]} + {bs[1]} &times; cond_new + {bs[2]} &times; stock_photo + ( {bs[3]} ) &times; duration + {bs[4]} &times; wheels</p>\n<p>How many predictors are in this model? `k` = {k}</p>",
 "<p>`hat(price) = 36.21 + 5.13 xx` cond_new `+ 1.08 xx` stock_photo `- 0.03 xx` duration `+ 7.29 xx` wheels, with the `k = 4` predictors.</p>")

q=Q(); a=q.sel(["the average difference in auction price for each additional Wii wheel, holding the other variables constant","the average price of an auction with one wheel","the number of wheels in a typical auction"],0); b=q.rng(7.2852,7.29,"7.29")
q.write(S,"guided_practice_9.22_wheels_coefficient.txt","Guided Practice 9.22, The wheels coefficient",G,"- Two parts, equally weighted: the meaning (drop-down) and the estimate.",
 MKF+f"\n<p>Let `beta_4` be the coefficient of `x_4` (Wii wheels).</p>\n<p>`beta_4` represents {a}.</p>\n<p>The point estimate `b_4` = {b}</p>",
 "<p>It is the average difference in auction price for each additional Wii wheel included when holding the other variables constant. The point estimate is `b_4 = 7.29`.</p>")

ROW = T([["51.55","1","1","3","1"]],["price","cond_new","stock_photo","duration","wheels"])
q=Q(); y=q.rng(49.62,49.6267,"49.62"); e=q.rng(1.9233,1.93,"51.55 - 49.62 = 1.93")
q.write(S,"guided_practice_9.23_residual_first_auction.txt","Guided Practice 9.23, The residual of the first auction",G,
 "- Two parts, equally weighted: the prediction (accepts 49.62, from the\n  two-decimal equation, through 49.6267, from the output) and the residual\n  (1.9233 through 1.93).",
 MKF+f"\n<p>The first observation in the data set:</p>\n{ROW}\n<p>Compute the predicted price and the residual for this auction (two decimal places).</p>\n<p>`hat(price)_1` = {y}</p>\n<p>`e_1` = {e}</p>",
 "<p>`hat(y)_1 = 36.21 + 5.13(1) + 1.08(1) - 0.03(3) + 7.29(1) = 49.62`, so `e_1 = y_1 - hat(y)_1 = 51.55 - 49.62 = 1.93`.</p>")

q=Q(); a=q.mc(["The predictors are collinear: the simple model could not control for other variables like the number of Wii wheels, so it was biased by that confounding variable.","The simple model was computed incorrectly.","Multiple regression always shrinks coefficients by half.","The condition variable was coded differently in the two models."],0)
q.write(S,"example_9.24_why_cond_new_changed.txt","Example 9.24, Why did the cond_new coefficient change?",E,"- One multiple-choice part.\n- The book refers to \"Section 9.20\"; it means Guided Practice 9.20.",
 MKF+f"\n<p>With simple linear regression (Guided Practice 9.20), the coefficient for cond_new was `b_1 = 10.90` (SE 1.26). In the full model it is 5.13. Why might there be a difference?<br/>{a}</p>",
 "<p>If we examined the data carefully, we would see that there is collinearity among some predictors. For instance, when we estimated the connection of the outcome price and predictor cond_new using simple linear regression, we were unable to control for other variables like the number of Wii wheels included in the auction. That model was biased by the confounding variable wheels. When we use both variables, this particular underlying and unintentional bias is reduced or eliminated (though bias from other confounding variables may still remain).</p>")

MKV = ["cond_new","stock_photo","duration","wheels"]
q=Q(); a=q.sel(MKV,2,"mkv"); b=q.sel(["Yes: 0.7128 is higher than the full model's 0.7108","No"],0)
q.write(S,"example_9.25_mario_kart_backward_elimination.txt","Example 9.25, Backward elimination for Mario Kart",E,"- Two drop-downs, equally weighted.",
 MKF+"\n<p>For the full model, `R_(adj)^2 = 0.7108`. Dropping each variable in turn:</p>\n"+RT(list(zip(MKV,["0.6626","0.7107","0.7128","0.3487"])),"Exclude &hellip;")
 +f"\n<p>Under backward elimination, which variable&rsquo;s removal gives the highest adjusted `R^2`? {a}</p>\n<p>Should we drop it? {b}</p>",
 "<p>The third model without duration has the highest `R_(adj)^2` of 0.7128, so we compare it to `R_(adj)^2` for the full model. Because eliminating duration leads to a model with a higher `R_(adj)^2`, we drop duration from the model.</p>")

q=Q(); a=q.sel(["No: removing any of the three would decrease the adjusted R²","Yes: stock_photo","Yes: cond_new","Yes: wheels"],0)
q.write(S,"guided_practice_9.26_eliminate_another_variable.txt","Guided Practice 9.26, Eliminate another variable?",G,"- One drop-down.",
 MK+"<p>In Example 9.25, eliminating duration gave a model with `R_(adj)^2 = 0.7128`. Dropping each remaining variable in turn:</p>\n"+RT(list(zip(["cond_new","stock_photo","wheels"],["0.6587","0.7124","0.3414"])),"Exclude duration and &hellip;")
 +f"\n<p>Should we eliminate any additional variable? {a}</p>",
 "<p>Removing any of the three remaining variables would lead to a decrease in `R_(adj)^2`, so we should not remove any additional variables from the model after we removed duration.</p>")

q=Q(); x=q.exact(0); y=q.exact(1); z=q.exact(2); p=q.num(51.77,0.01,"36.05 + 1.12 + 7.30 × 2 = 51.77")
q.write(S,"guided_practice_9.27_predict_a_price.txt","Guided Practice 9.27, Predicting a price",G,"- Four parts, equally weighted: the three predictor values (exact) and the\n  prediction (within 0.01).",
 MK+"<p>After eliminating the auction&rsquo;s duration, the reduced model is `hat(price) = 36.05 + 5.18 xx` cond_new `+ 1.12 xx` stock_photo `+ 7.30 xx` wheels.</p>\n"
 +f"<p>Predict the total price for a Mario Kart game that is used, uses a stock photo, and includes two wheels, put up for auction during the time period the data were collected.</p>\n<p>cond_new = {x}, stock_photo = {y}, wheels = {z}</p>\n<p>Predicted price: &#36;{p}</p>",
 "<p>We would plug in 0 for cond_new, 1 for stock_photo, and 2 for wheels into the equation, which would return &#36;51.77, which is the total price we would expect for the auction.</p>")

q=Q(); a=q.mc(["No: the model gives the average price we would expect, and individual auction prices still vary from one to the next.","Yes: the model's predictions are exact.","Yes: the model must be wrong if the price differs.","No: because auction prices never vary."],0)
q.write(S,"guided_practice_9.28_exact_price.txt","Guided Practice 9.28, Would the exact price be a surprise?",G,"- One multiple-choice part.",
 MK+f"<p>The reduced model predicted &#36;51.77 for a used game with a stock photo and two wheels. Would you be surprised if the seller didn&rsquo;t get the exact price predicted?<br/>{a}</p>",
 "<p>No. The model provides the average auction price we would expect, and the price for one auction to the next will continue to vary a bit (but less than what our prediction would be without the model).</p>")

setup(S,"Multiple regression case study: Mario Kart","ch_regr_mult_and_log/HTML/9-4-multiple-regression-case-study-mario-kart.html",
 [("Guided Practice 9.20","Condition-only model"),("Guided Practice 9.21","The full model's equation"),("Guided Practice 9.22","The wheels coefficient"),
  ("Guided Practice 9.23","Residual of the first auction"),("Example 9.24","Why cond_new changed"),("Example 9.25","Backward elimination"),
  ("Guided Practice 9.26","Eliminate another variable?"),("Guided Practice 9.27","Predicting a price"),("Guided Practice 9.28","Would the exact price be a surprise?")],
 "All 9 items fit one reading assignment; they follow the case study in\norder. The section's diagnostic-plot discussion (9.4.3) has no items of\nits own; Reading Check 9.3a covers the same four plots.", software=False)
print("done")
