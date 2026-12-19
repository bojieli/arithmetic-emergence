from pathlib import Path
import subprocess as sp,tempfile,math,gzip,json,time,sys
J={}
for b in (2,0,1,3,4,5,6):
 for name,mask in [('train',15),('first',3),('second',12)]:J[name+str(b)]=(b,mask,0,.032)
for name,mask in [('empty',0),('lateNoA',11),('lateNoB',7),('earlyNoA',14),('earlyNoB',13),('crossLeft',6),('crossRight',9),('noA',10),('noB',5)]:J[name]=(2,mask,0,.032)
J.update(off=(2,15,0,0.),reuse=(2,15,1,.032),reuseLate=(2,12,1,.032))
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/seven'
  sp.run(['c++','-O3','-std=c++17','-ffp-contract=off','seven.cpp','-o',exe],check=True)
  order=['train2','first2','second2','off','lateNoA','lateNoB','reuse','reuseLate']+[f'train{b}'for b in [0,1,3,4,5,6]]
  for k in order+[i for i in J if i not in order]:
   path=Path(k+'.gz')
   if 'resume'in sys.argv and path.exists():continue
   b,mask,reuse,g=J[k]
   job=(4,2,b,g,.467,-1.263,mask,reuse)
   t=time.monotonic()
   p=sp.run([exe],input=' '.join(map(str,job))+'\n',text=True,stdout=sp.PIPE)
   r=[list(map(float,row.split()))for row in p.stdout.splitlines()]
   print(k,p.returncode,time.monotonic()-t,r[-1][:7]if r else None,flush=True)
   assert p.returncode==0 and len(r)==99 and all(len(row)==49 for row in r)
   path.write_bytes(gzip.compress(json.dumps([job,r],separators=(',',':')).encode(),mtime=0))
