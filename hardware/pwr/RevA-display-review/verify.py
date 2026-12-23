"""python verify.py PWR.xml CTRL.xml <KiCad footprint directory>"""
import csv, re, sys, itertools
from pathlib import Path
from xml.etree import ElementTree as ET
here=Path(__file__).resolve().parent

def read(name):
    tree=ET.parse(name)
    comps={c.get("ref"):c for c in tree.findall("./components/comp")}
    nets={r:{} for r in comps}
    for e in tree.findall("./nets/net"):
        v=e.get("name").lstrip("/")
        for t in e.findall("node"):
            r,p=t.get("ref"),t.get("pin")
            assert p not in nets[r],(r,p)
            nets[r][p]="NC" if v.startswith("unconnected-") else v
    return comps,nets

def rows(name):
    with (here/name).open(encoding="utf-8-sig") as f:
        return list(csv.reader(f))[1:]

c,n=read(sys.argv[1])
ctrl,m=read(sys.argv[2])
bom={a[0]:a for a in rows("BOM.csv") if a[5]!="外付"}
expected={(r,p):v for r,p,old,v,kind in rows("pin-net.csv") if v}
actual={(r,p):v for r,pins in n.items() for p,v in pins.items()}
assert actual==expected,actual.items()^expected.items()
assert set(c)==set(bom) and len(c)==179
def pads(f):
    lib,name=f.split(":")
    base=here if lib=="Nixi" else Path(sys.argv[3])
    s=(base/(lib+".pretty")/(name+".kicad_mod")).read_text(encoding="utf8")
    return re.findall(r'\(pad "([^"]+)"',s)

for r,item in c.items():
    a=bom[r]
    assert (item.findtext("value"),item.findtext("footprint"))==(a[2],a[5]),r
    assert set(n[r])==set(pads(a[5])),r
    assert (a[1]=="0")== (item.find("./property[@name='dnp']") is not None)==(r=="R22"),r
for r,f,p,q,result in rows("pad-map.csv"):
    assert f==bom[r][5] and sorted(pads(f))==q.split() and sorted(n[r])==p.split() and result=="PASS"
assert len(rows("pad-map.csv"))==len(c)
for r in ["J2","J3"]:
    assert ctrl[r].findtext("footprint")==bom[r][5]
    assert set(n[r])==set(m[r])
    for p,v in n[r].items():
        assert m[r][p]==({"1":"SYS_TO_MCU","2":"SYS_TO_AMP","3":"+5V_LOGIC"}.get(p,v) if r=="J2" else ("PICO_3V3" if p=="11" else v))
for j,p in enumerate([17,19,31,32,34,21,6,7,3,22,36,20,24,29],1):
    assert m["J3"][str(j)]==m["U1"][str(p)],j
assert len(set(m["J3"].values()))==14

# Evaluate the exported gate network (ideal events, no analog delay model).
ops={"04":lambda a:not a,"14":lambda a:not a,"17":bool,"08":lambda a,b:a and b,
     "11":lambda a,b,d:a and b and d,"32":lambda a,b:a or b,"02":lambda a,b:not(a or b)}
def evaluate(a,b,u,t,d,arm,ready,absent,bat):
    sig=dict(CC1_OD=a,CC2_OD=b,USB_PATH_OK=u,TEMP_NOT_HOT=t,TEMP_NOT_COLD=t,
             PWR_5V_EN=d,CHG_ARM=arm,BQ_PG_N=not ready,VBUS_SEEN=not absent,
             BAT_OK=bat,DISPLAY_PG=False,HV_EN_REQ=False,DISP_RC=d,ARM_RC=arm)
    for _ in range(12):
        for i in range(101,132):
            r="U"+str(i)
            g=c[r].findtext("value").removeprefix("SN74LVC1G")
            if g not in ops: continue
            pins={"11":"136","04":"2","14":"2","17":"2"}.get(g,"12")
            if all(n[r][k] in sig for k in pins):
                sig[n[r]["4"]]=ops[g](*(sig[n[r][k]] for k in pins))
    return sig

def step(r,s,old,edge):
    p=n[r]
    assert c[r].findtext("value")=="SN74LVC1G175" and p["3"]=="CTRL_3V3"
    return s[p["6"]] and (old or edge)
cases=0
for a,b,u,t,d,arm,ready,absent,bat in itertools.product([False,True],repeat=9):
    s=evaluate(a,b,u,t,d,arm,ready,absent,bat)
    for r,wanted in [("U126",d and t and ((u and not a) or (absent and bat))),
                     ("U127",arm and ready and t and u and not a and (not b or not d))]:
        assert step(r,s,False,True)==wanted
        assert step(r,s,True,False)==wanted
        assert not step(r,s,False,False)
    assert s["USB_PATH_DISABLE"]==(a or not u)
    assert s["BAT_PATH_DISABLE"]==(not(absent and bat))
    cases+=1
print(f"PASS {len(c)} refs incl. DNP, {len(actual)} pins, BOM, pad sets, CTRL J2/J3, {cases} logic cases")
