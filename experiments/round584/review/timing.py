import numpy as np,glob,os,json
if os.path.isdir('/public-tools/r492'):
 os.chdir('/public-tools/r492/runs')
 for path in sorted(glob.glob('*.npy')):
  if path.startswith(('pure','wide','even','smallstep')):
   W=(np.load(path).reshape(-1,5,5,5)-1)@np.exp(4j*np.pi*np.arange(5)/5)
   t=np.arange(len(W))*2
   p=np.unwrap(np.angle(W[:,0,0]))
   for start in [0,1000,2000]:
    q=(t>=start)&(t<start+1000)
    fit=np.polyfit(t[q],p[q],1)
    err=abs(p-np.polyval(fit,t))
    print(path,start,'slope %.8g'%fit[0],'endmax',*[round(err[(t>=start+1000)&(t<=stop)].max(),5) for stop in (13000,18000)],'cross',next((u for u,v in zip(t,err) if u>=start+1000 and v>1),'-'))
if os.path.isdir('/tmp/r477'):
 os.chdir('/tmp/r477/runs')
 for path in ['full0.394591845','half0.394591845','weaker']:
  a=[json.loads(l) for l in open(path+'.light.jsonl') if l.endswith('\n')]
  t=np.array([r['t'] for r in a]);y=np.sqrt([r['yvar'] for r in a])
  print(path,'tend',t[-1],'first1e-5,1e-4',*[next((u for u,v in zip(t,y) if v>s),'-') for s in (1e-5,1e-4)])
  for lo,hi in [(12000,14500),(12500,15000)]:
   q=(t>=lo)&(t<hi)
   slope=np.polyfit(t[q],np.log(y[q]),1)[0]
   print(lo,hi,'slope %.7g'%slope)
