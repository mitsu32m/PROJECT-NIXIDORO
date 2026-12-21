"""Print the PWR revision design tables. Values are scenario budgets in SI units."""
from math import sqrt

# Round-trip resistances, including return and contacts where applicable.
cable, efuse, common, mux, branch, harness = .20, .053, .020, .100, .025, .080
vset = .8 * (1 + 53.6 / 10)
aux = 205 / 330000 + 205 / 1640000 + 205 / 535000

def rail(load, hv_eff):
    hv = (load + aux) * 205 / hv_eff
    return hv + .50 + harness * (hv / 4.75)**2

def operating_point(source, output, efficiency, other):
    shared = cable + efuse + common
    unloaded = source - other * shared
    resistance = shared + mux + branch
    # Positive high-voltage solution of I*(unloaded-I*R)=Pout/eta
    amps = 2 * output / efficiency / (
        unloaded + sqrt(unloaded**2 - 4 * resistance * output / efficiency))
    total = amps + other
    raw = source - total*cable
    protected = raw - total*(efuse + common)
    return total, raw, protected, protected - amps*(mux + branch)

for source in (4.75, 5.00, 5.25):
    for mode, watts in [('11 mA',rail(.011,.70)),('11 mA / 0.25 W',rail(.011,.70)-.25),
                        ('16 mA',rail(.016,.70)),
                        ('J1 1A + logic',vset*1.0+.50)]:
        # CC phase worst-case allocation includes 1 mA IQ and 4 mA control reserve.
        bq = .5/3.6 + .275 + .001
        amps, raw, protected, vin = operating_point(source, watts, .90, bq+.004)
        print(f'{source:.2f} {mode:15} P5={watts:.3f} Iusb={amps:.3f} '
              f'margin={1.5-amps:+.3f} J4={raw:.3f} PROT={protected:.3f} VIN={vin:.3f}')

for load in (.011,.016):
    watts = (load + aux) * 205 / .70 + .50
    display = watts/5
    total = display + .5/3.6 + .275 + .005
    ihv = (watts-.50)/5
    drop = total*(cable+efuse+common) + display*(mux+branch) + ihv*harness
    print(f'Direct {load*1000:.0f} mA: drop={drop:.3f} source min={4.75+drop:.3f}')
    print(f'Battery at converter VIN=3.0 V: display {rail(load,.70)/(3*.85):.3f} A')

lo = .8*.99*(1+5.36*.999/1.001)
hi = .8*1.01*(1+5.36*1.001/.999)
print(f'FB corners {lo:.4f}..{hi:.4f}; J1 1A including +/-50mV {lo-.08-.05:.4f}..{hi+.05:.4f}')
