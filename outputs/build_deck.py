"""Builds PunyamSwarupPadhi_QuickKart.pptx from numbers.json. Edit TEAM below, rerun: python build_deck.py ; then export_pdf.ps1"""
import json
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

TEAM = dict(name='Punyam Swarup Padhi', members=[('Punyam Swarup Padhi', 'IIT (ISM) Dhanbad', '2028', 'punyampadhi603@gmail.com')])
N = json.load(open('numbers.json'))
NAVY, TEAL, ALERT = RGBColor(0x1B, 0x2A, 0x49), RGBColor(0x1A, 0x9E, 0x8F), RGBColor(0xE4, 0x57, 0x2E)
GREY, LIGHT, TL, AL, WHITE = RGBColor(0x5F, 0x6B, 0x7D), RGBColor(0xF2, 0xF4, 0xF7), RGBColor(0xD3, 0xEF, 0xEB), RGBColor(0xFB, 0xDF, 0xD7), RGBColor(255, 255, 255)
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BL = prs.slide_layouts[6]
q1, q2, pr, c = N['q1'], N['q2'], N['plan_result'], N['plan_result']['cost']
JUN = pr['traj'][5]; RES = round(18 - c['net'] - 0.8, 2)

def tb(s, x, y, w, h, text, size=14, bold=False, color=NAVY, align=PP_ALIGN.LEFT, fill=None, anchor=MSO_ANCHOR.TOP, line=None):
    sh = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)) if fill else s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if fill:
        sh.fill.solid(); sh.fill.fore_color.rgb = fill
        if line: sh.line.color.rgb = line
        else: sh.line.fill.background()
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ('margin_left', 'margin_right'): setattr(tf, m, Inches(0.1))
    for m in ('margin_top', 'margin_bottom'): setattr(tf, m, Inches(0.05))
    paras = text if isinstance(text, list) else [text]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); para.alignment = align
        runs = p if isinstance(p, list) else [(p, bold, color)]
        for r in runs:
            t, b, col = (r + (bold, color))[:3] if isinstance(r, tuple) else (r, bold, color)
            run = para.add_run(); run.text = t; run.font.size = Pt(size); run.font.bold = b; run.font.color.rgb = col; run.font.name = 'Calibri'
    return sh

def slide(title, n, foot):
    s = prs.slides.add_slide(BL)
    s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.12)).fill.solid()
    s.shapes[-1].fill.fore_color.rgb = TEAL; s.shapes[-1].line.fill.background()
    tb(s, 0.45, 0.28, 12.4, 1.0, title, 24, True, NAVY, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, 0.45, 6.88, 11.6, 0.55, foot, 12, False, GREY, anchor=MSO_ANCHOR.BOTTOM)
    tb(s, 12.3, 7.0, 0.8, 0.4, str(n), 12, False, GREY, PP_ALIGN.RIGHT)
    return s

def chart(s, kind, x, y, w, h, cats, series, colors, legend=True, labels=True, fmt='0.0', maxv=None, minv=None, gap=60, overlap=None, size=12):
    cd = CategoryChartData(); cd.categories = cats
    for name, vals in series: cd.add_series(name, vals)
    ch = s.shapes.add_chart(kind, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    ch.font.size = Pt(size); ch.font.name = 'Calibri'; ch.font.color.rgb = NAVY
    ch.has_legend = legend and len(series) > 1
    if ch.has_legend: ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(12)
    plot = ch.plots[0]
    if hasattr(plot, 'gap_width'): plot.gap_width = gap
    if overlap is not None: plot.overlap = overlap
    for i, ser in enumerate(plot.series):
        col = colors[i]
        if col is None:
            ser.format.fill.background(); ser.format.line.fill.background(); continue
        if kind in (XL_CHART_TYPE.LINE_MARKERS, XL_CHART_TYPE.LINE):
            ser.format.line.color.rgb = col; ser.format.line.width = Pt(2.5); ser.smooth = False
            ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = col; ser.marker.format.line.color.rgb = col
        else:
            ser.format.fill.solid(); ser.format.fill.fore_color.rgb = col
        if labels:
            ser.data_labels.show_value = True; ser.data_labels.number_format = fmt; ser.data_labels.number_format_is_linked = False
            ser.data_labels.font.size = Pt(12); ser.data_labels.font.color.rgb = NAVY
    va = ch.value_axis; va.has_major_gridlines = False; va.visible = False
    if maxv is not None: va.maximum_scale = maxv
    if minv is not None: va.minimum_scale = minv
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(size); ca.format.line.color.rgb = RGBColor(0xBF, 0xC5, 0xD0)
    return ch

def table(s, x, y, w, h, rows, widths, size=12, fills=None, hdr=NAVY):
    t = s.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(h)).table
    for j, wd in enumerate(widths): t.columns[j].width = Inches(wd)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            cell = t.cell(i, j); cell.text = str(v); cell.margin_left = cell.margin_right = Inches(0.06); cell.margin_top = cell.margin_bottom = Inches(0.03)
            p = cell.text_frame.paragraphs[0]; p.font.size = Pt(size); p.font.name = 'Calibri'
            p.font.bold = i == 0; p.font.color.rgb = WHITE if i == 0 else NAVY
            cell.fill.solid(); cell.fill.fore_color.rgb = hdr if i == 0 else (WHITE if i % 2 else LIGHT)
            if fills and (i, j) in fills: cell.fill.fore_color.rgb = fills[(i, j)]
    return t

# ---------------- TITLE
s = prs.slides.add_slide(BL)
bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height); bg.fill.solid(); bg.fill.fore_color.rgb = NAVY; bg.line.fill.background()
tb(s, 0.8, 1.3, 11.5, 0.6, 'QUICKKART  ·  TIER-2 RETENTION', 16, True, TEAL)
tb(s, 0.8, 1.9, 11.5, 1.6, 'Fix the first order, not the discount', 44, True, WHITE)
tb(s, 0.8, 3.3, 11.5, 0.6, 'How to spend ₹18 crore to rebuild M1 repeat in six Tier-2 cities', 20, False, WHITE)
tb(s, 0.8, 4.5, 11.5, 0.5, 'Team: ' + TEAM['name'], 18, True, TEAL)
for i, (nm, col, yr, em) in enumerate(TEAM['members']):
    tb(s, 0.8, 5.05 + i * 0.45, 11.5, 0.45, f'{nm}  ·  {col}  ·  Graduating {yr}  ·  {em}', 16, False, WHITE)
tb(s, 0.8, 6.7, 11.5, 0.4, 'CrackNontech Case Competition  ·  All figures from Exhibits 1A–1H or stated assumptions', 12, False, RGBColor(0xB8, 0xC2, 0xD6))

# ---------------- 1 EXEC SUMMARY
s = slide(f'The ₹75 discount cut explains ~{q1["test_lift"]} of the 14 lost points; slow, incomplete first orders explain ~12. Our ₹18 cr plan lifts June-27 M1 to ~{JUN:.0f}%', 1,
          'Sources: Ex 1A–1H; model.py (city model fitted on Ex 1A + 1D). Range = combined sensitivities on Appendix A4.')
boxes = [('1  Is Growth right?', f'Mostly no. A randomised test: ₹150 vs ₹75 = +{q1["test_lift"]} pts, only {q1["share_of_fall"]:.0f}% of the 14-pt fall. Restoring it costs ₹{q1["rollout_cr"]:.1f} cr/yr.', NAVY),
         ('2  Real driver', 'First-order experience: late (>25 min) or incomplete orders. Jaipur & Lucknow are out of store capacity at 5–10 PM; Indore is out of stock.', NAVY),
         ('3  ₹18 cr plan', f'6 dark stores, 112 riders, stock fix in 5 cities, ₹50 credit on bad first orders. No blanket discount. ₹{RES} cr held behind a July gate.', TEAL),
         ('4  Track weekly', 'The predicted-M1 score from first-order quality (≤15 min and complete) gives the M1 signal 5 weeks before M1 itself can be read.', TEAL)]
for i, (h, b, col) in enumerate(boxes):
    x = 0.45 + i * 3.13
    tb(s, x, 1.55, 3.0, 0.55, h, 16, True, WHITE, fill=col, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, x, 2.1, 3.0, 1.55, b, 14, False, NAVY, fill=LIGHT, anchor=MSO_ANCHOR.TOP)
ch = chart(s, XL_CHART_TYPE.BAR_CLUSTERED, 0.45, 3.85, 4.6, 2.9, ['Board target', 'Our plan', 'Growth plan (A)', 'Do nothing'],
           [('June-27 M1 %', [35, JUN, N['hog']['jun'], N['do_nothing']['jun']])], [GREY], legend=False, fmt='0.0', gap=45, minv=0, maxv=40)
for i, col in ((0, ALERT), (1, TEAL), (2, GREY), (3, GREY)):
    p = ch.plots[0].series[0].points[i]; p.format.fill.solid(); p.format.fill.fore_color.rgb = col
ch.has_title = True; ch.chart_title.text_frame.text = 'June-27 cohort M1 (%)'; ch.chart_title.text_frame.paragraphs[0].font.size = Pt(13); ch.chart_title.text_frame.paragraphs[0].font.bold = True
tb(s, 5.3, 3.95, 7.6, 2.75, [[('Honest call on the board target: ', True, ALERT), (f'June-27 M1 ≈ {JUN:.0f}% in our base case (range {N["sens"]["worst_combo"]:.0f}–{N["sens"]["best_combo"]:.0f}%), vs {N["do_nothing"]["jun"]:.1f}% if we do nothing and {N["hog"]["jun"]:.1f}% under the Growth plan. ', False, NAVY)],
                               [(f'We put a 35% result at under 15% likely. Even unlimited stores reach only {N["unlimited"]["m1"]:.1f}%, so 35% needs a second wave of stores plus off-peak demand shaping.', False, NAVY)]],
   15, fill=AL, anchor=MSO_ANCHOR.MIDDLE)

# ---------------- 2 Q1
s = slide(f'Restoring ₹150 recovers only {q1["test_lift"]} of 14 points, and returns ₹{q1["return_per_rupee"]} of contribution per ₹1 spent', 2,
          f'Sources: Ex 1C (randomised, Jaipur+Indore Sep sign-ups), 1A, 1D, 1F. Contribution = ₹38/order × 14 orders (repeater) or 1.6 (non-repeater). Rollout = 25 L sign-ups × (66%×₹150 − 58%×₹75).')
tb(s, 0.45, 1.35, 6.2, 0.4, 'Ex 1C test: M1 repeat by first-order discount (%)', 14, True)
chart(s, XL_CHART_TYPE.COLUMN_CLUSTERED, 0.45, 1.7, 6.2, 3.1, ['All new users', '≤15 min & complete', '>25 min late'],
      [('₹75', [23.6, 44, 13]), ('₹150', [25.3, 46, 14])], [GREY, TEAL], fmt='0.0', gap=80, overlap=-10)
tb(s, 6.95, 1.35, 6.0, 0.4, 'Ex 1A: M1 falls 4 pts every 2 months, cut or no cut', 14, True)
ch = chart(s, XL_CHART_TYPE.LINE_MARKERS, 6.95, 1.7, 5.95, 3.1, ['Jan ₹150', 'Mar ₹150', 'May ₹100', 'Jul ₹100', 'Sep ₹75'], [('M1 %', [41, 39, 35, 31, 27])], [NAVY], fmt='0', minv=20, maxv=45)
ch.plots[0].series[0].data_labels.position = XL_LABEL_POSITION.ABOVE
kp = [(f'+{q1["test_lift"]} pts', f'= {q1["share_of_fall"]:.0f}% of the fall; the same-experience arms differ by only 1–2 pts'),
      ('−4 pts', 'May→Jul, with no discount change at all'),
      ('40%', 'Chandigarh M1 on the same ₹75 offer, with 15-min delivery'),
      (f'₹{q1["cost_per_extra_repeater"]:,}', f'per extra repeater; ₹{q1["extra_cost_L"]} L buys ₹{q1["contrib_gain_L"]} L of contribution; ₹{q1["rollout_cr"]:.1f} cr/yr if rolled out')]
for i, (k, t) in enumerate(kp):
    x = 0.45 + i * 3.13
    bx = tb(s, x, 5.0, 3.0, 1.75, [[(k, True, ALERT if i == 3 else TEAL)], [(t, False, NAVY)]], 14, fill=LIGHT)
    bx.text_frame.paragraphs[0].runs[0].font.size = Pt(22)

# ---------------- 3 Q2 driver
s = slide('Late and incomplete first orders cost ~19 pts against a perfect first order; lateness is most of it', 3,
          'Sources: Ex 1B (Sep cohort cells), 1E (n=2,400 non-repeaters). Back-test assumes a Jan first-order mix of 65/28/7% across the ≤15/16–25/>25 min bands and 91% complete orders (Jan fill 96%).')
tb(s, 0.45, 1.35, 6.3, 0.4, 'Sep cohort: M1 points lost vs a ≤15-min, complete order (46%)', 14, True)
chart(s, XL_CHART_TYPE.BAR_CLUSTERED, 0.45, 1.75, 6.3, 2.6, ['On time but incomplete', '16–25 min', '>25 min'],
      [('pts lost', [q2['loss_ontime_incomplete'], q2['loss_16_25'], q2['loss_gt25']])], [ALERT], fmt='0.0', gap=50)
tb(s, 0.45, 4.45, 6.3, 0.9, f'Making every order on time alone: +{q2["fix_late"]} pts. Making every order complete alone: +{q2["fix_complete"]} pts. {q2["bad_first_order_pct"]}% of Sep first orders were late or incomplete.', 14, fill=LIGHT)
tb(s, 7.05, 1.35, 5.9, 0.4, 'Why non-repeaters left (Ex 1E, % of respondents)', 14, True)
chart(s, XL_CHART_TYPE.BAR_CLUSTERED, 7.05, 1.75, 5.9, 2.6, ['Other / app', 'Kirana / not urgent', 'Price / offers', 'Late or missing items'],
      [('%', [7, 12, 25, 56])], [GREY], fmt='0', gap=50)
s.shapes[-1].chart.plots[0].series[0].points[3].format.fill.solid(); s.shapes[-1].chart.plots[0].series[0].points[3].format.fill.fore_color.rgb = ALERT
tb(s, 7.05, 4.45, 5.9, 0.9, 'Customers name experience 2× more often than price, and the price reasons are not about the first-order discount.', 14, fill=LIGHT)
tb(s, 0.45, 5.55, 12.45, 1.15, [[('Back-test: ', True, TEAL), (f'Sep cell rates × a Jan-like first-order mix gives {q2["backtest_jan_exp"]}%; adding the ₹150 effect (+1.7) gives {q2["backtest_with_disc"]}% vs 41% actual. ', False, NAVY),
                                ('So of the 14-pt fall, ≈12 pts is experience, ≈1.7 is discount, and ≈0.6 is rounding or other.', True, NAVY)]], 14, fill=TL, anchor=MSO_ANCHOR.MIDDLE)

# ---------------- 4 City diagnosis
s = slide('Jaipur and Lucknow are short of capacity at evening peak, Indore is short of stock, and Chandigarh shows what fixing it delivers', 4,
          'Sources: Ex 1D (Sep-26), 1H. Store load = orders/store/day ÷ 1,200; rider load = orders/rider/day vs 35 (1D benchmarks). Hour-band data exists only for Jaipur and Lucknow.')
diag = [('Jaipur', 'Stores + riders', '+2 stores, +35 riders, D'), ('Lucknow', 'Stores + riders', '+2 stores, +36 riders, D, F-lite'), ('Indore', 'Stock (top-500 81%)', 'D first, +1 store, +16 riders'),
        ('Nagpur', 'Mild overload', '+1 store, +22 riders, D'), ('Bhopal', 'At capacity', 'D, +3 riders; watch'), ('Chandigarh', 'Healthy (benchmark)', 'None')]
rows = [('City', 'Store load', 'Orders / rider', 'Delivery min', 'Fill', 'Top-500', 'M1', 'Main problem', 'Fix (plan)')]
sl, rl = q2['store_load'], q2['rider_load']
import model as M
for i, (cname, dg, fx) in enumerate(diag):
    rows.append((cname, f'{sl[i]:.0f}%', f'{rl[i]:.0f}', int(M.DEL[i]), f'{M.FILL[i]}%', f'{M.TOP5[i]}%', f'{M.M1[i]}%', dg, fx))
fills = {}
for i in range(1, 7):
    for j, bad, ok in ((1, sl[i - 1] > 105, sl[i - 1] <= 70), (2, rl[i - 1] > 36, rl[i - 1] < 30), (3, M.DEL[i - 1] >= 25, M.DEL[i - 1] <= 16),
                       (4, M.FILL[i - 1] <= 85, M.FILL[i - 1] >= 93), (5, M.TOP5[i - 1] <= 91, M.TOP5[i - 1] >= 95), (6, M.M1[i - 1] <= 25, M.M1[i - 1] >= 35)):
        if bad: fills[(i, j)] = AL
        elif ok: fills[(i, j)] = TL
table(s, 0.45, 1.4, 8.1, 3.6, rows, [1.05, 0.75, 0.8, 0.8, 0.6, 0.75, 0.55, 1.35, 1.45], 12, fills)
tb(s, 8.8, 1.35, 4.1, 0.4, 'Ex 1H: avg delivery by time band (min)', 14, True)
chart(s, XL_CHART_TYPE.COLUMN_CLUSTERED, 8.8, 1.7, 4.1, 3.3, ['7–11 AM', '11–5 PM', '5–10 PM', '10 PM–1'],
      [('Jaipur', [21, 19, 35, 24]), ('Lucknow', [22, 21, 37, 27])], [NAVY, ALERT], fmt='0', gap=60, overlap=-10, size=12)
tb(s, 0.45, 5.25, 12.45, 1.45, [[('Peak is the problem: ', True, ALERT), ('42–44% of Jaipur/Lucknow orders arrive 5–10 PM and take 35–37 min, against 19–27 min in every other band. ', False, NAVY)],
                                [('Indore is the exception: ', True, TEAL), ('it is quick (20 min) but fills only 80% of items, so it needs supply, not stores. ', False, NAVY),
                                 ('Chandigarh: ', True, TEAL), ('67% load, 15 min, 94% fill → 40% M1 on the same ₹75 offer.', False, NAVY)]], 14, fill=LIGHT)

# ---------------- 5 Options scorecard
L = N['loo']
s = slide('Capacity and stock fixes buy M1 points 3–10× cheaper than the discount; a blanket credit is a ₹24 cr trap', 5,
          'Effect = June-27 cohort M1 with vs without the option inside our plan (model.py, leave-one-out; stores and riders work together, so the effects don\'t add up exactly). Costs from Ex 1G. F floor = 1.15 L new users/month.')
opts = [('A  Restore ₹150', f'₹{q1["rollout_cr"]:.1f} cr/yr', 'Immediate', f'+{L["A_all"]:.1f}', f'{q1["rollout_cr"] / L["A_all"]:.1f}', 'Reject: adds 13.8% users into full stores'),
        ('B  New dark stores', f'₹{c["stores"]:.1f} cr (6)', '10 weeks', f'+{L["stores"]:.1f}', f'{c["stores"] / L["stores"]:.1f}', 'Do: Jaipur 2, Lucknow 2, Indore 1, Nagpur 1'),
        ('C  More riders', f'₹{c["riders"]:.1f} cr (112)', '2 weeks', f'+{L["riders"]:.1f}', f'{c["riders"] / L["riders"]:.1f}', 'Do: sized to new store capacity'),
        ('D  Inventory / supply', f'₹{c["D"]:.1f} cr (5 cities)', '8 weeks', f'+{L["D"]:.1f}', f'{c["D"] / L["D"]:.1f}', 'Do: all but Chandigarh; Indore first'),
        ('E  Late/missing credit', f'₹{N["E_all_cr"]} cr/yr if all', 'Immediate', '—', '—', 'Trap: over budget (38.1k × 35% × ₹50)'),
        ('E′ Targeted credit', f'₹{c["E"]:.1f} cr (Jan–Jul)', 'Immediate', f'+{L["E"]:.1f}', f'{c["E"] / L["E"]:.1f}', 'Do: new users\' bad first orders only'),
        ('F  Slow acquisition', f'Saves ₹{N["F_full_save"]:.1f} cr (J+L, 3 mo)', 'Immediate', '≈0', '—', 'Full: breaks floor (1.05 L/mo). Lite: Lucknow')]
rows = [('Option', 'Cost (12 mo)', 'Time to impact', 'June M1 pts', '₹ cr / pt', 'Verdict')] + opts
fills = {(1, 5): AL, (5, 5): AL, (7, 5): AL}
for r_ in (2, 3, 4, 6): fills[(r_, 5)] = TL
table(s, 0.45, 1.4, 12.45, 4.4, rows, [2.2, 2.35, 1.4, 1.25, 1.05, 4.2], 13, fills)
tb(s, 0.45, 6.0, 12.45, 0.75, [[('Also tested: ', True, TEAL), ('an off-peak nudge (₹20 per order moved out of 5–10 PM, 6% of J+L orders, ₹0.8 cr). The effect is our assumption, so we fund it as a pilot and leave it out of the base case.', False, NAVY)]], 13, fill=LIGHT)

# ---------------- 6 Plan
s = slide(f'The ₹18 cr plan puts capacity in Jaipur and Lucknow and stock in Indore, bridges with credits, and holds ₹{RES} cr behind a July gate', 6,
          'Stores counted at the full ₹1.6 cr each (fit-out + 12 months). Riders hired Jan–Jun to need at June-27 volumes (+24%), prorated at ₹3.6 L/yr; hiring after June is BAU, since ₹28/order is below the ₹40 last-mile cost (1F).')
items = [('New stores (B)', c['stores']), ('Riders (C)', c['riders']), ('Targeted credit (E′)', c['E']), ('Stock fix (D)', c['D']), ('Peak pilot', 0.8), ('Gated reserve', RES), ('F-lite saving', c['F'])]
cum, base_, vis = 0, [], []
for k, v in items:
    if v >= 0: base_.append(cum); vis.append(v); cum += v
    else: cum += v; base_.append(cum); vis.append(-v)
cats = [k for k, _ in items] + ['Net total']
base_.append(0); vis.append(round(cum, 2))
tb(s, 0.45, 1.35, 6.3, 0.4, 'Budget build, ₹ crore (net of F-lite saving)', 14, True)
ch = chart(s, XL_CHART_TYPE.BAR_STACKED, 0.45, 1.7, 6.3, 4.0, cats[::-1], [('b', base_[::-1]), ('v', vis[::-1])], [None, TEAL], legend=False, fmt='0.00', gap=40)
ch.plots[0].series[0].data_labels.show_value = False
pts = ch.plots[0].series[1].points
pts[0].format.fill.solid(); pts[0].format.fill.fore_color.rgb = NAVY
pts[1].format.fill.solid(); pts[1].format.fill.fore_color.rgb = ALERT
ch.category_axis.reverse_order = False
tb(s, 0.45, 5.75, 6.3, 0.95, f'By city: Jaipur ₹4.5 cr · Lucknow ₹3.97 cr net · Indore ₹2.43 cr · Nagpur ₹2.59 cr · Bhopal ₹0.51 cr · Tier-2-wide (credit, pilot, reserve) ₹3.96 cr.', 13, fill=LIGHT)
# Gantt
tb(s, 7.0, 1.35, 5.9, 0.4, 'Timeline, 2027', 14, True)
months = 'JFMAMJJASOND'; gx, gw = 9.2, 3.7; mw = gw / 12
for i, m in enumerate(months): tb(s, gx + i * mw, 1.75, mw, 0.3, m, 12, True, GREY, PP_ALIGN.CENTER)
gantt = [('Riders hired', 0, 6, TEAL, 'live wk 2'), ('Stock fix (D)', 0, 12, TEAL, 'live Mar'), ('6 stores build→open', 0, 12, NAVY, 'open Apr'),
         ('Credit E′ (new users)', 0, 7, TEAL, ''), ('F-lite Lucknow', 0, 3, ALERT, ''), ('Peak pilot J+L', 3, 12, GREY, ''), ('July gate: reserve', 6, 10, ALERT, '')]
for r_, (lab, a, b, col, note) in enumerate(gantt):
    y = 2.1 + r_ * 0.52
    tb(s, 7.0, y, 2.2, 0.45, lab, 12, False, NAVY, anchor=MSO_ANCHOR.MIDDLE)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(gx + a * mw), Inches(y + 0.08), Inches((b - a) * mw), Inches(0.3)); bar.fill.solid(); bar.fill.fore_color.rgb = col; bar.line.fill.background()
    if lab.startswith('6 stores') or lab.startswith('Stock'):
        light = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(gx), Inches(y + 0.08), Inches((3 if lab.startswith('6') else 2) * mw), Inches(0.3)); light.fill.solid(); light.fill.fore_color.rgb = RGBColor(0xBF, 0xC5, 0xD0); light.line.fill.background()
tb(s, 7.0, 5.75, 5.9, 0.95, [[('July gate: ', True, ALERT), ('if predicted M1 is on track, the reserve extends E′ to Aug–Oct (₹1.57 cr for 5 months). If not, it funds riders for the peak. No Option A, nothing new in Chandigarh.', False, NAVY)]], 13, fill=AL)

# ---------------- 7 Impact & risks
br = N['bridge']; sens = N['sens']
s = slide(f'Base case: June-27 M1 ≈ {JUN:.0f}% (range {sens["worst_combo"]:.0f}–{sens["best_combo"]:.0f}%), so 35% is a stretch goal, not a plan', 7,
          f'model.py: M1 moves −0.63 pt per extra minute of delivery and +0.75 pt per fill point (fit on 1A+1D, ±2 pts). Credit effect +4 pts on credited users (range 2–6, assumption). Context: compensation raises repurchase via perceived fairness (Gelbrich & Roschk 2011, J. Service Research meta-analysis).')
labels = ['Sep-26', 'Growth +24%', 'Stores+riders', 'Stock fix', 'Credit E′', 'Jun-27']
vals = [b[1] for b in br]
bases, ups, downs, cum = [], [], [], 0
for i, v in enumerate(vals):
    if i in (0, len(vals) - 1): bases.append(0); ups.append(v); downs.append(0); cum = v
    elif v < 0: cum += v; bases.append(cum); ups.append(0); downs.append(-v)
    else: bases.append(cum); ups.append(v); downs.append(0); cum += v
tb(s, 0.45, 1.35, 6.3, 0.4, 'M1 bridge, Sep-26 → June-27 cohort (%, pts)', 14, True)
ch = chart(s, XL_CHART_TYPE.COLUMN_STACKED, 0.45, 1.7, 6.3, 3.2, labels, [('b', bases), ('up', ups), ('down', downs)], [None, TEAL, ALERT], legend=False, fmt='0.0;;;', gap=40, minv=0, maxv=36)
ch.plots[0].series[0].data_labels.show_value = False
ch.plots[0].series[2].data_labels.number_format = '"−"0.0;;;'; ch.plots[0].series[1].data_labels.number_format = '"+"0.0;;;'
for i in (0, 5):
    pass
for i in (0, 5): p = ch.plots[0].series[1].points[i]; p.format.fill.solid(); p.format.fill.fore_color.rgb = NAVY
for i, xx in ((0, 0.62), (5, 5.52)):
    tb(s, xx, 1.95 + (36 - vals[i]) / 36 * 2.55 - 0.42, 1.0, 0.35, f'{vals[i]:.1f}%', 14, True, NAVY, PP_ALIGN.CENTER)
tb(s, 0.45, 5.0, 6.3, 1.7, [[('What 35% would take: ', True, ALERT), (f'+{35 - JUN:.1f} pts more, roughly 6 min faster delivery. Unlimited stores and riders (₹{N["unlimited"]["cost"]:.0f} cr) reach only {N["unlimited"]["m1"]:.1f}%. ', False, NAVY)],
                               [('Ask: ', True, NAVY), ('a 2nd store wave in H2-27 and scaled peak shaping. Base-case odds of 35%: <15%.', False, NAVY)]], 13, fill=AL)
risks = [('Risk', 'Mitigation / fallback', 'Trigger'),
         ('Stores slip past April', 'Pre-sign 2 backup sites; extend F-lite to Jaipur', 'Opening > 2 wks late'),
         ('Growth > +24% in J/L', 'Use reserve for peak riders; F-lite while load is high', 'Load > 1,550/store/day'),
         ('Stock fix underdelivers', 'Supplier escalation; reallocate Indore SKUs', 'Top-500 < 92% at wk 10'),
         ('New-user floor breached', 'Lift F-lite; never use full F', '< 26.5k new users/wk'),
         ('Credit has no effect', 'Stop E′ at July gate; move cash to riders', 'Credited M1 ≤ non-credited')]
table(s, 7.0, 1.4, 5.9, 3.6, risks, [1.9, 2.55, 1.45], 12)
tb(s, 7.0, 5.15, 5.9, 1.55, [[('Guardrails hold: ', True, TEAL), (f'new users stay at 1.17 L/mo in Jan–Mar and 1.21 L after (floor 1.15 L). Do nothing: {N["do_nothing"]["jun"]}%. Growth plan: {N["hog"]["jun"]}% for ₹{N["hog"]["cost"]:.1f} cr.', False, NAVY)]], 13, fill=TL)

# ---------------- 8 Dashboard
d = N['dash']
s = slide('Track the quality of first orders every week: it signals M1 five weeks before M1 can be measured', 8,
          f'M1 for a cohort is known only at the end of the following month (5–8 weeks). Predicted M1 = Ex 1B cell rates × that week\'s first-order mix. Targets are model.py June-27 values (base case).')
rows = [('KPI (by city, weekly)', 'Definition', 'June-27 target', 'Red flag', 'Action if red', 'Owner'),
        ('Predicted M1 (lead)', '1B cell rates × new users\' first-order mix', f'≥ {JUN:.0f}%', '< 29% for 2 wks', 'Release reserve to riders/E′', 'Growth analytics'),
        ('Bad first orders', '% of first orders >25 min or incomplete', f'≤ {d["jun_bad"]:.0f}% (Sep {d["sep_bad"]}%)', '> 52%', 'City war-room review', 'COO'),
        ('Peak delivery', 'Avg min, 5–10 PM, and all-day average', f'All-day ≤ {d["jun_delivery"]:.0f} min', 'Peak > 33 min', 'Shift riders to peak; nudge off-peak', 'City ops head'),
        ('Store load', 'Orders / store / day vs 1,200', '≤ 1,500 J/L after Apr', '> 1,550', 'F-lite in that city', 'City ops head'),
        ('Rider load', 'Orders / rider / day', '≤ 35 × store load', '> 45', 'Hire (2-week lead time)', 'Fleet lead'),
        ('Stock', 'Fill rate; top-500 in stock', f'Fill ≥ {d["jun_fill"]:.0f}%, top-500 ≥ 95%', 'Top-500 < 92%', 'Supplier escalation', 'Category lead'),
        ('New users', 'First orders per week (Tier-2)', '≥ 27.9k/wk (1.21 L/mo)', '< 26.5k', 'Lift F-lite', 'Head of Growth'),
        ('Spend vs plan', 'Cumulative ₹ by option vs budget', '≤ ₹18 cr; on phasing', '> 5% over', 'Re-phase via the July gate', 'Finance')]
fl = {(1, 0): TL, (1, 2): TL}
table(s, 0.45, 1.4, 12.45, 5.2, rows, [1.95, 3.0, 2.15, 1.45, 2.3, 1.6], 12, fl)

# ---------------- APPENDIX
def app(title, n, foot): return slide('Appendix · ' + title, n, foot)
# A1 decomposition
s = app('M1 loss decomposition and back-test (Ex 1B, 1A)', 'A1', 'Back-test mix (65/28/7%, 91% complete) is an assumption consistent with Jan avg delivery 14 min and 96% fill. Discount effect 1.7 pts from Ex 1C.')
rows = [('Delivery band', 'Complete?', 'Sep share', 'M1 rate', 'Contribution (pts)', 'Loss vs 46%')]
for (band, comp), (sh_, r_) in [(('≤15 min', 'Yes'), (19, 46)), (('≤15 min', 'No'), (6, 27)), (('16–25 min', 'Yes'), (28, 32)), (('16–25 min', 'No'), (12, 18)), (('>25 min', 'Yes'), (23, 19)), (('>25 min', 'No'), (12, 9))]:
    rows.append((band, comp, f'{sh_}%', f'{r_}%', f'{sh_ * r_ / 100:.2f}', f'{sh_ * (46 - r_) / 100:.2f}'))
rows.append(('Sep cohort', '', '100%', '', f'{q2["cohort_calc"]}', f'{q2["gap_best"]}'))
table(s, 0.45, 1.4, 7.2, 3.6, rows, [1.4, 1.1, 1.0, 1.0, 1.4, 1.3], 13)
tb(s, 7.95, 1.4, 4.95, 5.2, [[('Counterfactuals on the Sep cohort', True, TEAL)],
     f'All on time, completeness unchanged: 70%×46 + 30%×27 = 40.3 → +{q2["fix_late"]} pts',
     f'All complete, delivery unchanged: 25%×46 + 40%×32 + 35%×19 = 31.0 → +{q2["fix_complete"]} pts',
     f'Both fixed = 46 → +{q2["gap_best"]}; the {q2["overlap"]}-pt overlap is shared',
     [('Back-test (Jan-like mix)', True, TEAL)],
     f'0.65×(0.91×46+0.09×27) + 0.28×(0.91×32+0.09×18) + 0.07×(0.91×19+0.09×9) = {q2["backtest_jan_exp"]}%',
     f'+1.7 for ₹150 = {q2["backtest_with_disc"]}% vs 41% actual → experience ≈ {q2["exp_part"]} pts of the fall, discount ≈ 1.7, residual ≈ 0.6'], 13, fill=LIGHT)

# A2 city capacity
s = app('City capacity, rider math and June-27 outcome', 'A2', 'June-27 volume = Sep orders × 1.24 (+40% by Dec-27, linear, 1F). Riders sized so the rider load never exceeds the store load (no idle riders behind a store bottleneck). Do-nothing = no new capacity.')
j = pr['jun']; rows = [('City', 'Sep orders/day', 'Jun orders/day', 'Stores now→Jun', 'Jun store load', 'Riders now→Jun', 'Jun delivery', 'Jun fill', 'Jun M1 plan', 'Jun M1 do-nothing')]
for i, cn in enumerate(M.CITIES):
    rows.append((cn, f'{M.ORD[i]:,}', f'{M.ORD[i] * 1.24:,.0f}', f'{M.STORES[i]}→{M.STORES[i] + N["plan"]["stores"][i]}', f'{j["su"][i]:.0f}%', f'{M.RID[i]}→{M.RID[i] + pr["rider_hires"][i]}',
                 f'{j["d"][i]:.1f}', f'{j["f"][i]:.1f}%', f'{j["m1"][i]:.1f}%', f'{N["jun_nothing_city"][i]:.1f}%'))
rows.append(('Tier-2 (new-user weighted)', '38,100', '47,244', '29→35', '', f'1,070→{1070 + sum(pr["rider_hires"])}', f'{d["jun_delivery"]}', f'{d["jun_fill"]}%', f'{JUN}%', f'{N["do_nothing"]["jun"]}%'))
table(s, 0.45, 1.4, 12.45, 4.0, rows, [2.0, 1.2, 1.2, 1.25, 1.15, 1.3, 1.05, 0.95, 1.1, 1.25], 12)
tb(s, 0.45, 5.6, 12.45, 1.0, f'Delivery model: avg min = {N["fit"]["del_a"]:.2f} + {N["fit"]["del_b"]:.3f} × max(store load %, rider load %), fitted on 6 cities (residuals ≤ 1.7 min), anchored on each city\'s Sep actual. D moves fill by {N["fit"]["fill_slope"]:.2f} pt per top-500 pt, up to 95%.', 13, fill=LIGHT)

# A3 budget
s = app('Budget build and assumptions', 'A3', 'Unspent budget doesn\'t roll over, so the reserve has a default use (extending E′) decided at the July gate. All costs come from Ex 1G except the peak pilot (stated assumption).')
rows = [('Line', 'Basis', '₹ cr'), ('B: 6 stores (J2, L2, I1, N1)', '6 × ₹1.6 cr', f'{c["stores"]:.2f}'), ('C: 112 riders (J35, L36, I16, N22, B3)', 'Rider-months × ₹0.30 L', f'{c["riders"]:.2f}'),
        ('D: stock fix, 5 cities', '5 × ₹40 L', f'{c["D"]:.2f}'), ('E′: ₹50 credit, new users\' bad first orders, Jan–Jul', 'New users × bad share × ₹50', f'{c["E"]:.2f}'),
        ('Peak pilot, J+L, Apr–Dec', '₹20 × 6% of J+L orders (assumption)', '0.80'), ('F-lite: Lucknow −25% marketing, Jan–Mar', '½ × ₹40 L × 3 months', f'{c["F"]:.2f}'),
        ('Gated reserve', 'Remainder; default = E′ Aug–Oct', f'{RES:.2f}'), ('Net total', '≤ ₹18 cr', f'{c["net"] + 0.8 + RES:.2f}')]
table(s, 0.45, 1.4, 7.4, 4.3, rows, [3.6, 2.8, 1.0], 13, {(8, 0): TL, (8, 1): TL, (8, 2): TL})
tb(s, 8.1, 1.4, 4.8, 5.2, [[('Key assumptions', True, TEAL)], 'Plan window Jan–Dec 2027; stores approved Jan, open 1 Apr', 'Baseline 1.21 L new users/mo = 25 L sign-ups ÷ 12 × 58%',
                           '"No stall" = ≥ 1.15 L new users every month', 'F-lite: half of the 1G effect (−15% sign-ups, −2% orders) for half the saving',
                           'Bad-first-order share: >25 min = 7 + 2.8 × (min − 14)%; incomplete scaled to fill (fits 1B 53%)', 'The full ₹1.6 cr/store is charged in-year (conservative)'], 13, fill=LIGHT)

# A4 sensitivities
s = app('M1 model and sensitivities, June-27 cohort', 'A4', f'Base {JUN}%. Betas: pooled −0.626/min, +0.747/fill pt; city-only fit −0.727/+0.878; time-series fit −0.695/+0.507. Best = all upside together; worst = all downside together.')
sk = [('Delivery +2 min', sens['del+2']), ('Fill −2 pts', sens['fill-2']), ('Credit effect +2', sens['E+2']), ('Time-series betas', sens['beta_ts']),
      ('City-only betas', sens['beta_city']), ('Peak pilot works', sens['peak_pilot']), ('Credit effect +6', sens['E+6']), ('Delivery −2 min', sens['del-2']), ('Fill +2 pts', sens['fill+2'])]
ch = chart(s, XL_CHART_TYPE.BAR_CLUSTERED, 0.45, 1.4, 7.6, 5.2, [k for k, _ in sk], [('Δ vs base (pts)', [round(v - JUN, 1) for _, v in sk])], [ALERT], fmt='+0.0;-0.0', gap=40)
ch.plots[0].series[0].invert_if_negative = False
from pptx.enum.chart import XL_TICK_LABEL_POSITION
ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
for i, (_, v) in enumerate(sk):
    if v >= JUN: p = ch.plots[0].series[0].points[i]; p.format.fill.solid(); p.format.fill.fore_color.rgb = TEAL
tb(s, 8.3, 1.4, 4.6, 5.2, [[('Scenario results (June-27 M1)', True, TEAL)], f'Do nothing: {N["do_nothing"]["jun"]}%', f'Growth plan (A everywhere): {N["hog"]["jun"]}%, ₹{N["hog"]["cost"]:.1f} cr',
                           f'Our plan, base: {JUN}%', f'Best ₹18 cr optimiser plan: {N["opt18"]["m1"]}% (we keep a reserve, −0.2 pt)', f'Unlimited stores/riders: {N["unlimited"]["m1"]}%',
                           f'All upside: {sens["best_combo"]}% · all downside: {sens["worst_combo"]}%', 'The model is fitted on 11 points, so treat ±2 pts as noise'], 13, fill=LIGHT)

# A5 unit economics
s = app('Unit economics: why discounts and paid acquisition don\'t pay back', 'A5', 'Ex 1C, 1F, 1G. 12-month contribution only (no lifetime value beyond 12 months). Marginal CAC = ₹40 L ÷ (30% × Jaipur sign-ups ≈ 48k/mo × 58%).')
rows = [('Metric', 'Value', 'Calculation'), ('Contribution, M1 repeater (12 mo)', '₹532', '14 orders × ₹38'), ('Contribution, non-repeater', '₹61', '1.6 × ₹38'),
        ('Test: extra cost of ₹150 arm', f'₹{q1["extra_cost_L"]} L', '27,720×150 − 24,360×75'), ('Test: extra repeaters', f'{q1["extra_repeaters"]:,}', '27,720×25.3% − 24,360×23.6%'),
        ('Test: extra contribution', f'₹{q1["contrib_gain_L"]} L', f'→ ₹{q1["return_per_rupee"]} per ₹1'), ('A rolled out to all cities', f'₹{q1["rollout_cr"]:.1f} cr/yr', '25 L × (66%×150 − 58%×75)'),
        ('Value of a new user at 25% M1', f'₹{N["nu_value_75"]}', '25%×532 + 75%×61 − ₹75 discount'), ('Same at 35% M1', f'₹{N["nu_value_35"]}', '35%×532 + 65%×61 − ₹75'),
        ('Marginal CAC of paid users (F)', f'≈ ₹{N["F_cac"]}', 'So F is value-positive, but limited by the floor'), ('E on all qualifying orders', f'₹{N["E_all_cr"]} cr/yr', '38,100 × 35% × ₹50 × 365')]
table(s, 0.45, 1.4, 12.45, 5.2, rows, [4.2, 2.2, 6.05], 13)

prs.save('PunyamSwarupPadhi_QuickKart.pptx'); print('slides', len(prs.slides))
