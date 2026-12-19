from generate import *
from array import array
# Use the scalar solver's binary output path for states n=0,1. Do not alter parent files.
text=(data/'contrast.py').read_text()
cfg={'Path':lambda s:data/s}
exec(text[text.index('def modified'):text.index('def acquire')],cfg)
with tempfile.TemporaryDirectory()as tmp:
 ref=tmp+'/reference';alt=tmp+'/independent'
 subprocess.run(['c++','-O3','-std=c++17','-I../../round131/travel','-x','c++','-','-o',ref],input=cfg['modified'](),text=True,check=True)
 subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','modes.cpp','-o',alt],check=True)
 out=[]
 jobs=[(8,1,2,b,1,.001,40,.15,A,0)for b in range(5)for A in [.25,1.5]]+[(4,-1,1,3,-1,.001,40,.15,1.5,0),(8,0,3,4,0,.001,40,.15,1.5,1),(16,1,2,2,1,.001,40,.15,.25,0)]
 for job in jobs:
  d,q,a,b,spin,g,L,c,A,s=job
  expected=array('d',subprocess.check_output([ref,*map(str,[d,q,a,b,spin,1,g,L,c,A,s,1])]))
  obs=array('d',subprocess.check_output([alt],input=(' '.join(map(str,job))+' 1\n').encode()))
  n=L*5*d*125
  assert len(expected)==len(obs)==2*n
  out.append([list(job),*[max(abs(x-y)for x,y in zip(expected[i:i+n],obs[i:i+n]))for i in [0,n]]])
 print('state errors',max(z[1]for z in out),max(z[2]for z in out))
 Path('slices.json').write_text(json.dumps(out))
