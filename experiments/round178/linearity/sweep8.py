from evaluate import *
def run_sweep():
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/exe'
  sp.run(['c++','-O3','-std=c++17',str(ref/'send.cpp'),'-o',exe],check=True)
  Path('sweep').mkdir(exist_ok=True)
  for i in range(10):
   beta=math.tau*(i%8)/8 if i<8 else 0
   m=11 if i<8 else 10 if i==8 else 9
   args=[8,1,2,0,1,1,.032,120,.15,1,26.2,1e-11,9548317,0,beta,m,8.8,-beta,1544,2,0,1,0,34]
   tic=time.monotonic()
   rows=[list(map(float,row.split()))for row in sp.check_output([exe,*map(str,args)],text=True).splitlines()]
   (Path('sweep')/(str(i)+'.gz')).write_bytes(gzip.compress(json.dumps(rows).encode(),mtime=0))
   print('completed',i,time.monotonic()-tic,flush=True)
def score():
 for t in [374,384,385,386]:
  X=[]
  for i in range(10):
   rows=json.loads(gzip.decompress((Path('sweep')/(str(i)+'.gz')).read_bytes()))
   x=rows[t-260][18:27];X.append(x)
  Z=[complex(*x[2:4])for x in X]
  F=[sum(z*cmath.exp(-1j*m*i*math.tau/8)for i,z in enumerate(Z[:8]))/8 for m in range(8)]
  den=sum(abs(z)**2 for z in F)
  print('t',t,'power fraction modes 0 to 7',*[round(abs(z)**2/den,7)for z in F])
  print('coefficients ×1e9',F[0]*1e9,F[6]*1e9)
  print('labels',*[decoded(x)[1][0]for x in X])
  if t==385:
   for i in range(8):
    p=-5*i/2
    options=sorted({3*math.floor(p)%5,3*math.ceil(p)%5})
    print(i,decoded(X[i])[1][0],options,decoded(X[i])[1][0]in options)
   print('raw full, omit A, omit early ×1e9',*[Z[i]*1e9 for i in (0,8,9)])
if __name__=='__main__':
 if len(sys.argv)>1:run_sweep()
 score()
