from pathlib import Path
s=Path('../../round1694/bound/remote.py').read_text().replace('[25204:]','[29768:]').replace('x,25','x,49').replace('12:-12','24:-24').replace('x[b]),25','x[b]),49')
s=s.replace(' nested=(-1e9,);',' matched=(-1e9,);nested=(-1e9,);')
s=s.replace('   gap=u-v','''   ix=np.searchsorted(v,u).clip(1,len(v)-1)
   ix-=abs(v[ix-1]-u)<abs(v[ix]-u)
   for length in (lag,lag+8,lag+16):
    I=np.arange(len(u)-length)
    J=I+length
    K,L=ix[I],ix[J]
    mask=L-K>=lag
    p=u[I]-v[K];q=u[J]-v[L]
    y=(q-p-.5*(length-L+K)-.02*(abs(p)+abs(q)))*2e6/(length+L-K)
    if mask.any():
     j=int(np.where(mask,y,-np.inf).argmax())
     matched=max(matched,(float(y[j]),a,b,int(I[j]),int(J[j]),int(K[j]),int(L[j]),float(p[j]),float(q[j])))
   gap=u-v''').replace('return dict(nested=nested','return dict(matched=matched,nested=nested')
Path('remote.py').write_text(s)
