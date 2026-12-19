"""Builds QuickKart_Deck_Explained.pdf: a page-by-page learning guide to the deck."""
import fitz, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Seg', 'C:/Windows/Fonts/segoeui.ttf'))
pdfmetrics.registerFont(TTFont('SegB', 'C:/Windows/Fonts/segoeuib.ttf'))
pdfmetrics.registerFont(TTFont('SegI', 'C:/Windows/Fonts/segoeuii.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('Seg', normal='Seg', bold='SegB', italic='SegI', boldItalic='SegB')
NAVY, TEAL, ALERT, LIGHT = HexColor('#1B2A49'), HexColor('#1A9E8F'), HexColor('#E4572E'), HexColor('#F2F4F7')

DECK = 'PunyamSwarupPadhi_QuickKart.pdf'
os.makedirs('render', exist_ok=True)
d = fitz.open(DECK)
for i, p in enumerate(d): p.get_pixmap(dpi=110).save(f'render/g{i + 1:02d}.png')

st = {
    'h0': ParagraphStyle('h0', fontName='SegB', fontSize=24, leading=30, textColor=NAVY, spaceAfter=8),
    'h1': ParagraphStyle('h1', fontName='SegB', fontSize=17, leading=22, textColor=NAVY, spaceBefore=6, spaceAfter=6),
    'h2': ParagraphStyle('h2', fontName='SegB', fontSize=12.5, leading=16, textColor=TEAL, spaceBefore=8, spaceAfter=3),
    'p': ParagraphStyle('p', fontName='Seg', fontSize=10.5, leading=15, textColor=HexColor('#222222'), spaceAfter=5),
    'b': ParagraphStyle('b', fontName='Seg', fontSize=10.5, leading=15, leftIndent=14, bulletIndent=3, spaceAfter=2, textColor=HexColor('#222222')),
    'box': ParagraphStyle('box', fontName='Seg', fontSize=10.5, leading=15, textColor=NAVY),
    'code': ParagraphStyle('code', fontName='Seg', fontSize=10, leading=14, textColor=NAVY, leftIndent=10, backColor=LIGHT, borderPadding=6, spaceBefore=4, spaceAfter=8),
}
story = []
def H0(t): story.append(Paragraph(t, st['h0']))
def H1(t): story.append(Paragraph(t, st['h1']))
def H2(t): story.append(Paragraph(t, st['h2']))
def P(t): story.append(Paragraph(t, st['p']))
def B(*items):
    for t in items: story.append(Paragraph(t, st['b'], bulletText='•'))
def CODE(t): story.append(Paragraph(t.replace('\n', '<br/>'), st['code']))
def BOX(title, t, col=TEAL):
    tbl = Table([[Paragraph(f'<b>{title}</b>', ParagraphStyle('bt', parent=st['box'], textColor=white))], [Paragraph(t, st['box'])]], colWidths=[17 * cm])
    tbl.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), col), ('BACKGROUND', (0, 1), (-1, 1), LIGHT),
                             ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8), ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
    story.append(Spacer(1, 4)); story.append(tbl); story.append(Spacer(1, 6))
def TBL(rows, widths):
    t = Table([[Paragraph(str(c), ParagraphStyle('tc', parent=st['p'], fontSize=9.5, leading=12.5, spaceAfter=0, textColor=white if i == 0 else NAVY, fontName='SegB' if i == 0 else 'Seg')) for c in r] for i, r in enumerate(rows)],
              colWidths=[w * cm for w in widths], repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), NAVY), ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, LIGHT]), ('GRID', (0, 0), (-1, -1), 0.3, HexColor('#C9CED8')),
                           ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 4), ('RIGHTPADDING', (0, 0), (-1, -1), 4)]))
    story.append(t); story.append(Spacer(1, 8))
def SLIDE(n, label):
    story.append(PageBreak())
    H1(label)
    img = Image(f'render/g{n:02d}.png', width=17 * cm, height=17 * cm * 9 / 16)
    t = Table([[img]], colWidths=[17.2 * cm]); t.setStyle(TableStyle([('BOX', (0, 0), (-1, -1), 0.6, HexColor('#C9CED8'))]))
    story.append(t); story.append(Spacer(1, 6))

# ===================== COVER
story.append(Spacer(1, 3 * cm))
H0('The QuickKart Deck, Explained Page by Page')
P('<font size=13 color="#1A9E8F"><b>A beginner\'s guide to solving a growth-analytics case: the problem, the thinking, and how every slide was built</b></font>')
story.append(Spacer(1, 0.6 * cm))
P('Prepared for Punyam Swarup Padhi, IIT (ISM) Dhanbad, as a learning companion to the CrackNontech QuickKart submission.')
story.append(Spacer(1, 0.6 * cm))
H2('How to read this guide')
B('<b>Part 1</b> explains the problem in plain language.',
  '<b>Part 2</b> explains the mindset: how to think before touching any numbers.',
  '<b>Part 3</b> walks through all 14 pages of the deck. For each page: what it says, how every number was calculated, the thinking behind it, and a lesson you can reuse.',
  '<b>Part 4</b> is a reusable checklist and practice plan for future cases and internship interviews.')
H2('A note on words you will see often')
TBL([('Term', 'Plain meaning'),
     ('Cohort', 'All customers who placed their first order in the same month (for example, "the September cohort").'),
     ('M1 repeat rate', 'Of a cohort, the % who ordered again in the next calendar month. The headline metric of this case.'),
     ('pts (percentage points)', 'The difference between two percentages. 41% → 27% is a fall of 14 pts (not 14%).'),
     ('Dark store', 'A small warehouse from which orders are picked, packed and handed to riders.'),
     ('Fill rate', '% of ordered items delivered without being missing or substituted.'),
     ('Contribution per order', 'What one order earns after its variable costs (₹38 here). Not profit, but what pays for fixed costs.'),
     ('CAC', 'Customer Acquisition Cost: marketing spend ÷ new customers gained.'),
     ('Lakh / crore', '1 lakh = 1,00,000. 1 crore = 100 lakh = 1,00,00,000.')], [4.2, 12.8])

# ===================== PART 1
story.append(PageBreak())
H0('Part 1 · The problem in brief')
P('<b>QuickKart</b> is a 10-minute grocery app. In January 2026 it launched in six Tier-2 cities: Jaipur, Lucknow, Indore, Nagpur, Bhopal and Chandigarh. New customers per month grew almost 3× (48,000 → 1,30,000). But fewer of them came back: the <b>M1 repeat rate fell from 41% (Jan cohort) to 27% (Sep cohort)</b>.')
P('During the same months, finance cut the first-order discount from ₹150 to ₹100 (May) and then to ₹75 (September). That coincidence created a debate:')
B('<b>Head of Growth:</b> "We cut the discount and repeat fell. Restore ₹150 everywhere."',
  '<b>COO:</b> "The discount only buys a first try. People don\'t come back because the first order was bad. Our network can\'t handle this volume."')
P('The CEO has <b>₹18 crore for 12 months</b> and a board target: <b>M1 of at least 35% for customers who join in June 2027</b>, without letting new-user growth stall. You are the analyst who has to settle the debate with data.')
H2('The four questions the deck must answer')
TBL([('#', 'Question', 'What it really asks'),
     ('1', 'Is the Head of Growth right?', 'How many of the 14 lost points does the discount cut explain?'),
     ('2', 'What is actually driving the decline? Does it differ by city?', 'Find the root cause, then check whether every city has the same problem.'),
     ('3', 'How should QuickKart spend ₹18 cr?', 'A costed, timed plan with its expected effect on M1 and its risks.'),
     ('4', 'What should leadership track weekly?', 'Early-warning metrics, because M1 itself is known only weeks later.')], [0.8, 6.2, 10])
H2('The data you get (Exhibits 1A–1H)')
TBL([('Exhibit', 'Contents', 'Why it matters'),
     ('1A', 'Cohorts Jan–Sep: new users, M1, discount, delivery time, fill rate', 'Shows the trend. Lets you test "did M1 fall only when the discount was cut?"'),
     ('1B', 'Sep cohort split into 6 groups by first-order speed × completeness', 'The key exhibit: shows how much the first-order experience changes repeat'),
     ('1C', 'Randomised test: ₹75 vs ₹150 in Jaipur and Indore', 'The cleanest evidence on the discount (an experiment)'),
     ('1D', 'City snapshot: stores, orders, riders, delivery, fill, stock, M1', 'Shows that different cities have different problems'),
     ('1E', 'Survey of 2,400 customers who didn\'t return', 'Customers\' own reasons; a second, independent source'),
     ('1F', 'Unit economics: ₹38 contribution/order; 14 vs 1.6 orders per year', 'Lets you put a rupee value on a repeat customer'),
     ('1G', 'Six options A–F with cost and time to impact', 'The menu for your ₹18 cr plan'),
     ('1H', 'Orders and delivery time by hour (Jaipur, Lucknow)', 'Shows WHEN the system breaks: the 5–10 PM peak')], [1.6, 7.6, 7.8])

# ===================== PART 2
story.append(PageBreak())
H0('Part 2 · The thinking: how to approach a case like this')
P('Before opening a calculator, good analysts spend time on <b>framing</b>. Most beginners skip this and drown in numbers. These are the eight habits used in this deck.')
H2('1. Start from the decision, not the data')
P('Ask: "What will the CEO <i>do</i> differently after reading my deck?" Here, she will decide where ₹18 cr goes. So every analysis must end in "therefore, spend on X, not Y". If an analysis doesn\'t change a decision, cut it.')
H2('2. Turn opinions into testable hypotheses')
P('The case hands you two opinions. Rewrite them as hypotheses and ask what you would expect to see if each were true:')
TBL([('Hypothesis', 'If true, we would see…', 'What we actually saw'),
     ('H1: the discount cut caused the fall', 'Big M1 difference between the ₹75 and ₹150 test groups; M1 falls only in months with a cut', 'Only +1.7 pts in the test; M1 fell 4 pts even with no cut (May→Jul)'),
     ('H2: bad first orders caused the fall', 'Fast, complete first orders repeat far more; M1 tracks delivery time and fill', '46% vs 9% repeat in 1B; M1 moved in step with delivery and fill in 1A')], [4.3, 6.5, 6.2])
H2('3. Size the gap before explaining it')
P('41% → 27% = <b>14 points</b>. This becomes your "budget of explanation". Every cause you find gets expressed as "X of the 14 points". It keeps you quantitative and stops vague statements like "discount matters a lot".')
H2('4. Respect the hierarchy of evidence')
CODE('Randomised experiment   >   Natural experiment   >   Correlation   >   Survey   >   Opinion\n(Exhibit 1C)               (1A: May→Jul)             (1D cities)       (1E)          (the debate)')
P('Lead with the strongest. An experiment is powerful because <b>only one thing differs between the groups</b>, so any difference in outcome is caused by that one thing.')
H2('5. Triangulate')
P('One source can mislead. When two <i>independent</i> methods (the experience data in 1B and the survey in 1E) point the same way, confidence rises sharply. Better still, a <b>back-test</b> (can your explanation rebuild the past?) makes the case almost airtight.')
H2('6. Use ratios against benchmarks, and hunt for exceptions')
P('Raw numbers ("Jaipur has 9,600 orders") mean nothing on their own. Divide by a benchmark ("1,200 per store is capacity") and you get 133%, which tells a story. Then look for the <b>exception</b> (Indore breaks the pattern) and the <b>positive outlier</b> (Chandigarh shows what "good" looks like).')
H2('7. Multiply everything out: per unit × volume × time')
P('A "₹50 credit" sounds cheap. Multiply: 38,100 orders/day × 35% qualify × ₹50 × 365 days = <b>₹24.3 crore</b>, more than the whole budget. This one habit catches most traps that case writers plant.')
H2('8. Be honest and calibrated')
P('If your numbers say 31% and the target is 35%, say 31%, give a range, and explain what 35% would require. Juries (and managers) trust analysts who don\'t oversell. "Calibrated honesty beats optimism."')
BOX('The one-sentence mindset', 'Frame the decision → turn opinions into hypotheses → size the gap → test with the strongest evidence → triangulate → find city differences → cost every option → model the future honestly → pick early-warning metrics → tell it answer-first.')
H2('The overall storyline (how the 8 slides connect)')
P('A good deck is an argument, not a collection of charts. Ours follows the <b>pyramid principle</b>: the answer comes first, then the proof.')
TBL([('Slide', 'Role in the argument'),
     ('1 Executive summary', 'Answers all 4 questions up front'),
     ('2 Discount', 'Rejects the Head of Growth\'s explanation (Q1)'),
     ('3 Real driver', 'Proves the true cause: first-order experience (Q2)'),
     ('4 City diagnosis', 'Shows the cause differs by city: capacity vs stock (Q2)'),
     ('5 Options scorecard', 'Compares levers on cost per point gained (Q3)'),
     ('6 The plan', 'Allocates the ₹18 cr by option, city and month (Q3)'),
     ('7 Impact and risks', 'Expected M1, honest range, risks and fallbacks (Q3)'),
     ('8 Dashboard', 'What to track weekly (Q4)'),
     ('A1–A5 Appendix', 'The detailed math, so the jury can verify everything')], [4.5, 12.5])
P('<b>Test of a good storyline:</b> read only the slide titles, top to bottom. They should tell the full story by themselves. Try it with our deck.')

# ===================== PART 3
story.append(PageBreak())
H0('Part 3 · The deck, page by page')
P('Each page below shows the slide, then explains four things: <b>what it says</b>, <b>how it was built</b> (with the math), <b>the thinking behind it</b>, and <b>the lesson to reuse</b>.')

# --- Title
SLIDE(1, 'Page 1 · Title slide')
H2('What it says')
P('Deck title, a one-line theme ("Fix the first order, not the discount"), team name, and member details: full name, college, graduation year, email.')
H2('How it was built and why')
B('The competition rules require team name and each member\'s name, college, graduation year and email. Missing any of them can cost marks before the jury even reads the content. Always check the rules first.',
  'The headline is the whole recommendation in seven words. Even the title slide does work: the jury knows your answer before slide 1.',
  'Dark navy background with teal accents. The same three colours (navy, teal, orange-red for alerts) are used everywhere. Consistency looks professional.')
BOX('Lesson', 'Your title can carry your thesis. "Fix the first order, not the discount" is more memorable than "QuickKart Case Analysis".')

# --- Exec summary
SLIDE(2, 'Page 2 · Slide 1: Executive summary')
H2('What it says')
P('All four answers in one view: (1) the discount explains only ~1.7 of 14 points; (2) the real driver is late and incomplete first orders, with different causes by city; (3) a ₹18 cr plan of stores, riders, stock fix and targeted credits; (4) a weekly early-warning metric. A chart compares June-2027 M1 under each scenario (do nothing 23.5%, Growth plan 24.8%, our plan 31.2%, target 35%), and an honest call says 35% is unlikely.')
H2('How it was built')
B('Written <b>last</b>, after all the analysis, but placed <b>first</b>. You can\'t summarise what you haven\'t found yet.',
  'Four boxes match the four questions in the brief, so the jury can tick them off.',
  'The scenario chart uses the model results from slide 7. It shows at a glance that the Growth plan barely helps, while ours closes most of the gap.',
  'The orange "Honest call" box takes the hardest question ("will you hit 35%?") head-on instead of hiding it.')
H2('The thinking')
P('A CEO may read only this slide. So it must stand alone: the answer, the key numbers and the risk. This is the <b>pyramid principle</b>: conclusion first, then supporting points, then detail.')
BOX('Lesson', 'Write the exec summary so that someone who reads only this slide could make the decision. Put the hardest truth on it rather than burying it on slide 7.')

# --- Q1
SLIDE(3, 'Page 3 · Slide 2: Is the Head of Growth right? (Question 1)')
H2('What it says')
P('Title: <i>Restoring ₹150 recovers only 1.7 of 14 points, and returns ₹0.34 of contribution per ₹1 spent.</i> The left chart shows the randomised test; the right chart shows M1 falling steadily whether or not the discount was cut. Four callouts give the key facts.')
H2('How it was built: the math')
P('<b>Step 1: the experiment (Exhibit 1C).</b> In September, Jaipur and Indore sign-ups were randomly given ₹75 or ₹150.')
CODE('M1 with ₹150 − M1 with ₹75 = 25.3% − 23.6% = 1.7 pts\nShare of the fall explained = 1.7 ÷ 14 = 12%')
P('Look at the same-experience groups too. Among users whose first order was fast and complete, ₹150 vs ₹75 gives 46% vs 44% (just +2). Among late orders, 14% vs 13% (+1). <b>The quality of the experience changes repeat by 30+ points; the discount by 1–2.</b>')
P('<b>Step 2: the timeline (Exhibit 1A).</b> M1: Jan 41 → Mar 39 → May 35 → Jul 31 → Sep 27. From May to July the discount stayed at ₹100, yet M1 still dropped 4 points, exactly as much as in the periods with cuts. That is a <b>natural experiment</b>: the supposed cause didn\'t change, but the effect continued.')
P('<b>Step 3: Chandigarh (Exhibit 1D).</b> Same ₹75 discount, but 40% M1 (with 15-minute delivery). A low discount clearly doesn\'t prevent high repeat.')
P('<b>Step 4: does ₹150 pay for itself? (Exhibits 1C + 1F).</b>')
CODE('Extra cost = 27,720 × ₹150 − 24,360 × ₹75 = ₹41.6 L − ₹18.3 L = ₹23.3 lakh\nExtra repeaters = 27,720 × 25.3% − 24,360 × 23.6% = 7,013 − 5,749 = 1,264\nCost per extra repeater = ₹23.3 L ÷ 1,264 = ₹1,844\n\nValue of a customer (12 months): repeater = 14 orders × ₹38 = ₹532; non-repeater = 1.6 × ₹38 = ₹61\nExtra contribution from the ₹150 group ≈ ₹8.0 lakh  →  ₹8.0 ÷ ₹23.3 = ₹0.34 back per ₹1')
P('<b>Step 5: full rollout cost.</b> 25 lakh sign-ups a year. At ₹150, 66% convert; at ₹75, 58% do:')
CODE('25,00,000 × (66% × ₹150 − 58% × ₹75) = 25,00,000 × (₹99 − ₹43.5) = ₹13.9 crore per year')
P('That is 77% of the entire budget for about 1.5 points.')
H2('The thinking')
B('Don\'t just say "the Head of Growth is wrong". Say <b>how much</b> they are right (12%). Being fair and quantified is more convincing than being dismissive.',
  'Use three independent pieces of evidence (experiment, timeline, Chandigarh) plus economics. Each one alone is weaker; together they are decisive.',
  'Note a second-order effect: ₹150 also brings 13.8% more new users (27,720 vs 24,360) into stores that are already overloaded, which could make delivery worse.')
BOX('Lesson', 'When someone senior proposes a solution, test it with (1) the best available evidence and (2) its economics. A solution can be "partly right" and still a bad use of money.')

# --- Q2
SLIDE(4, 'Page 4 · Slide 3: What actually drives repeat (Question 2)')
H2('What it says')
P('Title: <i>Late and incomplete first orders cost ~19 pts against a perfect first order; lateness is most of it.</i> The left chart shows points lost by delivery band; the right shows survey reasons; the bottom box shows the back-test.')
H2('How it was built: the decomposition (Exhibit 1B)')
P('The September cohort is split into 6 groups. The cohort\'s M1 is a <b>weighted average</b>: each group\'s share × its repeat rate, summed.')
CODE('M1 = 19%×46 + 6%×27 + 28%×32 + 12%×18 + 23%×19 + 12%×9\n   = 8.74 + 1.62 + 8.96 + 2.16 + 4.37 + 1.08 = 26.9%  (matches the 27% reported)')
P('The best possible first order (≤15 min and complete) gets 46%. The gap 46 − 26.9 = <b>19.1 pts</b> is what bad experiences cost. Each group\'s loss = share × (46 − its rate):')
CODE('>25 min orders:          23%×(46−19) + 12%×(46−9)  = 6.21 + 4.44 = 10.6 pts\n16–25 min orders:        28%×(46−32) + 12%×(46−18) = 3.92 + 3.36 =  7.3 pts\nOn time but incomplete:   6%×(46−27)                =  1.1 pts')
P('<b>What-if questions (counterfactuals):</b>')
CODE('If ALL orders were on time (completeness unchanged): 70% complete × 46 + 30% incomplete × 27 = 40.3%  → +13.4 pts\nIf ALL orders were complete (speed unchanged): 25%×46 + 40%×32 + 35%×19 = 31.0%  → +4.0 pts\nBoth together = 46%  → +19.1 pts (the 1.7-pt overlap is counted in both)')
P('So <b>speed matters about 3× more than completeness</b>, and 53% of September first orders were late or incomplete.')
H2('Triangulation (Exhibit 1E)')
P('Survey reasons: late delivery 34% + missing items 22% = <b>56% experience</b>; better prices 14% + weak offers 11% = 25% price. Customers name experience over twice as often as price. Note that "better prices elsewhere" and "offers after the first order" aren\'t about the <i>first-order</i> discount, so even the price reasons don\'t support restoring ₹150.')
H2('The back-test (the strongest move on this slide)')
P('Question: if the experience explanation is right, can it rebuild January\'s 41%? January had 14-minute average delivery and 96% fill. So I assumed a January first-order mix of 65% fast / 28% medium / 7% late, with 91% of orders complete. Then I applied the September group repeat rates:')
CODE('0.65×(0.91×46 + 0.09×27) + 0.28×(0.91×32 + 0.09×18) + 0.07×(0.91×19 + 0.09×9) = 38.7%\nAdd the discount effect (January was ₹150): 38.7 + 1.7 = 40.4%   vs   41% actual')
P('The explanation rebuilds history within 0.6 points. So of the 14-point fall: <b>≈12 pts experience, ≈1.7 pts discount, ≈0.6 rounding</b>.')
H2('The thinking')
B('An assumption (the January mix) is fine <b>if you state it and justify it</b>. Here it\'s consistent with January\'s 14-min average delivery and 96% fill. It\'s written in the slide footer.',
  'Three methods agree: the decomposition, the survey and the back-test. That is triangulation.')
BOX('Lesson', '"Weighted average + what-if" turns any segmented table into a ranking of causes. Then back-test: if your explanation can predict the past, people will trust it to predict the future.')

# --- City
SLIDE(5, 'Page 5 · Slide 4: City diagnosis (Question 2, part 2)')
H2('What it says')
P('Title: <i>Jaipur and Lucknow are short of capacity at evening peak, Indore is short of stock, and Chandigarh shows what fixing it delivers.</i> A colour-coded table (orange = bad, teal = good) plus a chart of delivery time by hour.')
H2('How it was built: benchmark ratios (Exhibit 1D)')
P('The case gives two benchmarks: a dark store handles <b>1,200 orders/day</b> within 15 minutes, and a rider handles <b>35 orders/day</b> comfortably.')
CODE('Store load = orders per store per day ÷ 1,200\n  Jaipur 1,600 ÷ 1,200 = 133%    Lucknow 1,700 ÷ 1,200 = 142%    Nagpur 108%\n  Indore 100%    Bhopal 100%    Chandigarh 800 ÷ 1,200 = 67%\nOrders per rider = orders ÷ riders\n  Jaipur 9,600 ÷ 240 = 40     Lucknow 8,500 ÷ 205 = 41.5     Chandigarh 4,000 ÷ 150 = 27\nRider gap at 35/day: Jaipur needs 9,600 ÷ 35 = 274 riders, has 240 → short by 34')
P('Reading the table:')
B('<b>Jaipur, Lucknow:</b> stores and riders both overloaded → slow (27–29 min) → lowest M1 (22–25%). <b>Fix: capacity.</b>',
  '<b>Indore (the exception):</b> load is fine and delivery is fast (20 min), but only 81% of the top-500 items are in stock and fill is 80%. M1 is still low (24%). <b>Fix: supply/inventory, not stores.</b>',
  '<b>Chandigarh (the proof):</b> 67% load, 15 min, 94% fill → 40% M1 on the same ₹75 discount. This is the "control group" that proves the theory.',
  '<b>Nagpur, Bhopal:</b> near capacity; mild problems that will get worse as volume grows.')
H2('Drilling deeper: the peak hour (Exhibit 1H)')
P('In Jaipur and Lucknow, 42–44% of all orders arrive between 5 and 10 PM, and those take 35–37 minutes vs 19–27 at other times. The system isn\'t slow all day; it <b>breaks at the evening peak</b>. That matters for the fix: you need capacity (or demand shifting) at peak, not across the whole day.')
H2('The thinking')
B('The brief asked, "Does the cause differ by city?" So the answer must be city by city, and the plan must be city-specific. One plan for all six cities would waste money (for example, stores in Indore wouldn\'t fix stock-outs).',
  'Colour-coding the table lets the eye find the problem in a second.')
BOX('Lesson', 'Always convert raw numbers into ratios against a benchmark. Then look for (1) the pattern, (2) the exception and (3) the best performer. Each one tells you something different.')

# --- Options
SLIDE(6, 'Page 6 · Slide 5: Options scorecard (Question 3, part 1)')
H2('What it says')
P('Title: <i>Capacity and stock fixes buy M1 points 3–10× cheaper than the discount; a blanket credit is a ₹24 cr trap.</i> Each option A–F gets a cost, time to impact, M1 effect, ₹ crore per point, and a verdict.')
H2('How it was built')
P('<b>Cost</b> comes from Exhibit 1G × the quantity in our plan. <b>M1 effect</b> comes from the model (explained on page 8): run the plan with and without that option and compare June-2027 M1. This is called a <b>leave-one-out</b> test. <b>₹ cr per point</b> = cost ÷ effect, a universal yardstick for comparing very different levers.')
TBL([('Option', 'Key math', 'Verdict and why'),
     ('A Restore ₹150', '₹13.9 cr ÷ 1.4 pts = ₹10.1 cr/pt', 'Reject: most expensive per point; pushes 13.8% more users into full stores'),
     ('B Stores', '6 × ₹1.6 cr = ₹9.6 cr; +3.0 pts → ₹3.2 cr/pt', 'Do: only option that adds picking/packing capacity'),
     ('C Riders', '112 riders, prorated ≈ ₹3.0 cr; +1.4 → ₹2.2 cr/pt', 'Do: but only as many as the stores can feed'),
     ('D Stock fix', '5 × ₹40 L = ₹2.0 cr; +2.1 → ₹0.9 cr/pt', 'Do: cheapest point in the case'),
     ('E Credit (all)', '38,100 × 35% × ₹50 × 365 = ₹24.3 cr/yr', 'Trap: exceeds the whole ₹18 cr budget'),
     ('E′ Targeted', 'Only new users\' bad first orders: ₹2.1 cr; +1.9 → ₹1.1 cr/pt', 'Do: protects the moment that decides repeat'),
     ('F Slow ads', 'Full cut in Jaipur + Lucknow → new users fall to 1.05 L/month', 'Breaks the "no stall" rule; use a light version in Lucknow only')], [3.0, 7.0, 7.0])
H2('The thinking')
B('<b>Stores and riders are complements.</b> Option C says riders don\'t fix in-store picking delays. Delivery time is set by whichever bottleneck is worse. Adding riders to an overloaded store just makes riders wait. So riders are sized to match store capacity.',
  '<b>Find the trap.</b> Case writers often plant an option that looks cheap per unit but is huge at scale (E). Multiplying it out catches it.',
  '<b>Read constraints into options.</b> F is economically attractive (see A5) but conflicts with the board\'s growth rule. So we use a limited version and say why.',
  'The off-peak nudge is a <b>new option we invented</b>. The rules allow that if it is costed with a stated assumption. Since its effect is our guess, it is funded as a pilot and <b>not counted</b> in the base case. That is honest.')
BOX('Lesson', 'Put every option on one yardstick (₹ per unit of outcome). It turns a debate of opinions into a ranking anyone can check.')

# --- Plan
SLIDE(7, 'Page 7 · Slide 6: The ₹18 crore plan (Question 3, part 2)')
H2('What it says')
P('A waterfall chart builds the budget line by line to exactly ₹18.00 cr. A timeline (Gantt chart) shows when each action starts and takes effect, and a "July gate" decides how the reserve is used.')
H2('The budget build')
TBL([('Line', 'Calculation', '₹ cr'),
     ('New stores: Jaipur 2, Lucknow 2, Indore 1, Nagpur 1', '6 × ₹1.6 cr', '9.60'),
     ('Riders: 112 (J35, L36, I16, N22, B3)', 'Each rider ₹3.6 L/yr, charged only for the months employed', '3.04'),
     ('Targeted credit E′, Jan–Jul', 'New users × share with bad first orders × ₹50', '2.11'),
     ('Stock fix D in 5 cities', '5 × ₹40 L', '2.00'),
     ('Peak pilot (Jaipur + Lucknow)', '₹20 × 6% of their orders, Apr–Dec (assumption)', '0.80'),
     ('Gated reserve', 'Remainder, decided at the July review', '1.05'),
     ('F-lite saving (Lucknow, Jan–Mar)', 'Half the 1G saving: ₹20 L × 3 months', '−0.60'),
     ('Net total', 'Must be ≤ ₹18 cr', '18.00')], [7.5, 7.5, 2.0])
H2('Why these choices')
B('<b>Stores where load is worst</b> (Jaipur, Lucknow), one each in Indore and Nagpur where growth will push load above capacity. None in Bhopal (lower return per rupee; on watch) or Chandigarh (spare capacity).',
  '<b>Riders sized to need at June-2027 volume</b> (orders grow +24% by June). Hiring after June is treated as normal operations, because each order already pays ₹40 for last-mile delivery while a rider costs only about ₹28 per order (₹3.6 L ÷ (35 × 365)).',
  '<b>Timing matters:</b> riders take 2 weeks, the stock fix 8 weeks, stores 10 weeks. All are live before June, the month the board measures.',
  '<b>The reserve isn\'t idle money.</b> Unspent budget doesn\'t roll over, so the reserve has a default use (extend the credit to Aug–Oct) and an alternative (more peak riders), decided at a July checkpoint.',
  '<b>Why not spend the full ₹18 cr on the "best" mix?</b> The optimiser found that spending all ₹18 cr on fixed items gives 31.4%, but spending ₹16.15 cr gives 31.2%. Keeping ₹1.85 cr flexible costs only 0.2 points, a cheap insurance policy.')
BOX('Lesson', 'A plan isn\'t a list of good ideas. It is <b>who, where, how much and when</b>, adding up exactly to the budget, with a checkpoint for changing course.')

# --- Impact
SLIDE(8, 'Page 8 · Slide 7: Expected impact and risks (Question 3, part 3)')
H2('What it says')
P('Title: <i>Base case: June-27 M1 ≈ 31% (range 27–36%), so 35% is a stretch goal, not a plan.</i> A bridge chart walks from 27% to 31.2%. A risk table gives each risk a mitigation and a trigger. Two boxes cover what 35% would take and the growth guardrail.')
H2('How the model works (in plain words)')
P('We must predict the <b>future</b> (June 2027), so we need a simple model. It has four links:')
B('<b>1. Volume grows.</b> Exhibit 1F: orders grow +40% by Dec 2027. Spread evenly from Sep 2026 (15 months), that is about <b>+24% by June 2027</b>.',
  '<b>2. Load sets delivery time.</b> Across the 6 cities, delivery minutes rise in a straight line with load (fitted line: about +0.2 min per load point). The worse of store load and rider load counts.',
  '<b>3. Delivery and fill set M1.</b> A straight-line fit on 11 data points (6 cities + 5 cohorts) gives: each extra minute of delivery costs about <b>0.63 pts</b> of M1; each extra fill point adds about <b>0.75 pts</b>. The fit is accurate to about ±2 pts.',
  '<b>4. Anchor on actuals.</b> Each city starts from its real September M1, and the model only predicts the <i>change</i>: June M1 = Sep M1 − 0.63 × (change in minutes) + 0.75 × (change in fill). This keeps it grounded.')
H2('Reading the bridge')
CODE('Sep-26 actual                         27.0%\nVolume grows +24%, nothing done       −3.5   (stores get even more overloaded)\nStores + riders                       +3.6\nStock fix (D)                         +2.3\nTargeted credit (E′)                  +1.9\nJune-27 base case                    ≈31.2%')
P('Note the first bar: <b>doing nothing makes things worse</b> (23.5%). Many teams forget growth and assume today\'s problem stays the same size.')
H2('The range and the honest call')
P('<b>Sensitivity analysis</b>: change each uncertain input (delivery ±2 min, fill ±2 pts, credit effect +2 to +6 pts, different model fits) and see how June M1 moves. With everything going right, 35.8%; with everything going wrong, 27.3%. Even with <b>unlimited money</b>, the model reaches only 32.5%, because at most 3 stores can open per city and volume keeps growing. So 35% would need about 3.8 more points, roughly 6 minutes faster delivery, which requires things beyond this budget (a second wave of stores, shifting demand away from the peak). Odds of 35% in the base case: under 15%.')
H2('Risks: each with a mitigation and a trigger')
P('A risk without a trigger is just a worry. Example: "Stores open late" → mitigation "pre-sign backup sites; extend the marketing slowdown to Jaipur" → trigger "opening more than 2 weeks late". The trigger tells management exactly when to act.')
H2('Guardrail')
P('The board said growth must not stall. With the light Lucknow slowdown, new users dip only to 1.17 lakh/month in Jan–Mar (vs the 1.21 lakh baseline) and stay above our stated floor of 1.15 lakh.')
BOX('Lesson', 'Give a base case <b>and</b> a range. If the target is out of reach, say so, quantify the gap, and say what would close it. Calibrated honesty earns more trust than a promise you can\'t keep.')

# --- Dashboard
SLIDE(9, 'Page 9 · Slide 8: Weekly dashboard (Question 4)')
H2('What it says')
P('Eight KPIs, each with a definition, June-2027 target, red-flag threshold, action if red, and owner. The top row, "predicted M1", is the early-warning signal.')
H2('The key idea: leading vs lagging metrics')
P('M1 for the June cohort can only be measured after July ends, 5–8 weeks later. If the plan is failing, that is too late to react. So we track <b>leading indicators</b>: things that move within a week and that we already know drive M1 (from slide 3).')
CODE('Predicted M1 (weekly) = Σ (share of this week\'s new users in each 1B group × that group\'s repeat rate)\nExample: if this week 30% of first orders are ≤15 min & complete, 45% are 16–25 min, … you can compute\nthe M1 you should expect five weeks before it happens.')
H2('Why each metric is there')
B('<b>Bad first orders %</b>: the root cause itself (Sep 53%, target ≤48%).',
  '<b>Peak delivery time</b>: the 5–10 PM window is where the system breaks.',
  '<b>Store load and rider load</b>: the mechanical causes of lateness.',
  '<b>Fill and top-500 stock</b>: tells you whether the stock fix works.',
  '<b>Weekly new users</b>: the board\'s growth guardrail (27.9k/week = 1.21 lakh/month).',
  '<b>Spend vs plan</b>: keeps the ₹18 cr limit honest.')
BOX('Lesson', 'A good KPI has five parts: definition, target, red-flag threshold, action and owner. Without the action and owner, it\'s just a number on a screen.')

# --- Appendix
SLIDE(10, 'Page 10 · Appendix A1: Decomposition math')
P('This slide shows the full calculation behind slide 3: the six 1B groups, each group\'s contribution to M1 (share × rate) and its loss against the 46% best case, plus the step-by-step what-ifs and the back-test formula. <b>Why an appendix?</b> The main slides stay clean, but any juror who doubts a number can check it here. Every number on a main slide should be traceable to an exhibit or an appendix line.')
BOX('Lesson', 'Main slides persuade; the appendix proves. If a juror asks "where did 13.4 come from?", you point to A1.')
SLIDE(11, 'Page 11 · Appendix A2: City capacity and rider math')
P('City by city: September orders, June orders (× 1.24 for growth), stores before and after, June store load, riders before and after, predicted June delivery, fill and M1, both with our plan and if nothing is done. The bottom box states the delivery model\'s fitted line.')
P('<b>One subtle rule:</b> riders are hired only up to the point where rider load equals store load. Riders beyond that would stand waiting outside an overloaded store. This is the "bottleneck" idea: a system is only as fast as its slowest stage.')
BOX('Lesson', 'Find the bottleneck before adding capacity. Extra capacity anywhere else is wasted.')
SLIDE(12, 'Page 12 · Appendix A3: Budget build and assumptions')
P('Every budget line with its basis, summing to exactly ₹18.00 cr, plus the key assumptions in one place: plan window Jan–Dec 2027; stores open 1 April; baseline new users = 25 lakh sign-ups ÷ 12 × 58% conversion = 1.21 lakh/month; "no stall" read as at least 1.15 lakh new users every month; how the share of bad first orders is estimated; and full store cost charged within the year (a conservative choice).')
BOX('Lesson', 'When the brief is vague ("don\'t let growth stall"), turn it into a number and write it down. The jury may disagree with your reading, but it can\'t say you ignored the issue.')
SLIDE(13, 'Page 13 · Appendix A4: Model and sensitivities')
P('The tornado chart shows how June M1 moves when each uncertain input changes, holding everything else fixed. Teal bars push M1 up and orange bars push it down. The longest bars (fill ±2 and delivery ±2) show <b>what matters most</b>: execution on delivery and stock. The right box lists all scenario results, including "unlimited money: 32.5%", which is why the 35% target is called unrealistic.')
BOX('Lesson', 'Sensitivity analysis answers "what if I\'m wrong?" It also tells management where to focus: the inputs with the longest bars.')
SLIDE(14, 'Page 14 · Appendix A5: Unit economics')
P('The money logic behind the verdicts. A repeater is worth ₹532 over 12 months; a non-repeater ₹61. A new user at today\'s 25% M1 is worth about ₹104 after the ₹75 discount; at 35% M1, about ₹151.')
CODE('Marginal CAC (what the last paid users cost) in Jaipur:\nmonthly sign-ups ≈ 25 L ÷ 12 × 23% city share ≈ 48,000;  a 50% ad cut loses 30% of them × 58% conversion ≈ 8,350 users\n₹40 L saved ÷ 8,350 users ≈ ₹478 per user   vs   value ≈ ₹104  →  those users lose money')
P('So slowing acquisition (F) would make money. It\'s limited only because the board wants growth. This is a good example of <b>separating the economic answer from the constraint</b> and showing both.')
BOX('Lesson', 'Compare what a customer costs (CAC) with what they are worth (contribution or LTV). It\'s the most basic question in growth: are we paying more for customers than they earn us?')

# ===================== PART 4
story.append(PageBreak())
H0('Part 4 · Your reusable toolkit')
H2('The 10-step checklist for any case')
TBL([('Step', 'Ask yourself', 'In this case'),
     ('1 Brief', 'What is the decision? What exactly is asked? What are the constraints?', '₹18 cr, 4 questions, 35% target, no stall'),
     ('2 Hypotheses', 'What are the competing explanations? What would each predict?', 'Discount vs experience'),
     ('3 Size', 'How big is the gap I must explain?', '14 pts'),
     ('4 Best evidence', 'Is there an experiment or a natural experiment?', '1C test, 1A May→Jul'),
     ('5 Decompose', 'Which segments drive the gap? What if each were fixed?', '1B: lateness 13.4, completeness 4.0'),
     ('6 Triangulate', 'Does a second source agree? Can I back-test?', 'Survey 56%; back-test 40.4 vs 41'),
     ('7 Segment', 'Does the cause differ by city or customer type? Ratios vs benchmarks?', 'Capacity vs stock vs healthy'),
     ('8 Options', 'Cost, speed, effect, risk, ₹ per point; any traps?', 'E = ₹24.3 cr trap'),
     ('9 Plan and model', 'Who, where, how much, when; base case, range, honesty', '31% (27–36%)'),
     ('10 Track and tell', 'Leading KPIs with owners; answer-first slides with takeaway titles', 'Predicted M1 weekly')], [2.6, 8.2, 6.2])
H2('Slide-writing rules')
B('Title = a full-sentence takeaway. Reading only the titles should tell the story.',
  'One message per slide; a chart instead of a table where you can; under ~40 words of body text.',
  'Every number sourced in the footer (exhibit or assumption).',
  'Consistent colours: one main, one accent, one alert colour for bad news.',
  'Detailed math goes in the appendix, not on the main slides.')
H2('Common beginner mistakes')
B('Restating the case for two slides (the jury already read it).',
  'Treating correlation as cause ("the discount fell and M1 fell, so…").',
  'Ignoring growth, so the baseline looks better than it is.',
  'Recommending every option. A budget forces choices; say what you <i>won\'t</i> do and why.',
  'Promising the target because it\'s the target.',
  'KPIs without thresholds, actions or owners.',
  'Unstated assumptions. Every number you invent needs a basis written next to it.')
H2('Doing it without code (Excel)')
TBL([('Task', 'Excel tool'),
     ('Weighted average of segments (1B)', '=SUMPRODUCT(shares, rates)'),
     ('Straight-line fit (delivery vs load)', '=SLOPE(y, x) and =INTERCEPT(y, x), or a chart trendline'),
     ('Fit with two drivers (M1 on delivery and fill)', '=LINEST(y, x1:x2)'),
     ('Compare plans', 'One column per plan: cost rows, a total row, an M1 row'),
     ('Sensitivities', 'Change one input cell at a time and record the result (or use Data Table)')], [7, 10])
H2('Practice plan for internship preparation')
B('<b>Daily (15 min):</b> one guesstimate. Example: "How many dark stores does a city of 30 lakh need?"',
  '<b>Weekly:</b> one full case from a free B-school casebook. Solve it before reading the solution, then compare structures.',
  '<b>Weekly:</b> remake one ugly table as a chart with a takeaway title.',
  '<b>Always:</b> explain your answer aloud in 2 minutes. If you can\'t, your structure isn\'t clear yet.',
  '<b>Vocabulary:</b> cohort, retention, churn, CAC, LTV, contribution margin, unit economics, funnel, conversion, A/B test, leading vs lagging indicator, capacity utilisation, bottleneck.')
H2('How to describe this case in an interview (about 60 seconds)')
BOX('Your pitch', '"Repeat rate fell from 41% to 27%, and leadership blamed a discount cut. Using a randomised test in the data, I showed the discount explained only 1.7 of the 14 points. Breaking the cohort down by first-order experience showed slow and incomplete orders explained about 12, and a back-test reproduced the historical numbers. By city, two cities were overloaded at the evening peak and one had stock problems. I built a ₹18 crore plan of stores, riders, inventory fixes and targeted credits, projected about 31% against a 35% target, and was explicit that 35% wasn\'t reachable without a second wave of stores. I set up weekly leading KPIs, because the real metric lags by 5–8 weeks."', NAVY)
P('That answer shows the four things every interviewer tests: <b>structure, evidence, judgement and communication</b>.')

def footer(c, doc):
    c.saveState(); c.setFont('Seg', 8.5); c.setFillColor(HexColor('#7A8494'))
    c.drawString(2 * cm, 1.2 * cm, 'QuickKart deck explained · learning guide'); c.drawRightString(A4[0] - 2 * cm, 1.2 * cm, str(doc.page)); c.restoreState()
doc = SimpleDocTemplate('QuickKart_Deck_Explained.pdf', pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm, bottomMargin=1.8 * cm,
                        title='QuickKart Deck Explained', author='Punyam Swarup Padhi')
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print('pages', len(fitz.open('QuickKart_Deck_Explained.pdf')))
