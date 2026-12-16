"""Exploratory geometry and cost sensitivity; all numerical inputs are research assumptions, not specifications.
No physical properties or capacity are validated by this script. Rectangular bounds ignore fillets, taper, seals, tolerance & headspace.
"""
import math
L,W=190,130
for h in (45,48,55,60):
    v=L*W*h/1000
    print(f"rectangular core {L}×{W}×{h}: upper bound {v:.1f} ml; illustrative 85% fill {v*.85:.1f} ml")
base=L*W*48/1000
for label, l,w,h in [('sauce pod',50,50,35),('side pod',105,75,40),('inset tray',110,85,35)]:
    env=l*w*h/1000
    print(f"{label}: bounding envelope {env:.1f} ml; core after subtraction {base-env:.1f} ml; 85% illustration {(base-env)*.85:.1f} ml")
print('Note envelope subtraction is an illustration, not true displacement; unused area, rotation and shape matter.')
for vol in (300,450):
    print(f'equal footprint upper module {vol}ml: ideal depth {vol*1000/(L*W):.1f} mm; compact 130×100 footprint {vol*1000/13000:.1f} mm')
print('same footprint 900 ml main ideal depth',900000/(L*W))
print('core geometry split 125×130×48 main & two 65×65×48 ideal ml:',125*130*48/1000,65*65*48/1000)
print('KOVA envelope calculations, not CAD:')
a=198.4*140.4-(4-math.pi)*18**2
print(round(a*54/1000,2),128*70*49/1000,math.pi*31**2*46/1000)
print('KOVA reported BOM sum',sum([352.5,189,26.8,51,129.5,144.1,56.7]))
# Not actual fees or quotations. Revenue percentage budgets for illustration.
print('price / base landed ceiling / stress landed ceiling (USD)')
for p in [24.99,29.99,34.99,39.99,44.99]:
    base=p*(1-.15-.15-.05-.20)-5.84
    stress=p*(1-.15-.20-.07-.20)-7.00
    print(f'{p:.2f} {base:.2f} {stress:.2f}')
