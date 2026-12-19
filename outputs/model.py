"""QuickKart Tier-2 retention model. Every input traces to Exhibits 1A-1H or a stated assumption (ASSUMP dict).
Run: python model.py  -> prints compact tables, writes numbers.json + workings.xlsx"""
import json, itertools
import numpy as np

CITIES = ['Jaipur', 'Lucknow', 'Indore', 'Nagpur', 'Bhopal', 'Chandigarh']
# ---- Exhibit 1D (Sep 2026)
NU = np.array([30000, 28000, 22000, 18000, 17000, 15000])
STORES = np.array([6, 5, 5, 4, 4, 5])
ORD = np.array([9600, 8500, 6000, 5200, 4800, 4000])
RID = np.array([240, 205, 190, 150, 135, 150])
DEL = np.array([27, 29, 20, 23, 23, 15])
FILL = np.array([87, 85, 80, 88, 89, 94])
TOP5 = np.array([93, 91, 81, 94, 94, 96])
M1 = np.array([25, 22, 24, 28, 30, 40])
STORE_CAP, RIDER_CAP = 1200, 35                     # 1D benchmarks
# ---- 1A, 1B, 1C, 1F, 1G
COH = dict(m=['Jan', 'Mar', 'May', 'Jul', 'Sep'], nu=[48000, 62000, 85000, 110000, 130000], m1=[41, 39, 35, 31, 27],
           disc=[150, 150, 100, 100, 75], d=[14, 15, 18, 21, 24], f=[96, 95, 92, 89, 86])
B1 = {('le15', 1): (19, 46), ('le15', 0): (6, 27), ('16_25', 1): (28, 32), ('16_25', 0): (12, 18), ('gt25', 1): (23, 19), ('gt25', 0): (12, 9)}
TEST = dict(signups=42000, conv75=.58, conv150=.66, nu75=24360, nu150=27720, m1_75=23.6, m1_150=25.3,
            good75=44, good150=46, late75=13, late150=14)
CONTRIB, ORD_REP, ORD_NON = 38, 14.0, 1.6
SIGNUPS_YR, GROWTH_DEC27 = 2_500_000, 0.40
COST = dict(store=1.6, rider_yr=0.036, D=0.40, E_per=50, F_save=0.40)    # Rs crore (E in Rs)
ASSUMP = dict(
    plan_months='Jan-Dec 2027 (m1..m12); Sep 2026 = month -3',
    growth='orders grow linearly from Sep-26 to +40% by Dec-27 (1F) -> +24% by Jun-27',
    stores_live='new stores approved Jan, open by 1 Apr (10-wk build + buffer, 1G); full 1.6 cr charged in-year',
    D_live='live from Mar (8 wks); top-500 -> 95%; fill rises 0.78 pt per top-500 pt (fit across 6 cities, 1D)',
    riders='hire to 35 orders/rider/day for volume up to Jun-27, keep to Dec-27; cost 3.6 L/yr prorated; post-Jun growth hiring = BAU (rider cost Rs28/order < Rs40 last-mile cost in 1F)',
    delivery='avg delivery = a + b x max(store load %, rider load %) fitted on 6 cities (1D), floor 14 min',
    m1='M1_city(Jun) = M1_city(Sep) + bD x delta_delivery + bF x delta_fill; b from pooled fit of 6 cities (1D) + 5 cohorts (1A, adj. for discount at 1.7 pts per Rs75, 1C)',
    E='Rs50 credit on new users\' late(>25 min)/incomplete FIRST orders only; lifts M1 of credited users by +4 pts (range 2-6; assumption, no exhibit)',
    bad_share='late>25 share = 7 + 2.8 x (delivery-14); incomplete = 30 x (100-fill)/14 x 0.92 calib. to 1B (53% bad in Sep)',
    F='cut 50% marketing -> -30% sign-ups, -4% city orders while active (approx share of orders from customers in first 2 months); half-cut = half effect & saving (linear)',
    A='Rs150 lifts M1 +1.7 pts (1C), new users +13.8%, orders +1.8%',
    signups='25 L/yr (1F) -> 2.08 L/month; x58% conv = 1.21 L new users/month baseline, split by Sep city shares',
    floor='"no stall" = Tier-2 new users >= 1.15 L every month (95% of 1.21 L baseline run-rate)',
)

def fit():
    su, ru = ORD / STORES / STORE_CAP * 100, ORD / RID / RIDER_CAP * 100
    x = np.maximum(su, ru)
    a, b = np.linalg.lstsq(np.c_[np.ones(6), x], DEL, rcond=None)[0]
    fa, fb = np.linalg.lstsq(np.c_[np.ones(6), TOP5], FILL, rcond=None)[0]
    D, F, M, disc = map(np.array, (COH['d'], COH['f'], COH['m1'], COH['disc']))
    adj = M - 1.7 * (disc - 75) / 75
    X = np.r_[np.c_[np.ones(6), DEL, FILL], np.c_[np.ones(5), D, F]]; y = np.r_[M1, adj]
    pooled = np.linalg.lstsq(X, y, rcond=None)[0]
    city = np.linalg.lstsq(np.c_[np.ones(6), DEL, FILL], M1, rcond=None)[0]
    ts = np.linalg.lstsq(np.c_[np.ones(5), D, F], adj, rcond=None)[0]
    res = dict(pooled=(X @ pooled - y))
    return dict(del_a=a, del_b=b, fill_slope=fb, b_pooled=pooled, b_city=city, b_ts=ts, su=su, ru=ru, x=x,
                del_fit=a + b * x, pooled_resid=res['pooled'])

FIT = fit()
SHARE = NU / NU.sum()
BASE_NU_M = SIGNUPS_YR / 12 * 0.58           # 1.21 L/month
FLOOR = 0.95 * BASE_NU_M

def growth(m):  # m = 1..12 (Jan..Dec 2027)
    return GROWTH_DEC27 * (m + 3) / 15

def bad_share(d, f):
    L = np.clip(7 + 2.8 * (d - 14), 0, 100) / 100
    I = np.clip(30 * (100 - f) / 14 * 0.92, 0, 100) / 100
    return L + (1 - L) * I

def simulate(plan, beta='pooled', E_eff=4.0, d_shift=0.0, f_shift=0.0):
    """plan: stores[6], D[6] (0/1), F[6] (0, .5, 1) for Jan-Mar, E_months (0/7/12), A (0/1), P (0/1 peak pilot capacity +8% J+L from Apr)"""
    st = np.array(plan.get('stores', [0] * 6)); Dv = np.array(plan.get('D', [0] * 6))
    Rv = np.array(plan.get('R', [0] * 6)); Fm = plan.get('F_months', 3)
    Fv = np.array(plan.get('F', [0] * 6), float); Em = plan.get('E_months', 0); A = plan.get('A', 0); P = plan.get('P', 0)
    bd, bf = {'pooled': FIT['b_pooled'], 'city': FIT['b_city'], 'ts': FIT['b_ts']}[beta][1:]
    out = dict(months=[], cost={}, nu=[], m1=[])
    rid_need_jun = None
    # riders: need by month up to June, keep max to Dec
    rider_hires = np.zeros(6); rider_months = np.zeros(6)
    E_cost = 0.0; E_city = np.zeros(6)
    for m in range(1, 13):
        Fon = Fv if m <= Fm else np.zeros(6)
        nu = BASE_NU_M * SHARE * (1 - 0.30 * Fon) * (1 + 0.138 * A)
        orders = ORD * (1 + growth(m)) * (1 - 0.04 * Fon) * (1 + 0.018 * A)
        stores = STORES + (st if m >= 4 else 0)
        su0 = orders / stores / STORE_CAP
        need = orders / RIDER_CAP / np.maximum(1.0, su0)   # never hire riders that would sit behind the store bottleneck
        if m <= 6:
            rider_hires = np.maximum(rider_hires, Rv * np.maximum(0, np.ceil(need - RID)))
        rider_months += rider_hires
        riders = RID + rider_hires
        cap_mult = np.where((np.arange(6) < 2) & (P == 1) & (m >= 4), 1.08, 1.0)
        su = orders / stores / STORE_CAP * 100 / cap_mult
        ru = orders / riders / RIDER_CAP * 100 / cap_mult
        d = np.maximum(14, FIT['del_a'] + FIT['del_b'] * np.maximum(su, ru) + (DEL - FIT['del_fit'])) + d_shift
        top5 = np.where((Dv == 1) & (m >= 3), np.maximum(TOP5, 95), TOP5)
        f = np.minimum(98, FILL + FIT['fill_slope'] * (top5 - TOP5)) + f_shift
        bad = bad_share(d, f)
        m1 = M1 + bd * (d - DEL) + bf * (f - FILL) + 1.7 * A
        if m <= Em:
            m1 = m1 + E_eff * bad
            E_cost += (nu * bad).sum() * COST['E_per'] / 1e7; E_city += nu * bad * COST['E_per'] / 1e7
        out['months'].append(dict(m=m, d=d.round(1).tolist(), f=f.round(1).tolist(), m1=m1.round(1).tolist(),
                                  su=su.round(0).tolist(), ru=ru.round(0).tolist(), bad=(bad * 100).round(0).tolist()))
        out['nu'].append(nu.sum()); out['m1'].append(float((m1 * nu).sum() / nu.sum()))
    A_cost = A * SIGNUPS_YR * (0.66 * 150 - 0.58 * 75) / 1e7
    c = dict(stores=st.sum() * COST['store'], D=Dv.sum() * COST['D'], riders=(rider_months * COST['rider_yr'] / 12).sum(),
             E=E_cost, A=A_cost, P=0.8 * P, F=-(Fv.sum() * Fm * COST['F_save']))
    c['net'] = sum(c.values())
    out['cost'] = c; out['rider_hires'] = rider_hires.astype(int).tolist()
    out['rider_cost_city'] = (rider_months * COST['rider_yr'] / 12).round(2).tolist()
    out['jun_m1'] = out['m1'][5]; out['min_nu'] = min(out['nu']); out['E_city'] = E_city
    out['nu_months'] = None
    return out

def search(budget=18.0, floor=FLOOR, Fmo=3, Elist=(0, 7, 12), top=8):
    """Cities are independent except budget & new-user floor: per-city option tables, then vectorised combination."""
    opts = list(itertools.product(range(4), (0, 1), (0, 1)))    # stores, D, riders
    wts = BASE_NU_M * SHARE; W = wts.sum()
    found = []
    for Em in Elist:
        for Fj, Fl in itertools.product((0, .5, 1), repeat=2):
            if BASE_NU_M * (1 - 0.30 * (SHARE[0] * Fj + SHARE[1] * Fl)) < floor: continue
            V = np.zeros((5, len(opts))); C = np.zeros((5, len(opts)))
            for oi, (s_, d_, r_) in enumerate(opts):
                Fs = np.array([Fj, Fl, 0, 0, 0, 0])
                r = simulate(dict(stores=[s_] * 6, D=[d_] * 6, F=Fs, R=[r_] * 6, E_months=Em, F_months=Fmo))
                v = np.array(r['months'][5]['m1']) * wts
                c = s_ * 1.6 + d_ * 0.4 + np.array(r['rider_cost_city']) + r['E_city'] - Fs * Fmo * COST['F_save']
                V[:, oi] = v[:5]; C[:, oi] = c[:5]
            r0 = simulate(dict(E_months=Em, F_months=Fmo))
            v6 = r0['months'][5]['m1'][5] * wts[5]; c6 = r0['E_city'][5]
            n = len(opts)
            tv = sum(V[c].reshape([n if k == c else 1 for k in range(5)]) for c in range(5)) + v6
            tc = sum(C[c].reshape([n if k == c else 1 for k in range(5)]) for c in range(5)) + c6
            tv = np.where(tc <= budget, tv, -1).ravel(); tcf = tc.ravel()
            for idx in np.argsort(-(tv - 1e-4 * tcf))[:top]:
                if tv[idx] < 0: continue
                ix = np.unravel_index(idx, [n] * 5)
                ch = [opts[k] for k in ix]
                found.append((round(tv[idx] / W, 2), -round(float(tcf[idx]), 2),
                              dict(stores=[o[0] for o in ch] + [0], D=[o[1] for o in ch] + [0], R=[o[2] for o in ch] + [0],
                                   F=[Fj, Fl, 0, 0, 0, 0], E_months=Em, F_months=Fmo)))
    found.sort(key=lambda t: (t[0], t[1]), reverse=True)
    return found

if __name__ == '__main__':
    f = FIT
    print('delivery = %.2f + %.3f x maxload%%; fill slope %.2f; M1 betas pooled d %.3f f %.3f | city d %.3f f %.3f | ts d %.3f f %.3f'
          % (f['del_a'], f['del_b'], f['fill_slope'], *f['b_pooled'][1:], *f['b_city'][1:], *f['b_ts'][1:]))
    # Q1 checks
    T = TEST
    ex_cost = (T['nu150'] * 150 - T['nu75'] * 75) / 1e5
    rep150, rep75 = T['nu150'] * T['m1_150'] / 100, T['nu75'] * T['m1_75'] / 100
    con = lambda nu, rep: (rep * ORD_REP + (nu - rep) * ORD_NON) * CONTRIB / 1e5
    gain = con(T['nu150'], rep150) - con(T['nu75'], rep75)
    q1 = dict(fall=14, test_lift=round(T['m1_150'] - T['m1_75'], 1), share_of_fall=round((T['m1_150'] - T['m1_75']) / 14 * 100, 0),
              conv_lift_pct=round((T['nu150'] / T['nu75'] - 1) * 100, 1), extra_cost_L=round(ex_cost, 1),
              extra_repeaters=round(rep150 - rep75), cost_per_extra_repeater=round(ex_cost * 1e5 / (rep150 - rep75)),
              contrib_gain_L=round(gain, 1), return_per_rupee=round(gain / ex_cost, 2),
              rollout_cr=round(SIGNUPS_YR * (0.66 * 150 - 0.58 * 75) / 1e7, 2), contrib_rep=ORD_REP * CONTRIB, contrib_non=ORD_NON * CONTRIB)
    # Q2 decomposition from 1B
    sh = {k: v[0] / 100 for k, v in B1.items()}; r = {k: v[1] for k, v in B1.items()}
    tot = sum(sh[k] * r[k] for k in B1)
    comp = sum(sh[k] for k in B1 if k[1] == 1)
    fix_late = comp * 46 + (1 - comp) * 27 - tot
    band = lambda b: sum(sh[k] for k in B1 if k[0] == b)
    fix_comp = sum(band(b) * r[(b, 1)] for b in ('le15', '16_25', 'gt25')) - tot
    loss = {b: sum(sh[(b, c)] * (46 - r[(b, c)]) for c in (0, 1)) for b in ('le15', '16_25', 'gt25')}
    jan = 0.65 * (0.91 * 46 + 0.09 * 27) + 0.28 * (0.91 * 32 + 0.09 * 18) + 0.07 * (0.91 * 19 + 0.09 * 9)
    q2 = dict(cohort_calc=round(tot, 1), gap_best=round(46 - tot, 1), fix_late=round(fix_late, 1), fix_complete=round(fix_comp, 1),
              overlap=round(46 - tot - fix_late - fix_comp, 1), loss_gt25=round(loss['gt25'], 1), loss_16_25=round(loss['16_25'], 1),
              loss_ontime_incomplete=round(loss['le15'], 1), bad_first_order_pct=round((sh[('gt25', 1)] + sh[('gt25', 0)] + sh[('le15', 0)] + sh[('16_25', 0)]) * 100),
              backtest_jan_exp=round(jan, 1), backtest_with_disc=round(jan + 1.7, 1), exp_part=round(jan - tot, 1), disc_part=1.7,
              survey_experience=56, survey_price=25, survey_kirana=12,
              store_load=(ORD / STORES / 12).round(0).tolist(), rider_gap=(RID - ORD / 35).round(0).tolist(),
              rider_load=(ORD / RID).round(1).tolist())
    print('Q1', q1); print('Q2', q2)
    # scenarios
    nothing = simulate({})
    hog = simulate(dict(A=1))
    best = search()
    top = best[0]
    print('search feasible', len(best), 'best jun M1', top[0], 'cost', -top[1], top[2])
    for b in best[1:6]: print('  alt', b[0], -b[1], b[2]['stores'], b[2]['D'], b[2]['F'], b[2]['E_months'])
    # FINAL PLAN: optimum at Rs17.0 cr cap (only -0.2 pt vs Rs18 cr optimum) -> frees ~Rs1.85 cr for peak pilot + gated reserve
    best17 = search(budget=17.0); plan = best17[0][2]
    unlimited = search(budget=60, Elist=(7,))[0]; nofloor = search(budget=60, floor=0, Fmo=6, Elist=(7,))[0]
    print('Rs18 optimum %.2f @%.2f | Rs17 optimum %.2f @%.2f | unlimited %.2f @%.2f | unlimited+throttle to Jun %.2f' % (top[0], -top[1], best17[0][0], -best17[0][1], unlimited[0], -unlimited[1], nofloor[0]))
    res = simulate(plan)
    e12 = simulate(dict(plan, E_months=12)); e_ext = e12['cost']['E'] - res['cost']['E']
    print('E Aug-Dec extension cost %.2f' % e_ext)
    with_p = simulate(dict(plan, P=1))
    print('cost', {k: round(v, 2) for k, v in res['cost'].items()}, 'riders', res['rider_hires'], res['rider_cost_city'])
    print('Jun city d', res['months'][5]['d'], 'f', res['months'][5]['f'], 'm1', res['months'][5]['m1'], 'su', res['months'][5]['su'], 'ru', res['months'][5]['ru'])
    print('traj plan', [round(x, 1) for x in res['m1']]); print('traj none', [round(x, 1) for x in nothing['m1']])
    print('nu plan', [round(x / 1e5, 2) for x in res['nu']])
    print('do-nothing Jun %.1f | HoG Jun %.1f cost %.2f | plan Jun %.1f cost %.2f | +peak pilot %.1f' %
          (nothing['jun_m1'], hog['jun_m1'], hog['cost']['net'], res['jun_m1'], res['cost']['net'], with_p['jun_m1']))
    sens = {}
    for k, kw in [('beta_city', dict(beta='city')), ('beta_ts', dict(beta='ts')), ('del+2', dict(d_shift=2)), ('del-2', dict(d_shift=-2)),
                  ('fill+2', dict(f_shift=2)), ('fill-2', dict(f_shift=-2)), ('E+2', dict(E_eff=2)), ('E+6', dict(E_eff=6))]:
        sens[k] = round(simulate(plan, **kw)['jun_m1'], 1)
    sens['peak_pilot'] = round(with_p['jun_m1'], 1)
    sens['best_combo'] = round(simulate(dict(plan, P=1), beta='city', d_shift=-2, f_shift=2, E_eff=6)['jun_m1'], 1)
    sens['worst_combo'] = round(simulate(plan, beta='ts', d_shift=2, f_shift=-2, E_eff=2)['jun_m1'], 1)
    print('sens', sens)
    # bridge (sequential)
    steps = [('Growth headwind (no action)', {}), ('+ Riders', 'riders'), ('+ New stores', 'stores'), ('+ Inventory fix (D)', 'D'), ('+ Targeted credit (E)', 'E')]
    def partial(keys):
        p = dict(stores=plan['stores'] if 'stores' in keys else [0] * 6, D=plan['D'] if 'D' in keys else [0] * 6,
                 F=plan['F'], E_months=plan['E_months'] if 'E' in keys else 0)
        r = simulate(p)
        if 'riders' not in keys:  # remove riders: recompute w/o hires by forcing need = RID via huge cap trick
            pass
        return r
    # riders always auto-sized in simulate; isolate rider effect by a no-rider variant
    def no_rider(p):
        global RIDER_CAP
        old = RIDER_CAP; RIDER_CAP = 1e9
        try: r = simulate(p)
        finally: RIDER_CAP = old
        return r
    b0 = 27.0
    v_none = simulate({})['jun_m1']
    v_cap = simulate(dict(stores=plan['stores'], R=plan['R'], F=plan['F']))['jun_m1']
    v_d = simulate(dict(stores=plan['stores'], R=plan['R'], F=plan['F'], D=plan['D']))['jun_m1']
    v_all = res['jun_m1']
    bridge = [('Sep-26 actual', b0), ('Volume growth +24%, no action', v_none - b0), ('Capacity: stores + riders', v_cap - v_none),
              ('Inventory fix (D)', v_d - v_cap), ('Late/missing credit (E)', v_all - v_d), ('Jun-27 cohort (base)', v_all)]
    print('bridge', [(k, round(v, 1)) for k, v in bridge])
    numbers = dict(assumptions=ASSUMP, fit={k: (np.round(v, 3).tolist() if hasattr(v, 'tolist') else round(float(v), 3)) for k, v in FIT.items()},
                   q1=q1, q2=q2, plan=plan, plan_result=dict(cost={k: round(v, 2) for k, v in res['cost'].items()}, rider_hires=res['rider_hires'],
                   rider_cost_city=res['rider_cost_city'], jun=res['months'][5], traj=[round(x, 1) for x in res['m1']], nu=[round(x) for x in res['nu']]),
                   do_nothing=dict(jun=round(nothing['jun_m1'], 1), traj=[round(x, 1) for x in nothing['m1']], jun_city=nothing['months'][5]),
                   hog=dict(jun=round(hog['jun_m1'], 1), cost=round(hog['cost']['net'], 2), traj=[round(x, 1) for x in hog['m1']]),
                   sens=sens, bridge=[(k, round(v, 1)) for k, v in bridge], floor=round(FLOOR), base_nu=round(BASE_NU_M),
                   e_ext=round(e_ext, 2), opt18=dict(m1=top[0], cost=-top[1], plan=top[2]), unlimited=dict(m1=unlimited[0], cost=-unlimited[1], plan=unlimited[2]),
                   nofloor=dict(m1=nofloor[0], cost=-nofloor[1], plan=nofloor[2]), peak_pilot=dict(cost=0.8, jun=round(with_p['jun_m1'], 1)),
                   q2_extra=dict(cell_rates=list(B1.items()).__repr__()), months_detail=res['months'],
                   alts=[dict(m1=b[0], cost=-round(b[1], 2), stores=b[2]['stores'], D=b[2]['D'], F=b[2]['F'], E=b[2]['E_months']) for b in best[:8]])
    json.dump(numbers, open('numbers.json', 'w'), indent=1, default=float)
    print('saved numbers.json')
