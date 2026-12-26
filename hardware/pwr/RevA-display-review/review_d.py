"""Independent sensitivity calculations.  Python 3, no packages.  Not a cell model."""
from itertools import product
from math import log
from pathlib import Path
import csv

def temp(k,rt=10,b=3435):
    return 1/(1/298.15+log(k/rt)/b)-273.15

def trip(top,parallel,q,return_v=0,regn=4.5):
    # (1-q)/Rtop = q/Rparallel + (q-Vreturn/Vregn)/Rntc
    return (q-return_v/regn)/((1-q)/top-(q/parallel if parallel else 0))
def ts(top,parallel,delta,q,bounds,B=3435,tol=.01):
    nom=trip(top,parallel,q,delta)
    tt=[]
    for a,b,c,d,x in product(*[(.99,1.01)]*4,bounds):
        r=trip(top*a,parallel*b,x,delta)
        tt.append(temp(r,10*c,B*(1+tol*(d-1)*100)))
    return tuple(round(x,3) for x in (nom,temp(nom,b=B),min(tt),max(tt)))

def write(name,rows):
    with Path(__file__).with_name(name).open('w',encoding='utf-8-sig',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows(rows)
t=[['B25_85','Rt_kOhm','Rp_kOhm_0_open','NTC_return_V','cold_kOhm','cold_C','cold_low_C','cold_high_C','hot_kOhm','hot_C','hot_low_C','hot_high_C']]
for top,parallel,e in [(6.19,0,0),(6.19,0,.03186),(5.23,30.1,0),(6.49,0,0),(6.65,0,0),(6.81,0,0),(6.65,330,0)]:
    t.append([3435,top,parallel,e,*ts(top,parallel,e,.733,(.724,.742)),*ts(top,parallel,e,.4475,(.4425,.4525))])
for e in [0.,.005,-.005]:
    t.append([3977,6.19,0,e,*ts(6.19,0,e,.733,(.724,.742),3977,.0075),*ts(6.19,0,e,.4475,(.4425,.4525),3977,.0075)])
write('TS.csv',t)
for row in t: print(*row)
# Nominal design point vs. requested power.  Vp is upstream of U2/U3.
def demand(v,r,psys,eff,cap):
    d=b=0.
    for _ in range(100):
        vp=v-r*(d+b+.004)
        d=4.09/(eff*(vp-.125*d))
        v2=vp-.025*b
        b=min(cap,(psys+4.1)/(eff*v2))
    return d+b+.004,vp,d,b,v2,min(1.,(eff*v2*b-psys)/4.1)
w=[['Vs','R_ohm','SYS_W','eta','Ilim_A_0_ideal','USB_A','Vp_V','Id_A','Ibq_A','U2_V','CC_power_ceiling_A','meets_U2_4.5V_screen','below_U110_nominal_fall']]
for v,r,p,eta,lim in product([4.75,5,5.25],[.1,.173,.273],[.50,1.50],[.9,.85],[0,459/377.74,478/374,500/370.26]):
    values=demand(v,r,p,eta,lim or 10)
    w.append([round(x,5) for x in (v,r,p,eta,lim,*values)]+[values[4]>=4.5,values[1]<4.226])
    if (v,r,p,eta)==(5,.173,1.5,.9):print(w[-1])
write('IINDPM.csv',w)
h=[['Vbat','Vsys','Isense_A','SYS_W','eff','BATFET_W','buck_loss_W','chip_est_W','Tj_31.9_C','Tj_50_C','Rth_to_85_at_45']]
for vb,vs,ib,ps,eta in product([3.,3.12,3.24],[3.55,3.68,3.83],[.996,1.062],[.5,1.5],[.85,.9]):
    bat=(vs-vb)*ib
    buck=(vs*ib+ps)*(1/eta-1)
    chip=bat+buck-.03
    h.append([round(x,4) for x in (vb,vs,ib,ps,eta,bat,buck,chip,45+31.9*chip,45+50*chip,40/chip)])
    if ib==1.062 and ps==1.5 and eta==.9 and vb==3:print(h[-1])
write('NVDC.csv',h)
# R20,23 in series and R24,25 in series. Individual opens and shorts.
v=[]
for i,fault in product(range(4),[0.,float('inf'),10.]):
    for base in product([9.90,10.10],repeat=4):
        x=list(base)
        if fault!=10.:x[i]=fault
        v.append(1/(1/(x[0]+x[1])+1/(x[2]+x[3])))
assert min(v)>5 and max(v)<25
print('VSET kOhm',min(v),max(v))
ov=[(vin-ileak*rt)*rb/(rt+rb) for vin,rt,rb,ileak in product([2.8,6.65],[32.67,33.33],[55.44,56.56],[-.0101,.0101])]
print("OV bias V",min(ov),max(ov))
assert min(ov)>1.1 and max(ov)<5.5
