from acquire import *
def selfsource():
 s=source().replace('double ab=','double alpha=atof(argv[16]),beta1=atof(argv[17]),cp=atof(argv[18]); double ab=')
 s=s.replace('cos(delta*z)','cos(delta*z+alpha)').replace('cos(delta*mod(z+rel+bshift))','cos(delta*mod(z+rel+bshift)+beta1)').replace('polar(1.,wave*X)','polar(1.,wave*X+cp)')
 s=s.replace('int t=mod(w-B);Z amp{};', 'int t=mod(w-B);Z amp{},first{};').replace('neutral+=x/125.;','neutral+=x/125.;first+=x*polar(2./125,-delta*(i%5));').replace('double vals[2]={neutral,norm(amp)};','double vals[4]={neutral,norm(amp),first.real(),first.imag()};').replace('fwrite(vals,8,2,stdout);','fwrite(vals,8,4,stdout);')
 return s
def tasks():
 for tag,amp,alpha,beta,ox in [('raw',.25,0,0,0),('large',1.5,0,0,0),('relative',.25,.37,-.82,137)]:
  for a in range(-1,5):
   for b in range(-1,5):
    yield (tag,8,1,a,b,1,1,.001,40,.15,amp,0,0,0,ox,0,alpha,beta,0)
 for b in [0,1,2]:
  for tag,d,q,g,L,ca,cp in [('off',8,1,0,40,.15,0),('coarse',4,1,.001,40,.15,0),('fine',16,1,.001,40,.15,0),('length',8,1,.001,80,.15,0),('inverse',8,-1,.001,40,.15,0),('absent',8,1,.001,40,0,0),('cphase',8,1,.001,40,.15,.71),('coarseoff',4,1,0,40,.15,0)]:
   yield (tag,d,q,2,b,1,1,g,L,ca,.25,0,0,0,0,0,0,0,cp)
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/ss'
  subprocess.run(['c++','-std=c++17','-O3','-I.','-x','c++','-','-o',exe],input=selfsource(),text=True,check=True)
  def compute(job):
   v=array('d',subprocess.check_output([exe,*map(str,job[1:])]))
   assert len(v)==4*(1+4*job[1]*job[8]*5)
   return v
  raw=array('d')
  with ThreadPoolExecutor(3)as pool:
   for i,v in enumerate(pool.map(compute,tasks())):
    raw.extend(v)
    if i%12==0:print(i,len(raw),flush=True)
  if sys.byteorder!='little':raw.byteswap()
  Path('self.bin').write_bytes(raw.tobytes())
