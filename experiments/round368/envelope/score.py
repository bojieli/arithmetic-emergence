import numpy as np
for file in ['data.txt','expanded.txt']:
 rows=np.loadtxt(file)
 print(file,len(rows))
 off=int(file.startswith('exp'))
 assert rows.shape==(400+32*off,14+off)
 print('action error,energy error,wall',np.max(abs(rows[:,[9+off,12+off,8+off]]),axis=0))
 d={tuple(x[:6+off]):x[6+off:] for x in rows}
 assert len(d)==len(rows)
 for group in (range(3) if off else range(5)):
  a=[];dif=[]
  for k,v in d.items():
   if k[-2]!=group or k[-1]!=4 or k[1+off]!=4:continue
   p=list(k);p[1+off]=8;coarse=d[tuple(p)]
   p[2+off]=240 if off else 144;large=d[tuple(p)]
   if off:
    print('f,R,mode,inner,rms,wall,energy,loss,initial',k[0],k[1],group,*v[:3],v[4],v[5],d[k[:-1]+(0,)][4])
   else:
    p[2]=96;p[3]=2;dif.append(abs(coarse[0]-d[tuple(p)][0]))
   a.append([v[0],abs(v[0]-coarse[0]),abs(coarse[0]-large[0]),v[2]])
  print('mode',group,'min',min(x[0] for x in a),'max,mesh,box,wall',np.max(a,axis=0),'dt',max(dif,default=None))
