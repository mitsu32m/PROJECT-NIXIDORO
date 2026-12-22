"""KiCad 10 kicadxml comparison. Run with Python 3.10+ and no -O."""
from pathlib import Path
from collections import defaultdict
import xml.etree.ElementTree as ET
import csv
import itertools
import re
import sys

base = Path(__file__).resolve().parent
old, new = (ET.parse(p) for p in sys.argv[1:3])
fp_dir = Path(sys.argv[3])
parts = {c.get("ref"): c for c in new.findall("./components/comp")}
adds = {("R132","1"):"CTRL_3V3", ("R132","2"):"STAT1", ("R133","1"):"CTRL_3V3", ("R133","2"):"STAT2"}
assert set(parts) - {"R132","R133"} == {c.get("ref") for c in old.findall("./components/comp")}
with (base / "BOM.csv").open(encoding="utf-8-sig") as f:
    bom = {c["Ref"]: c for c in csv.DictReader(f) if c["KiCad Footprint"] != "外付"}
assert set(parts) == set(bom)

def nodes(tree):
    for net in tree.findall("./nets/net"):
        for pin in net.findall("node"):
            yield pin.get("ref"), pin.get("pin"), net.get("name").lstrip("/")

mapping = {("U4","7_8"):["7","8"], ("U4","12_13"):["12","13"],
           ("U1","9_1"):["9"], ("U1","9_2"):["9"]}
for p in "1278":
    mapping["U3",p+"_1"] = [p]
orig = defaultdict(list)
for r, p, net in nodes(old):
    for n in mapping.get((r,p),[p]):
        orig[r,n].append((p,net))
now = {(r,p):net for r,p,net in nodes(new)}
assert set(orig).isdisjoint(adds)
assert set(orig) | set(adds) == set(now)
assert {k:now[k] for k in adds} == adds
for ref,value in {"R10":"10k","R9":"44.2k","R121":"6.34k","R104":"4.7k","R105":"4.7k","R107":"4.7k","R132":"10k","R133":"10k"}.items():
    assert parts[ref].findtext("value")==value, ref
def canonical(net):
    if net.startswith("unconnected-"):
        return "NC"
    if net.startswith("Net-"):
        return re.sub("[^A-Za-z0-9_]+", "_", net[5:-1]).strip("_")
    return net

def partitions(items):
    by_net = defaultdict(set)
    for key, net in items:
        by_net[net].add(key)
    return {frozenset(group) for group in by_net.values()}

assert partitions((key,now[key]) for key in orig) == partitions((key, v[0][1]) for key,v in orig.items())
with (base/"pin-net.csv").open("w",encoding="utf-8",newline="") as f:
    w = csv.writer(f,lineterminator="\n")
    w.writerow(["Reference","43614bc pins","43614bc net","New pin","New net","Connectivity"])
    for key, values in sorted(orig.items()):
        nets = {v for p,v in values}
        assert len(nets) == 1 and canonical(values[0][1]) == canonical(now[key]), key
        w.writerow([key[0]," ".join(p for p,v in values),values[0][1],key[1],now[key],"PASS"])

    for (ref,pin),net in sorted(adds.items()):
        w.writerow([ref,"-","-",pin,net,"ADDED"])

with (base/"pad-map.csv").open("w",encoding="utf-8",newline="") as f:
    w = csv.writer(f,lineterminator="\n")
    w.writerow(["Reference","Footprint","Symbol pins","Physical pads (with repeats)","Numbers"])
    for r, c in parts.items():
        footprint = c.findtext("footprint")
        assert footprint == bom[r]["KiCad Footprint"] and c.findtext("value") == bom[r]["値・用途"], r
        lib, name = footprint.split(":")
        path = (base if lib=="Nixi" else fp_dir)/(lib+".pretty")/(name+".kicad_mod")
        pads = re.findall(r'\(pad "([^"]+)"',path.read_text(encoding="utf-8"))
        pinset = {p for ref,p in now if ref==r}
        assert pinset == set(pads), r
        w.writerow([r,footprint," ".join(sorted(pinset))," ".join(sorted(pads)),"PASS"])

# Evaluate the gate network from actual pin connections, including all inhibit states.
for out1,out2,request,path,temp in itertools.product((False,True), repeat=5):
    state = {"CC_LOW":out1,"CC_OUT2":out2,"PWR_5V_EN":request,"USB_PATH_OK":path,"TEMP_OK":temp}
    for r in ("U101","U102","U115","U116","U117","U108"):
        fn = parts[r].findtext("value")
        pins, operation = {
            "SN74LVC1G04":("2",lambda x:not x[0]),
            "SN74LVC1G02":("12",lambda x:not any(x)),
            "SN74LVC1G32":("12",any),
            "SN74LVC1G08":("12",all),
            "SN74LVC1G11":("136",all)
        }[fn]
        state[now[r,"4"]] = operation([state[now[r,p]] for p in pins])
    assert state[now["Q1","1"]] == (path and temp and not out1 and (not request or not out2))
assert now["Q1","2"] == "GND" and now["Q1","3"] == now["U2","4"] == "CHG_CE_N"
print(f"PASS: {len(parts)} components, {len(now)} pins, {len(partitions(now.items()))} nets including NC, 32 charge cases")
