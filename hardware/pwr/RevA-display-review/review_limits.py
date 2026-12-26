"""Run with Python 3.10+. Units: kOhm, V, A, deg C. Screens only."""
from itertools import product
from math import log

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

for top,feedback in [(169,4700),(249,4700)]:
    def uv(v,x,y,z,out):
        return v*(1+x/y+x/z)-out*x/z
    v1=uv(1.242,top,100,feedback,0)
    v2=uv(1.242,top,100,feedback,3.3)
    # Stress case: reference min, offset/hysteresis allowance, VOH=3.6.
    fall=min(uv(1.223-.013,top*a,100*b,feedback*c,3.6)
             for a,b,c in product((.99,1.01),repeat=3))
    print(f"Rt={top} Rf={feedback} up/down={v1:.3f}/{v2:.3f} low screen={fall:.3f}")
