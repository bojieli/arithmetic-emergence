"""Measure the quotient induced by every future test, not just one instant."""
from itertools import product
import json,pathlib
root=pathlib.Path(__file__).parent
def minimize(read,transitions):
    # Moore partition refinement using endpoint observations and labelled interventions.
    def classify(stream):
        lookup={}
        return [lookup.setdefault(x,len(lookup)) for x in stream]
    color=classify(read);history=[len(set(color))]
    while True:
        new=classify((color[i],*(color[j] for j in successors)) for i,successors in enumerate(transitions))
        if new==color:return history
        color=new;history.append(len(set(color)))
def ring(q):
    # Each coordinate is a modular difference. The final one is fixed by closure.
    d=[s+((-sum(s))%q,) for s in product(range(q),repeat=q-1)]
    index={u:i for i,u in enumerate(d)}
    R=[sum(x-q if x>q//2 else x for x in s)//q for s in d]
    T=[[index[tuple((x+1)%q for x in s)]] for s in d]
    return minimize(R,T)
def shear(q):
    v=list(product(range(q),repeat=3))
    index={s:i for i,s in enumerate(v)}
    # Histories act as (x,y) -> (x+a y+c,y+b).
    # Append, or prepend, either primitive; the one-bit detector only sees c=0.
    right=[];both=[];bits=[]
    for a,b,c in v:
        def at(*s):return index[tuple(x%q for x in s)]
        right.append((at(a+1,b,c+b),at(a,b+1,c)))
        both.append(right[-1]+(at(a+1,b,c),at(a,b+1,c+a)))
        bits.append(c==0)
    h=minimize(bits,right);g=minimize(bits,both)
    assert h[-1]==q**2 and g[-1]==q**3
    return [h,g]
r={q:ring(q) for q in [3,5,7]}
assert r[7]==[7,22,54,108,180,246]
s={q:shear(q) for q in [2,3,4,5,6,7,8,9,11,13,16]}
out={'ring':r,'shears':s}
(root/'quotients.json').write_text(json.dumps(out,indent=2)+'\n')
print(r,s[7])
