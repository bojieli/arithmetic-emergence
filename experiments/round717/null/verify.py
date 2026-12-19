from compact import *
from step import values
rows=values()
for dt in [.025,.05]:
 w=[];ex=[];fit=[]
 for key in 'abcd':
  f=Path(f'{key}_{str(dt)[1:]}.npz')
  if not f.exists():continue
  d=np.load(f);wc,o1,o2=d['w0']
  t=score(d['w0'],d['z0'][0],dt,52)
  r=rows[key,dt];ratio=r[2][-1]/r[1][-1]
  print(key,dt,'freq Δ*1e9',((np.array([wc,o1,o2])-np.array([r[1][0],r[1][1],r[2][1]]))*1e9).round(4),'ratio',round(t[-1],6),'err %',round(100*(t[-1]/ratio-1),5),'rate error %',round(100*(t[2]/r[1][-1]-1),5),round(100*(t[6]/r[2][-1]-1),5))
  w.append(targets[key][0])
  ex.append(ratio)
  fit.append(t[-1])
 if len(w)==4:
  print(dt,'cross',*[np.interp(0,np.log(q),w) for q in [ex,fit]])
