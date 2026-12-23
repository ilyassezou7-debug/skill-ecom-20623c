# COD break-even and forecast (DH). Percentages are 0-100.
import argparse
p = argparse.ArgumentParser()
for n, d in dict(price=None, cost=None, delivery=None, extra=0, valid=85, confirm=65, deliver=60, lead_fee=0, return_fee=0, cpa=None, orders=100).items():
    p.add_argument('--' + n.replace('_', '-'), type=float, default=d, required=d is None)
a = p.parse_args()
margin = a.price - a.cost - a.delivery - a.extra
def limit(dl):
    ok = a.valid / 100 * a.confirm / 100
    return ok * (dl / 100 * margin - (1 - dl / 100) * a.return_fee) - a.lead_fee
print(f'Margin per delivered parcel: {margin:.1f} DH')
print(f'Break-even cost per order:   {limit(a.deliver):.1f} DH')
for name, dl in (('low', max(0, a.deliver - 10)), ('expected', a.deliver), ('high', min(100, a.deliver + 10))):
    n = a.orders * a.valid / 100 * a.confirm / 100 * dl / 100
    print(f'{name:9} delivery {dl:.0f}% | delivered {n:.0f} | break-even {limit(dl):.1f} | profit {(limit(dl) - a.cpa) * a.orders:.0f} DH')
