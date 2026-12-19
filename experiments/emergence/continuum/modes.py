"""One exact Fourier sector of the full lattice. No fitted parameters."""
import json
import math
from pathlib import Path


def evolve(n, lam):
    h = 1/n
    steps = 2*n
    radius = n + steps + 2  # far boundary is outside the receiver's past
    x = [i*h for i in range(-radius, radius+1)]
    initial = [math.exp(-0.5*lam*y*y) for y in x]
    coeff = [1 + 0.5*math.cos(lam*h*y) for y in x]
    def advance(v, w):
        return [0.] + [u*c + (l+r)/4 - prev for l,u,r,c,prev in
                      zip(v,v[1:],v[2:],coeff[1:],w[1:])] + [0.]
    prev = initial
    cur = [u/2 for u in advance(initial, [0.]*len(x))]
    for _ in range(1, steps):
        prev, cur = cur, advance(cur, prev)
    exact = math.cos(math.sqrt(lam))  # time 2
    keep = slice(radius-n,radius+n+1)
    diff = [v-exact*w for v,w in zip(cur[keep],initial[keep])]
    return dict(n=n,flux=lam*h*h,center=cur[radius],continuum=exact,
                rms=math.sqrt(sum(d*d for d in diff)/len(diff)),max_error=max(map(abs,diff)))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    out = {}
    for lam in [1,4,9,16]:
        rows = [evolve(n,lam) for n in (16,32,64,128,256)]
        for a,b in zip(rows,rows[1:]):
            b['order'] = math.log2(a['rms']/b['rms'])
            assert 1.95 < b['order'] < 2.05
        out[lam] = rows
        print(lam, rows[-1])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
