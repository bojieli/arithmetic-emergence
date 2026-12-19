from pathlib import Path
p,q=[[list(map(float,line.split())) for line in Path(name+'.txt').read_text().splitlines()] for name in ['pilot','reference']]
assert len(p)==len(q)==404
err=[max(abs(x[j]-y[j])/(1+abs(y[j])) for x,y in zip(p,q)) for j in range(24)]
print(err)
assert max(err)<1.e-11
