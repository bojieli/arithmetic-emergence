"""Run from any directory with Python 3.9+ and C++17. No external modules."""
import json
import math
from collections import defaultdict
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
M = [0, 1, 2, 4, 8, 16, 32, 64]
keys = ["H" if m == 0 else f"H/{m}" for m in M]

def walk():
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "walk"
        subprocess.run(["c++", "-std=c++17", "-O3", "-ffp-contract=off", str(ROOT/"walk.cpp"), "-o", str(exe)], check=True)
        raw = subprocess.check_output([str(exe)], text=True)
    data = {}
    for line in raw.splitlines():
        n, mass, *returns = line.split()
        assert len(returns) == len(M)
        data[int(n)] = {"mass": float(mass), **dict(zip(keys, map(float, returns)))}
    return data

def integer_check(data):
    # Full-time right multiplication in X^x Y^y Z^c with Z=XYX^-1Y^-1.
    states = {(0,0,0): 1}
    worst = 0.
    for n in range(1,33):
        new = defaultdict(int)
        for (x,y,c), p in states.items():
            new[x,y,c] += 4*p
            new[x+1,y,c-y] += p
            new[x-1,y,c+y] += p
            new[x,y+1,c] += p
            new[x,y-1,c] += p
        states = new
        if n%2 == 0:
            center = {c:p for (x,y,c),p in states.items() if x==y==0}
            assert sum(states.values()) == 8**n
            for m,key in zip(M,keys):
                exact = sum(p for c,p in center.items() if c==0 or m and c%m==0)/8**n
                worst = max(worst, abs(data[n][key]/exact-1))
    return worst

def grid(data,d):
    # Integer counts on Z^d. Add one axis at a time by shuffling balanced words.
    top = max(data)
    a = [1] + [0]*top
    C = math.comb
    for _ in range(d):
        a = [sum(C(n,k)*C(k,k//2)*a[n-k] for k in range(0,n+1,2)) if n%2==0 else 0 for n in range(top+1)]
    for n in data:
        yield n, sum(C(n,k)*a[k]*(2*d)**(n-k) for k in range(0,n+1,2))/(4*d)**n

def prediction(tau):
    # Truncate only the Brownian comparator, with omitted tail at most 8 r^(k+1)/(1-r).
    r = math.exp(-8*math.pi/tau)
    k = math.ceil(math.log(1e-16*(1-r)/8)/math.log(r))
    return 1 + math.fsum(8*r**i/(1+r**i)**2 for i in range(1,k+1))

def main():
    data = walk()
    checks = {"max_mass_error":max(abs(v["mass"]-1) for v in data.values()),
              "max_relative_error_full_time_2_to_32":integer_check(data),
              "max_relative_error_Z2":max(abs(data[n]["H/1"]/p-1) for n,p in grid(data,2))}
    assert max(checks.values()) < 1e-12
    for n,p in grid(data,3):
        data[n]["Z3"] = p
        assert all(data[n][a] >= data[n][b]*(1-1e-12) for a,b in zip(keys[1:],keys[2:]+keys[:1]))
    dim = {n:{key:2*math.log2(data[n][key]/data[2*n][key]) for key in keys+["Z3"]} for n in data if 2*n in data}
    compare = {}
    for n in [32,64,128,256]:
        by_period = {}
        for m in M[1:]:
            ratio = data[n][f"H/{m}"]/data[n]["H"]
            pred = prediction(n/m)
            by_period[m] = {"n/m":n/m, "observed_ratio":ratio, "Brownian_ratio":pred, "relative_difference":ratio/pred-1}
        compare[n] = by_period
    res = {"checks":checks, "returns_and_half_time_mass":data, "dimension_n_to_2n":dim, "crossover":compare}
    (ROOT/"results.json").write_text(json.dumps(res,indent=2)+"\n")
    print(checks)
    for n,row in compare.items():
        print(n, "n² p_H",n*n*data[n]["H"],"τ=8",row[n//8], "max discrepancy",max(abs(v["relative_difference"]) for v in row.values()))
        print("d(n/2,n)",dim[n//2])
if __name__ == "__main__":
    main()
