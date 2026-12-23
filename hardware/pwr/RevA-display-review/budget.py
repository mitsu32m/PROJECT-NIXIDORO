"""Rebuild power.csv. This is an unconstrained DC demand model, not a charger simulation."""
from pathlib import Path
from itertools import product
import csv

def solve(v,r,p,ib,sys=.50,eta=.90,vb=4.10):
    i=d=b=0.
    for _ in range(100):
        vp=v-r*i
        d=p/(eta*(vp-.125*d))
        b=(sys+vb*ib)/(eta*(vp-.025*b))
        total=.004+d+b
        if abs(total-i)<1e-10:break
        i=total
    else:raise ValueError("no convergence")
    return total,vp,d,b,vp-.025*b,vp-.125*d

with Path(__file__).with_name("power.csv").open("w",encoding="utf8",newline="") as f:
    w=csv.writer(f,lineterminator="\n")
    w.writerow("Vs_V Rcommon_ohm display_W cell_A SYS_W efficiency USB_A VP_V Id_A Ibq_A U2_V U4_V budget_A spare_A U2_margin_vs_4.50V".split())
    for v,r,(p,ib),sys,eta in product([4.75,5,5.25],[.100,.173,.273],[(0,0),(0,1),(4.09,0),(4.09,1),(5.5,1)],[.5,1.5],[.9,.85]):
        budget=3 if p and ib else 1.5
        values=solve(v,r,p,ib,sys,eta)
        w.writerow([round(x,5) for x in (v,r,p,ib,sys,eta,*values,budget,budget-values[0],values[4]-4.50)])
        if sys==.5 and v<=5 and eta==.9 and (r==.273 or p==4.09 and ib):
            print(v,r,p,ib,*[round(x,3) for x in values])
for val,klo,k,kh in [(680,639,677,715),(374,459,478,500)]:
    print(val, "low/nom/high A",klo/(1.01*val),k/val,kh/(.99*val))
for q in [.733,.720,.4475,.4605]:
    print("TS kOhm",q,6.19*q/(1-q))
for v in [4.75,5]:
    for p in [0,4.09,5.5]:
        lo,hi=0,.5 if not p else .3
        for i in range(40):
            mid=(lo+hi)/2
            if solve(v,mid,p,1)[4]>=4.5:lo=mid
            else:hi=mid
        print("Rmax for U2 >= 4.50V",v,p,lo)
vp=4.75-.273*1.5
d=0
for _ in range(40):
    d=4.09/(.9*(vp-.125*d))
b=1.5-.004-d
print("SYS W at 1.5 A total (no margin)", .9*b*(vp-.025*b))
vals=[v*(1+.412*a/(.1*b))+z*.412*a for v,a,b,z in product([1.13,1.27],[.99,1.01],[.99,1.01],[-.1,.1])]
print("OVLO",min(vals),max(vals))
