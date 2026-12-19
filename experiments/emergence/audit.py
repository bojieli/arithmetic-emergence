"""Independent matrix enumeration, volume and scaling controls."""
import csv,json,subprocess, tempfile, math, itertools, pathlib,os
os.chdir(pathlib.Path(__file__).parent)
with tempfile.TemporaryDirectory() as t:
    exe=t+'/balls'
    subprocess.run(['c++','-std=c++17','-O3','balls.cpp','-o',exe],check=True)
    with open('balls.csv','w') as f:subprocess.run([exe],stdout=f,check=True)
rows=[{k:int(v) for k,v in r.items()} for r in csv.DictReader(open('balls.csv'))]
I=(1,0,0,0,1,0,0,0,1)
def E(i,j,a=1):
    b=list(I);b[3*i+j]=a;return tuple(b)
def mul(a,b):
    return tuple(sum(a[i*3+k]*b[3*k+j] for k in range(3)) for i in range(3) for j in range(3))
def compose(*words):
    p=I
    for w in words:p=mul(p,w)
    return p
X=lambda n:E(0,1,n)
Y=lambda n:E(1,2,n)
C=lambda n:E(0,2,n)
def comm(p,q):return compose(X(p),Y(q),X(-p),Y(-q))
for p,q in itertools.product(range(-20,21),repeat=2):
    assert comm(p,q)==C(p*q)
    assert mul(C(p),C(q))==C(p+q)
s={I}
for r in range(13):
    assert len(s)==rows[r]['full']
    for m in [1,8,64,512,4096]:
        assert len({(x[1],x[5],x[2]%m) for x in s})==rows[r]['m'+str(m)]
    if r<12:s|={mul(a,b) for a in s for b in (X(1),X(-1),Y(1),Y(-1))}
for r,row in enumerate(rows):
    assert row['m1']==1+2*r*(r+1)
    assert row['maxZ']==(r//2)**2//4
def z3(r):return (4*r**3+6*r*r+8*r+3)//3
def dim(r,k):
    return math.log2(rows[r*2][k]/rows[r][k])
summaries={}
for k in ('m1','m8','m64','m512','m4096','full'):
    near=min(range(1,129),key=lambda r:abs(dim(r,k)-3))
    summaries[k]=dict(scales={r:dim(r,k) for r in [2,4,8,16,32,64,128]},closest=[near,dim(near,k)])
# Exponential growth witness after adjoining the opposite shear E_21
# Upper and lower two-by-two positive shears form a free semigroup:
# final larger entry of the image of (1,1) identifies last step.
v={(1,1)}
for j in range(1,19):
    v={(x+y,y) for x,y in v}|{(x,x+y) for x,y in v}
    assert len(v)==2**j
out=dict(checked_matrix_radius=12,shear_checks=41**2,largest_ball=rows[-1],constant=rows[-1]['full']/256**4,summary=summaries,
    euclidean={r:math.log2(z3(r*2)/z3(r)) for r in [2,4,8,16,32,64,128]},free_words=len(v))
print(out)
pathlib.Path('audit.json').write_text(json.dumps(out,indent=2)+'\n')
