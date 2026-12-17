"""G02 geometry & commercial sensitivity: bounding-box only, no physical validation."""
specs=[("A base",190,130,52),("A deeper",190,130,60),("B main",182,126,48),("B full-foot aux",182,126,26),("B full-foot aux deep",182,126,28),("B compact aux reference",130,100,36),("C overall",202,144,48)]
for label,l,w,h in specs:
 v=l*w*h/1000
 print(f"{label:25s} {l}x{w}x{h}  limit={v:.1f} mL  illustrative={v*.85:.1f} mL  whole 55/65 mm height={h>=55}/{h>=65}")
a=190*130*52/1000
print("A with 110/130mL accessory bounding envelope (not displacement)",round((a-110)*.85,1),round((a-130)*.85,1))
c=202*144*48/1000
print("C 65/19/16 ratio (illustrative before detailed wall space)",*[round(c*x*.85,1) for x in (.65,.19,.16)])
print("C projected main width/length if full short side:",202*.65,144,"mm; auxiliary 70.7x72mm before walls")
ext=[("A",200,140,56),("B stack",192,136,84),("C",212,154,56),("B compact auxiliary stack illustration",192,136,98)]
base=200*140*56
for label,l,w,h in ext:
 print(f"{label:38s} {l*w*h/1e6:.3f} L external bounds  delta vs A={100*(l*w*h/base-1):+.1f}%")
for p in [24.99,29.99,34.99,39.99,44.99]:
 print(f"price USD {p}: landed cost ceiling base={p*.45-5.84:.2f}, stress={p*.38-7:.2f}")
for label,l,w,h in specs[:1]+specs[2:4]:
 area=2*l*w+2*(l+w)*h
 print(f"{label} rough metal area {area/100:.1f} cm²; 0.45mm sheet {area*.45*.00793:.1f} g excluded rim/curves/cup/seals/hardware")
