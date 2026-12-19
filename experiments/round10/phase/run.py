from pathlib import Path
import json
exec(Path('../gravity/run.py').read_text().split('out={}')[0].replace('range(66)','range(132)'))
def experiment(n):
    g=kernel(0,n)
    a=[]
    for r in [4,8,16,32,64,128]:
        a.append(dict(r=r,monopole=g[r],dipole=g[r]-g[r+1],quadrupole=g[r]-2*g[r+1]+g[r+2]))
    for x,y in zip(a,a[1:]):
        for key in ['monopole','dipole','quadrupole']:
            x[key+'_power']=m.log2(x[key]/y[key])
    return a
prev=experiment(96); rows=experiment(144)
for i in range(6):
    for k in rows[i]:
        assert abs(prev[i][k]/rows[i][k]-1)<1e-6
print(rows[-2])
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
