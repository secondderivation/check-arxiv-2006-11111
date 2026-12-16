# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == '6f4ef1a15e2db83d887b7e83e553185fde23da32421bc2dd3641f83ea860f810', 'input fingerprint')
data = json.loads(raw)
m=float(data['saved']['mass'])
u=1+float(data['saved']['z'])
def poly(coeffs):
    return sum(c*u**i for i,c in enumerate(coeffs))
def radius(logM,epsilon,beta,gamma=None,factor=1):
    x=m/10**logM
    fraction=2*epsilon*factor*x**beta
    if gamma is not None:
        fraction/=1+x**(beta+gamma)
    return 5*(m*fraction/1e9)**0.446
params=list(map(poly,data['polynomials']))
for key,r in [('r_print',radius(*params)),('r_fb',radius(*params,factor=data['fb'])),('r_cited_full',radius(*data['central'],factor=data['fb']))]:
    print(key,r,'kpc')
    check(math.isclose(r,float(data['saved'][key]),rel_tol=1e-10),key)
print('PASS: selected summary calculations')
