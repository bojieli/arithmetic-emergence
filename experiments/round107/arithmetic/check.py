from run import *
import subprocess,tempfile
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/test'
 subprocess.run(['c++','-std=c++17','-O3','check.cpp','-o',exe],check=True)
 lines=subprocess.check_output([exe],text=True).splitlines()
d=array('d',Path('0.bin').read_bytes())
out={};amp=[];gaps=[];hits=0;slopes=[];rad=[]
for line in lines:
 a=line.split()
 if a[0]=='derivative':
  eps,grad,diff=map(float,a[1:])
  slopes.append([eps,grad,diff])
  continue
 if a[0]=='range':
  ch,obs,pred,far=map(float,a[1:]);rad.append([ch,obs,pred,far])
  assert abs(obs/pred-1)<1e-11 and far==0
  continue
 i,j,t=map(int,a[1:4]);raw=list(map(float,a[4:]))
 base=((6*(i+1)+j+1)*4+t)*12
 gaps.append(max(abs(x-d[base+n%12])for n,x in enumerate(raw)))
 z,w=[2/12*sum(x*cmath.exp(-2j*pi*n*k/12)for n,x in enumerate(raw[:12]))for k in (1,2)]
 hit=min(abs(z),abs(w))>1e-10
 if i>=0 and j>=0 and t==2:
  assert hit and round(cmath.phase(-z*z*w.conjugate())/delta)*3%5==i*j%5
  hits+=1
 else:assert not hit
 amp.append([i,j,t,abs(z),abs(w)])
assert hits==25
g0=slopes[0][1];est=(4*slopes[1][2]-slopes[0][2])/3
print('force',slopes,g0,est,abs(g0/est-1))
print('range',rad)
print('max waveform diff',max(gaps))
out.update(magnitudes=amp,maxgap=max(gaps),derivative=slopes,richardson=est,ranges=rad)
Path('check.json').write_text(json.dumps(out,indent=1))
