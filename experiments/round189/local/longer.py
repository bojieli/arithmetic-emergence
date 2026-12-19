from score import *
def make():
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/long'
  src=Path('theory.cpp').read_text().replace('1597','3197')
  sp=subprocess
  sp.run(['c++','-I.','-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
  W=json.load(open('launch.json'))[1]
  x=array.array('d',sp.check_output([exe],input=' '.join(map(str,W)).encode()))
  z=list(map(complex,x[::2],x[1::2]))
  return [z[i*2000:(i+1)*2000:5]for i in range(50)]
if __name__=='__main__':
 import predict
 t=make();f={}
 fn=Path('predict.py').read_text().split('if __name__')[0].replace("best=min(opts,key=lambda r:r['cost'])","best=opts[-1]")
 flags={};exec(fn,flags)
 for n in [100,200,250,300,400]:
  u=[x[:n]for x in t]
  a=flags['fit'](u) if n==100 else predict.fit(u)
  f[str(n)]=a
  print(n,a['rank'],a['keep'],a['err'],a['l1'],a['cond'])
 print('chosen',min([k for k in (250,300,400) if f[str(k)]['err']<.001],key=lambda k:f[str(k)]['l1']))
 Path('long.json').write_text(json.dumps(f,separators=(',',':')))
