from pathlib import Path
import subprocess as sp,json,gzip,tempfile,time,sys
J={}
for b in (2,1,0,3,4):
 for name,mask in [('train',15),('first',3),('second',12)]:J[name+str(b)]=(b,mask,8.8,0.,.032)
for name,mask in [('empty',0),('omitA',11),('omitB',7),('noB',5),('noA',10),('onlycross',9),('othercross',6),('nofirstA',14),('nofirstB',13)]:J[name]=(2,mask,8.8,0.,.032)
J['off']=(2,15,8.8,0.,0.)
for b in (2,1):
 J['three'+str(b)]=(b,63,8.8,.731,.032)
 J['thirdless'+str(b)]=(b,15,8.8,.731,.032)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/sim'
  sp.run(['c++','-O3','-std=c++17','send.cpp','-o',exe],check=True)
  keys=['train2','first2','second2','empty','omitA','omitB','onlycross','othercross','off','three2','thirdless2']
  for key in keys+[k for k in J if k not in keys]:
   b,mask,stride,drift,g=J[key]
   path=Path(key+'.gz')
   if 'resume'in sys.argv and path.exists():continue
   ticks=46*40 if drift else 39*40
   job=(8,1,2,b,1,1,g,120,.15,1,19.5,1e-11,276239,.467,-1.263,mask,stride,drift,ticks)
   start=time.monotonic()
   r=[list(map(float,t.split()))for t in sp.check_output([exe,*map(str,job)],text=True).splitlines()]
   assert len(r)==ticks//4-259 and all(len(t)==54 for t in r)
   path.write_bytes(gzip.compress(json.dumps([job,r],separators=(',',':')).encode(),mtime=0))
   print(key,time.monotonic()-start,r[34][:9],r[114][:9],flush=True)
