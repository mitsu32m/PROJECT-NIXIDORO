"""D-044 flyback and linear USB path screens, SI units. See docs/hv-detail.md."""
from itertools import product
from math import log, sqrt

vo = 205
i_aux = vo / 330000 + vo / 1640000 + vo / 535000
for lamps in (0.011, 0.016):
    load = lamps + i_aux
    pout = vo * load
    peaks, duties, rms_secondary = [], [], []
    for vin, ratio, inductance, frequency, efficiency in product(
        (4.75, 5.25), (9.7, 10.3), (36e-6, 44e-6), (222000, 278000), (0.60, 0.70, 0.80)
    ):
        duty = vo / (vo + ratio * vin)
        ripple = vin * duty / (inductance * frequency)
        primary_on = pout / (efficiency * vin * duty)
        peaks.append(primary_on + ripple / 2)
        duties.append(duty)
        secondary_off = load / (1 - duty)
        rms_secondary.append(sqrt((1 - duty) * (secondary_off**2 + (ripple / ratio)**2 / 12)))
    psys = (pout / 0.70 + 0.5) / 0.85 + 0.5
    print(f'{lamps*1000:.0f} mA: stage {load*1000:.3f} mA, {pout:.3f} W; '
          f'Dmax {max(duties):.4f}, Ip screen {max(peaks):.3f} A, '
          f'Is RMS {max(rms_secondary):.4f} A; SYS {psys:.3f} W')
    for vsys in (4.5, 3.6):
        isys = psys / vsys
        print(f'  SYS {vsys} V, {isys:.3f} A; USB min-limit headroom '
              f'{0.450-isys:+.3f} / {0.995-isys:+.3f} A')

for threshold, top, bottom in ((1.22,1630000,10000),(1.28,1630000,10000),
                               (0.396,534000,1000),(0.404,534000,1000)):
    high = threshold in (1.28,0.404)
    factor = 1.001 / 0.999 if high else 0.999 / 1.001
    print(f'{threshold:.3f} V threshold -> {threshold*(1+top/bottom*factor):.3f} V')
print('Shunt trip A:', 0.085/(0.043*1.01), 0.115/(0.043*0.99))
print('Single bleeder branch, seconds to 60 V:', 660000*1.01*1.05e-6*log(220/60))
