from evaluate import *
def make():
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/sim'
  sp.run(['c++','-O3','-std=c++17',str(ref/'send.cpp'),'-o',exe],check=True)
  j=load('full5')[0];a,b,v,m,g,seed,x,y,z=j
  Path('scale').mkdir(exist_ok=True)
  for i in range(3):
   args=[8,1,a,b,1,1,g/2**i,120,.15,1,26.2,0,seed,x,y,m,8.8,z-y,1544,a,v,1,0,34]
   rows=[list(map(float,row.split()))for row in sp.check_output([exe,*map(str,args)],text=True).splitlines()]
   (Path('scale')/(str(i)+'.gz')).write_bytes(gzip.compress(json.dumps(rows).encode(),mtime=0))
if __name__=='__main__':
 if len(sys.argv)>1:make()
 p=signals('full5','pred');h=signals('full5','higher');base=signals('ctl03','pred')
 for ix in [0,2]:
  def z(r):return complex(*r[ix:ix+2])
  for ext in (0,1):
   err=[]
   for i in range(3):
    rows=json.loads(gzip.decompress((Path('scale')/(str(i)+'.gz')).read_bytes()))
    f=.5**i; n=1 if ix else 2;terms=[]
    for t in p:
     true=z(rows[t-260][9 if t==294 else 18:])
     y=z(base[t]);model=y+(z(p[t])-y)*f**n+ext*(z(h[t])-z(p[t]))*f**(n+2)
     terms.append(abs(model-true)**2)
    err.append(math.sqrt(sum(terms)))
   print('mean'if ix else'clock','extended',ext,'error norm',*err,'order',*[math.log2(u/v)for u,v in zip(err,err[1:])])
