from score import *
for k in sorted(Path('.').glob('m*_-1.gz')):
 key=k.stem[:-2]
 a=load(key+'-1')[2];b=load(key+'1')[2]
 q,f,v,d,init,mp=[[.5*(y-x)for x,y in zip(c,e)] for c,e in zip(a[1:],b[1:])]
 s=[x+y for x,y in zip(q,f)]
 dot=fsum(x*y for x,y in zip(q,f))/len(q)
 spec=[spectrum([q,f,v],n)for n in range(1,26)]
 j=max(range(len(spec)),key=lambda i:abs(spec[i][0]))
 Q,F,V=spec[j]
 print(key,*['%.8g'%x for x in (rms(q),rms(f),rms(v),rms(f)/rms(q),dot/rms(q)/rms(f),rms(v)/rms(q),err(s,v)/rms(v),j+1,abs(F/Q),abs(V/Q),(V/Q).real,(V/Q).imag)])
