# How this case was solved, and how to solve the next one yourself

This guide uses the QuickKart deck as a worked example. Each section has two parts: **what I did** and **the general lesson** you can reuse in any case or internship problem.

---

## Part 1: What a case competition actually tests

A jury isn't checking whether you found "the right answer". It checks four things:

1. **Structure.** Did you break a messy problem into clear questions?
2. **Evidence.** Is every claim backed by data, with the strongest data used first?
3. **Judgement.** Did you make a clear recommendation and admit what's uncertain?
4. **Communication.** Can a busy CEO get the answer in 30 seconds?

Everything below serves one of these four.

---

## Part 2: The step-by-step process

### Step 0: Read the brief as a "contract"

Before touching any numbers, I pulled out three things.

- **The decision:** how to spend ₹18 crore to fix repeat rates.
- **The exact questions (4):** Is Growth right? What's the real driver, and does it vary by city? How should the ₹18 cr be spent? What should be tracked?
- **The constraints:** ₹18 cr net, no rollover, target 35% M1 for the June-2027 cohort, "don't let new-user growth stall", at most 3 stores per city, and the formatting rules (6–8 slides, title fields, file name).

**Lesson:** constraints are where most teams lose marks. Make a checklist from the brief and tick it off at the end. Our 8 main slides map one-to-one to the 4 questions plus the plan, the impact and the KPIs.

### Step 1: Turn the debate into hypotheses

The case gives you two people who disagree:
- **Head of Growth:** "The discount cut caused the fall." (Hypothesis H1)
- **COO:** "Bad delivery experience caused it." (Hypothesis H2)

A case written like this is asking you to **test both hypotheses with data**, not to pick a side on opinion.

**Lesson:** always rewrite the problem as 2–3 testable hypotheses. For each one, ask: "If this were true, what would I expect to see in the data?"
- If H1 is true: users given a bigger discount should repeat much more, and the repeat rate should fall only when the discount is cut.
- If H2 is true: users with fast, complete first orders should repeat much more, and the fall should track delivery time and fill rate.

### Step 2: Map every exhibit to a question

| Exhibit | What it is | Used for |
|---|---|---|
| 1A Cohort timeline | M1, discount, delivery, fill over time | Q1 (timing test), back-test |
| 1B M1 by first-order experience | 6 cells: speed × completeness | Q2 (main driver) |
| 1C Randomised discount test | ₹75 vs ₹150, nothing else differs | Q1 (strongest evidence) |
| 1D City snapshot | Stores, riders, orders, M1 by city | Q2 (city differences) |
| 1E Survey | Why people didn't return | Q2 (triangulation) |
| 1F Unit economics | ₹38 contribution per order, orders per customer | Q3 (is a lever worth it?) |
| 1G Options A–F | Costs and timings | Q3 (the plan) |
| 1H Orders by hour | Jaipur and Lucknow peak hours | Q2 (deeper cause) |

**Lesson:** if an exhibit isn't used, ask why it was included. Case writers rarely add data for no reason. 1H, for example, existed to show that the problem is the **evening peak**, not the whole day.

### Step 3: Analyse, using the strongest evidence first

**3a. Size the problem.** M1 fell from 41% to 27%, so there are **14 points** to explain. Every later number is compared to this.

**3b. Use the experiment first (Exhibit 1C).** Randomly assigning people to ₹75 or ₹150 means the *only* difference between the groups is the discount. That makes it causal evidence, the gold standard.
- Result: 23.6% vs 25.3%, so **+1.7 points**.
- 1.7 ÷ 14 = **12%** of the fall. The discount is a small part of the story.

> **Lesson (very important):** evidence has a hierarchy. Randomised experiment > natural experiment > correlation > survey > opinion. Lead with the strongest.

**3c. Natural experiment in the timeline (1A).** From May to July the discount *didn't change* (₹100 both months), yet M1 still fell 4 points, the same as in months when it was cut. So something else is driving the decline.

**3d. Decompose the gap (1B).** The Sep cohort's overall M1 is a **weighted average** of 6 groups:

```
M1 = Σ (share of users in group × repeat rate of group)
   = 19%×46 + 6%×27 + 28%×32 + 12%×18 + 23%×19 + 12%×9 = 26.9%
```

Then you ask "what if?" questions, called **counterfactuals**:
- If every order were on time (completeness unchanged): 70%×46 + 30%×27 = 40.3%, a gain of **+13.4 points**.
- If every order were complete (speed unchanged): a gain of **+4.0 points**.

So lateness is the biggest driver, and missing items come second.

> **Lesson:** "weighted average + what-if" is the single most useful tool in business cases. It turns a table into a cause ranking.

**3e. Triangulate with a different method (1E survey).** 56% of non-repeaters blamed lateness or missing items, and 25% blamed price or offers. A completely different data source gives the same answer, which makes the conclusion much stronger.

**3f. Back-test: can my story reproduce history?** I applied the Sep group repeat rates to a January-like order mix (mostly fast, mostly complete). That gives 38.7%, plus 1.7 for the January ₹150 discount, so **40.4% vs 41% actual**. My explanation almost exactly rebuilds the past. So ≈12 points is experience and ≈1.7 is discount.

> **Lesson:** a back-test is a strong move in front of a jury. It shows your explanation isn't just a story, because it predicts the past.

**3g. Segment by city with benchmark ratios (1D).** Raw numbers (orders, riders) mean little on their own. Divide them by the benchmark the case gives:
- Store load = orders per store per day ÷ 1,200 capacity. Jaipur is at **133%** and Lucknow at **142%**, so both are overloaded.
- Orders per rider ÷ 35 comfortable load. Jaipur's riders handle 40 a day and Lucknow's 42, so both are overloaded.
- **The exception:** Indore is fast (20 min) but has only 81% of top items in stock. That's a supply problem, not a capacity problem.
- **The proof case:** Chandigarh has spare capacity, delivers in 15 min, fills 94% of items, and gets 40% M1 on the same ₹75 discount. That one city nearly ends the debate.

> **Lesson:** always look for (1) the **ratio vs benchmark**, (2) the **exception** that breaks the pattern, and (3) the **positive outlier** that proves what "good" looks like.

**3h. Drill one level deeper (1H).** In Jaipur and Lucknow, 42–44% of orders arrive between 5 and 10 PM and take 35–37 min, against about 20 min at other times. So the real issue is **peak-hour capacity**.

### Step 4: Evaluate solutions with money, not adjectives

For every option I asked four things: **cost, time to impact, effect on M1, and risk**. Then I computed **₹ crore per M1 point**. That makes very different options comparable.

Key tools:
- **Contribution per customer (1F):** a repeater makes 14 orders × ₹38 = ₹532; a non-repeater makes 1.6 × ₹38 = ₹61.
- **Discount economics:** in the test, the ₹150 group cost ₹23.3 lakh extra and generated only ₹8.0 lakh extra contribution, so ₹0.34 back per ₹1. Rolling it out costs ₹13.9 cr a year for about 1.4 points. That's the expensive way.
- **Find the trap:** Option E (a credit on every late or missing order) looks cheap at "₹50". But 38,100 orders a day × 35% qualifying × ₹50 × 365 days = **₹24.3 cr**, which is more than the whole budget. The fix is to **target it**: credit only new users' bad first orders, for ₹2.1 cr.
- **Check every constraint:** Option F (cut marketing) saves money, but it cuts new users from 1.21 lakh to 1.05 lakh a month. That breaks the board's "no stall" rule, so it can only be used lightly (Lucknow, half strength, 3 months).

> **Lesson:** "per-unit × volume × time" reveals the hidden cost of every option. Always multiply it out.

### Step 5: Build a simple model to predict the future

The question is about the **June 2027** cohort, so you have to project forward. The model has four simple pieces:

1. **Growth:** orders grow 40% by Dec 2027, so roughly **+24% by June** (straight line). This is a headwind that many teams forget: doing nothing makes things *worse* (23.5%).
2. **Delivery time depends on load:** across the 6 cities, delivery minutes rise with the worse of store load and rider load. A straight line fits the six points closely.
3. **M1 depends on delivery and fill:** fitted on the 6 cities plus the 5 cohorts. Each extra minute costs about 0.63 points, and each fill point adds about 0.75.
4. **Anchoring:** each city starts from its *actual* Sep M1, and only the *change* is predicted. That keeps the model honest.

Then:
- **Optimizer:** I tried every combination (0–3 stores per city, riders, stock fix, credit, marketing cut) and kept the best one that fits ₹18 cr and the new-user floor. You can do the same in Excel with a few scenarios by hand.
- **Sensitivities:** what if delivery is 2 minutes worse? What if the credit works less well? That gives a **range (27–36%)**, not one fake-precise number.
- **Honesty:** the best case is about **31%**, not 35%. Even unlimited money gives only 32.5%, because stores are capped at 3 per city and volume keeps growing. Saying this clearly, and stating what 35% would require, shows **judgement**. Juries reward calibrated honesty over promises.

> **Lesson:** a model doesn't need to be fancy. It needs to be (a) built from the exhibits, (b) anchored on actuals, (c) stress-tested, and (d) explained in one sentence.

### Step 6: Decide what to track (leading vs lagging)

M1 is a **lagging** metric: you only know June's M1 in late July, about 5–8 weeks later. So I picked **leading** metrics that move within a week:
- the share of first orders that are late or incomplete
- peak-hour delivery time
- store load and rider load
- top-500 items in stock
- weekly new users (the board guardrail)

Each one needs a **target, a red-flag threshold, an action and an owner**. A KPI without an action is just decoration.

### Step 7: Tell the story

- **Answer first (pyramid principle):** slide 1 answers all 4 questions. The rest is proof.
- **Action titles:** every slide title is a full sentence takeaway ("Restoring ₹150 recovers only 1.7 of 14 points…"), not a label like "Discount Analysis". Read only the titles and you should get the whole argument.
- **One message per slide**, a chart instead of a table where possible, and few words.
- **Source footer on every slide:** which exhibit, which assumption. This satisfies the "every number must trace" rule.
- **Appendix for the math,** so the main slides stay clean while the jury can still check everything.

---

## Part 3: The mindset (10 rules to keep)

1. **Start from the decision**, not the data. "What will someone do differently after reading this?"
2. **Turn opinions into hypotheses** and test each one.
3. **Size the gap first** (14 points), then explain it piece by piece.
4. **Lead with the strongest evidence** (experiment > timeline > correlation > survey).
5. **Triangulate:** two independent sources that agree beat one perfect source.
6. **Use ratios vs benchmarks**, and look for exceptions and positive outliers.
7. **Multiply it out:** per-unit × volume × time exposes traps.
8. **Respect every constraint**, and say explicitly how you interpreted vague ones ("no stall" = at least 1.15 lakh a month).
9. **Give a range, and be honest** when the target isn't reachable. Say what it would take.
10. **Communicate answer-first**, one message per slide, every number sourced.

## Part 4: Common beginner mistakes this deck avoids

- Restating the case for 2 slides. The jury already read it.
- Treating correlation as cause ("discount fell and M1 fell, so…").
- Forgetting growth makes the baseline worse over time.
- Recommending everything. With ₹18 cr you must choose, and say why not the rest.
- Presenting 35% because it's the target, when the numbers say 31%.
- KPI lists without targets, thresholds or owners.
- Topic titles ("City Analysis") instead of takeaway titles.

## Part 5: Doing this without code

Everything here can be done in **Excel**:
- the 1B weighted average and what-ifs: SUMPRODUCT
- the fitted lines: =SLOPE(), =INTERCEPT(), or =LINEST() for two variables
- scenarios: one column per plan, with a budget total row and an M1 row
- sensitivities: change one input cell and note the result, or use Data Table

I used Python only for speed. `model.py` is the calculator, `build_deck.py` draws the slides, and `workings.xlsx` shows the same numbers in spreadsheet form. To change the deck later, edit `build_deck.py`, run it, then run `export_pdf.ps1`.

## Part 6: Practice plan for internship preparation

**Vocabulary to master:** cohort, retention / M1, churn, CAC, LTV, contribution margin, unit economics, funnel, conversion rate, A/B test, leading vs lagging indicator, capacity utilisation.

**Frameworks to know (use them as thinking aids, not scripts):**
- **Profitability:** Profit = (Price × Volume) − Costs. Which piece moved?
- **Growth / retention funnel:** acquisition → activation (first order) → retention (M1) → revenue. QuickKart was a funnel case: acquisition was fine, retention broke.
- **Root-cause tree:** keep asking "why?" until you reach something you can act on (M1 fell → bad first orders → late deliveries → overloaded stores at peak).
- **Option evaluation:** cost, impact, speed, risk, and ₹ per unit of impact.

**Weekly drill (about 4 hours):**
1. One guesstimate a day, 15 min (e.g., "How many dark stores does Jaipur need?").
2. One full case a week from a casebook (IIM, ISB or other B-school casebooks are free online). Solve it before reading the answer.
3. Rebuild one slide a week: take a messy table and turn it into a chart with an action title.
4. Explain your answer aloud in 2 minutes. If you can't, your structure isn't clear yet.

**How to talk about this case in an interview (about 60 seconds):**
> "Repeat rate fell from 41% to 27%, and leadership blamed a discount cut. I used a randomised test in the data to show the discount explained only 1.7 of the 14 points. Breaking the cohort down by first-order experience showed slow and incomplete orders explained about 12, and a back-test reproduced the historical numbers. By city, two cities were overloaded at the evening peak and one had stock problems. I built a ₹18 crore plan of stores, riders, inventory and targeted credits, projected about 31% against a 35% target, and was explicit that 35% wasn't reachable without a second wave of stores. Then I set up leading weekly KPIs, because the real metric lags by 5–8 weeks."

That answer shows structure, evidence, judgement and communication: the four things every interviewer is testing.
