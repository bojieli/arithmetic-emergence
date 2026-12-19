"""Check degree under coordinate precomposition; keep distinct from sequential time driving."""
from pathlib import Path
import random, tempfile,subprocess,csv,io
root=Path(__file__).resolve().parent
R=random.Random(8823)
def det(m):a,b,c,d=m;return a*d-b*c
def compose(m,n):
    a,b,c,d=m;e,f,g,h=n
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
pool=[(a,b,c,d) for a in range(-2,3) for b in range(-2,3) for c in range(-2,3)
      for d in range(-2,3) if 1<=abs(a*d-b*c)<=4]
pairs=[]
while len(pairs)<24:
    a,b=R.sample(pool,2)
    if det(a)*det(b)!=det(a)+det(b) and max(map(abs,compose(a,b)))<=5 and compose(a,b)!=compose(b,a):pairs.append((a,b))
inputs=[x for a,b in pairs for x in [a,b,compose(a,b),compose(b,a)]]
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'pump'
    subprocess.run(['clang++','-std=c++17','-O3',str(root/'pump.cpp'),'-o',str(exe)],check=True)
    text=''.join(' '.join(map(str,m))+' 0 0 256 128 5120 0\n' for m in inputs)
    data=list(csv.DictReader(io.StringIO(subprocess.run([exe],input=text,text=True,capture_output=True,check=True).stdout)))
assert len(data)==len(inputs)
records=[]
for i,(a,b) in enumerate(pairs):
    A,B,AB,BA=data[4*i:4*i+4]
    x,y,z,w=[float(t['Q']) for t in [A,B,AB,BA]]
    assert all(abs(float(t['C96'])-det(m))<1e-7 for t,m in zip([A,B,AB,BA],inputs[i*4:i*4+4]))
    records.append([a,b,compose(a,b),compose(b,a),x,y,z,w,round(x)*round(y),round(x)+round(y)])
with (root/'coordinate_composition.csv').open('w',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['A','B','AB','BA','QA','QB','QAB','QBA','multiplicative','additive'])
    writer.writerows(records)
print('both orders product, both sum, worst product error',sum(all(abs(r[j]-r[8])<.5 for j in [6,7]) for r in records),sum(all(abs(r[j]-r[9])<.5 for j in [6,7]) for r in records),max(abs(r[j]-r[8]) for j in [6,7] for r in records))
