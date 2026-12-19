import json, numpy as np, model as M
N=json.load(open('numbers.json')); plan=N['plan']; base=M.simulate(plan)
def jun(p): return M.simulate(p)['jun_m1']
z=[0]*6
loo={}
loo['stores']=base['jun_m1']-jun(dict(plan,stores=z))
loo['riders']=base['jun_m1']-jun(dict(plan,R=z))
loo['D']=base['jun_m1']-jun(dict(plan,D=z))
loo['E']=base['jun_m1']-jun(dict(plan,E_months=0))
loo['F']=base['jun_m1']-jun(dict(plan,F=z))
nothing=M.simulate({}); A=M.simulate(dict(A=1))
loo['A_all']=A['jun_m1']-nothing['jun_m1']
fullF=M.simulate(dict(F=[1,1,0,0,0,0])); 
w=M.BASE_NU_M*M.SHARE; j=base['months'][5]
wd=lambda k: float((np.array(j[k])*w).sum()/w.sum())
dash=dict(jun_delivery=round(wd('d'),1),jun_fill=round(wd('f'),1),jun_bad=round(wd('bad'),0),
          sep_delivery=24,sep_fill=86,sep_bad=53)
# perfect-first-order proxy: predicted M1 from 1B cells given good share
E_all=38100*0.35*50*365/1e7
N.update(loo={k:round(v,2) for k,v in loo.items()},dash=dash,E_all_cr=round(E_all,1),
 fullF_min_nu=round(fullF['min_nu']),F_full_save=2*3*0.4,
 F_cac=round(0.40e7/(M.SIGNUPS_YR/12*M.SHARE[0]*0.30*0.58)),
 nu_value_75=round(0.25*532+0.75*60.8-75), nu_value_35=round(0.35*532+0.65*60.8-75),
 jun_nothing_city=nothing['months'][5]['m1'], cite='Gelbrich & Roschk (2011), J. of Service Research 14(1): meta-analysis; compensation lifts repurchase intent via perceived fairness')
json.dump(N,open('numbers.json','w'),indent=1,default=float)
print({k:round(v,2) for k,v in loo.items()}, dash, 'Eall',round(E_all,1),'fullF nu',round(fullF['min_nu']),'CAC',N['F_cac'],N['nu_value_75'],N['nu_value_35'])
print('plan city jun m1',j['m1'],'nothing',nothing['months'][5]['m1'])
print('budget',N['plan_result']['cost'])
