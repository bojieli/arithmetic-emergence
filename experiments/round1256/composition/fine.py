from pair import *
rows=[]
for b in (1,-1,0):
 a=local('12',.25,360 if b else 0,b,3072 if b else 3104)
 print('run',b,'energy',min(a['inner']/a['non'][0]),min(a['inner']/a['non']),max(abs(a['total']/a['total'][0]-1)))
 for m in 'ab':
    print('phase',m,*signal(a,m,'positive')[1:])
    z=a[m+'r']-1j*a[m+'i'];p=-np.unwrap(np.angle(z/z[0]))
    bad=np.flatnonzero((np.diff(p)<=0)|(np.diff(p)>=np.pi)|(abs(z[1:]/z[0])<=.05))
    print('raw failure',a['t'][bad[0]+1] if len(bad) else 'none')
t,T,Y=compare(.25,1,'12');_,V,Z=compare(.25,-1,'12')
for tag,v,y in [('pos',T,Y),('neg',V,Z),('odd',t,(Y-Z)/2),('even',t,(Y+Z)/2)]:
 for start in (0,1200):
    q=t>=start
    for m,e in enumerate([*y,y[1]-y[0]]):
        a=score(t[q],v[q],e[q])
        rows.append(dict(sign=tag,start=start,mode=m,**a))
        print(tag,start,m,*[round(float(a[k]),6) for k in ('peak','age','final','rms','l','r')])
save('fine',rows)
