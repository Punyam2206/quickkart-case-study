"""Writes workings.xlsx from numbers.json + model inputs (values; model.py is the calculation engine)."""
import json, model as M
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
N = json.load(open('numbers.json'))
wb = Workbook(); H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='1B2A49')
def sheet(name, rows, first=True):
    ws = wb.create_sheet(name)
    for r in rows: ws.append(list(r))
    if first:
        for c in ws[1]: c.font = H; c.fill = HF
    for col in ws.columns: ws.column_dimensions[col[0].column_letter].width = max(12, min(60, max(len(str(c.value or '')) for c in col) + 2))
wb.remove(wb.active)
sheet('Assumptions', [('Key', 'Assumption')] + list(N['assumptions'].items()) + [('fit', json.dumps({k: N['fit'][k] for k in ('del_a', 'del_b', 'fill_slope', 'b_pooled', 'b_city', 'b_ts')}))])
q1 = N['q1']; sheet('Q1_discount', [('Metric', 'Value', 'Source')] + [(k, v, 'Ex 1C/1F/1A') for k, v in q1.items()])
sheet('Q2_driver', [('Metric', 'Value', 'Source')] + [(k, str(v), 'Ex 1B/1D/1E') for k, v in N['q2'].items()])
j = N['plan_result']['jun']
rows = [('City', 'Sep orders/day', 'Stores', 'Sep load %', 'Sep riders', 'Sep delivery', 'Sep fill', 'Sep M1', 'New stores', 'Rider hires', 'D', 'Jun store load %', 'Jun delivery', 'Jun fill', 'Jun M1 plan', 'Jun M1 do-nothing')]
for i, c in enumerate(M.CITIES):
    rows.append((c, int(M.ORD[i]), int(M.STORES[i]), round(M.ORD[i] / M.STORES[i] / 12), int(M.RID[i]), int(M.DEL[i]), int(M.FILL[i]), int(M.M1[i]),
                 N['plan']['stores'][i], N['plan_result']['rider_hires'][i], N['plan']['D'][i], j['su'][i], j['d'][i], j['f'][i], j['m1'][i], round(N['jun_nothing_city'][i], 1)))
sheet('City_model_Jun27', rows)
c = N['plan_result']['cost']
sheet('Budget', [('Line', 'Rs crore', 'Basis'), ('B: 6 new stores (J2 L2 I1 N1)', c['stores'], '6 x 1.6 cr (1G)'),
                 ('C: 112 riders, prorated', c['riders'], '3.6 L/yr x rider-months (1G)'), ('D: inventory fix, 5 cities', c['D'], '5 x 40 L (1G)'),
                 ('E: Rs50 credit, new users bad first orders Jan-Jul', c['E'], 'new users x bad share x Rs50'), ('Peak-window pilot J+L Apr-Dec', 0.8, 'assumption: Rs20 x 6% of J+L orders'),
                 ('F-lite: Lucknow -25% marketing Jan-Mar', c['F'], '-0.2 cr x 3 months (half of 1G F)'), ('Gated reserve (default: extend E Aug-Oct)', round(18 - c['net'] - 0.8, 2), 'remainder'),
                 ('TOTAL NET', '=SUM(B2:B8)', 'must be <= 18')])
sheet('Scenarios', [('Scenario', 'Jun-27 M1 %', 'Net cost Rs cr'), ('Do nothing', N['do_nothing']['jun'], 0), ('Head of Growth: A everywhere', N['hog']['jun'], N['hog']['cost']),
                    ('Our plan (base)', round(N['plan_result']['traj'][5], 1), 18.0), ('Rs18 cr optimiser max', N['opt18']['m1'], N['opt18']['cost']),
                    ('Unlimited stores/riders', N['unlimited']['m1'], N['unlimited']['cost'])] + [('Sens: ' + k, v, '') for k, v in N['sens'].items()])
sheet('Monthly', [('Month', 'Plan M1', 'Do-nothing M1', 'HoG M1', 'New users plan')] +
      [(m, N['plan_result']['traj'][i], N['do_nothing']['traj'][i], N['hog']['traj'][i], N['plan_result']['nu'][i]) for i, m in enumerate(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])])
wb.save('workings.xlsx'); print('workings.xlsx saved')
