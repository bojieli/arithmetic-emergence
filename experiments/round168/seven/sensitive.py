from run import *
jobs={'test1':(1,15,.032),'test3':(3,15,.032),'test4':(4,15,.032),'testA':(3,11,.032),'testB':(3,7,.032),'testOff':(3,15,0.)}
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/seven'
  sp.run(['c++','-O3','-std=c++17','-ffp-contract=off','seven.cpp','-o',exe],check=True)
  for k,(b,mask,g)in jobs.items():
   job=(4,1,b,g,.415,1.734,mask,0)
   r=[list(map(float,row.split()))for row in sp.check_output([exe],input=' '.join(map(str,job))+'\n',text=True).splitlines()]
   assert len(r)==99
   Path(k+'.gz').write_bytes(gzip.compress(json.dumps([job,r],separators=(',',':')).encode(),mtime=0))
   print(k,flush=True)
