"""Run with Python 3.10+. Units: kOhm, V, A, deg C. Screens only."""
from itertools import product
from math import log, pi

def temp(r,r25=10,b=3435):
    return 1/(1/298.15+log(r/r25)/b)-273.15

# GA10K3435STM010, TE Jan 2022 p.3, local linear interpolation
rt={9:18.70,10:17.95,13:15.91,14:15.29,40:5.83,41:5.63}
for rt_k,i in [(5.49,9),(6.34,13),(17.4,40)]:
    r=100/rt_k
    t=i+(rt[i]-r)/(rt[i]-rt[i+1])
    corners=[]
    for a,b,c,d,e,sign in product(*[(.99,1.01)]*5,(-1,1)):
        # +/-9 mV offset and half of 8 mV hysteresis. 3.0 V assumed.
        u=10*c/(rt_k*b+10*c)+sign*.013/3
        corners.append(temp(10*a*u/(1-u),10*d,3435*e))
    print(f"Rt={rt_k} Rntc={r:.3f} TE={t:.2f} B={temp(r):.2f} B corners={min(corners):.2f}..{max(corners):.2f}")

for top,feedback in [(169,4700),(165,1000),(249,4700),(237,1500)]:
    def uv(v,x,y,z,out):
        return v*(1+x/y+x/z)-out*x/z
    v1=uv(1.242,top,100,feedback,0)
    v2=uv(1.242,top,100,feedback,3.3)
    # Stress case: reference min, offset/hysteresis allowance, VOH=3.6.
    fall=min(uv(1.223-.013,top*a,100*b,feedback*c,3.6)
             for a,b,c in product((.99,1.01),repeat=3))
    print(f"Rt={top} Rf={feedback} up/down={v1:.3f}/{v2:.3f} low screen={fall:.3f}")
for v in [4.75,5.00]:
    for ibq in [.14,.35,.50,.415]:
        di=1
        for _ in range(40):
            total=di+ibq+.004
            di=4.09/(.9*(v-.273*total-.125*di))
        print(f"Vs={v} Ibq={ibq} Iusb={total:.4f}")
    imax=1.5
    for _ in range(40):
        imax=4.09/(.9*(v-.273*1.5-.125*imax))
    print(f"Vs={v} max Ibq at 1.5 A={1.5-.004-imax:.3f}")
for rt in [442,412]:
    vs=[v*(1+rt*a/(100*b))+s*.0001*rt*a for a,b,v,s in product((.99,1.01),(.99,1.01),(1.13,1.27),(-1,1))]
    print(f"OVLO Rt={rt}: {min(vs):.3f}..{max(vs):.3f}")
for p in (4.09,5.5):
    f=3**2/(2*pi*p*1.8e-6)/1e3
    print(f"P5={p} RHPZ={f:.1f} kHz, x0.85={.85*f:.1f} kHz")
print("TS nominal B-model entry (cold,hot)",temp(1.0075/.038),temp(.115/.038))
