from ground import *
print('case,radius,mode,detector,minamp,peak_reverse_share,firstloss,minrate,maxrate,meanrate,sd32,minlaunch,mincurrent,mintotal,drift')
for path in sorted(Path('branches').glob('*.csv')):
 a=np.genfromtxt(path,delimiter=',',names=True)
 assert len(a)==6145
 for prefix in ['','f']:
  for m,mass in zip('ab',[.4156269377774534,.3594356706798569]):
   def read(b):return a[b+prefix+m+'r']-1j*a[b+prefix+m+'i']
   q=read('');d=read('d')
   f=(q+1j*d/mass)/2;g=q-f
   share=abs(g)**2/(abs(f)**2+abs(g)**2)
   for name,z in [('raw',q),('positive',f),('reverse',g)]:
    w=-2*np.angle(z[1:]/z[:-1])
    amp=abs(z/z[0])
    fail=np.where((amp[1:]<.05)|(w<=0)|(w>=np.pi*2))[0]
    avg=np.convolve(w,np.ones(64)/64,'valid')
    print(path.stem,12 if prefix else path.stem.split('_')[1],m,name,*['%.8g'%x for x in (amp.min(),share.max(),a['t'][fail[0]+1] if len(fail) else -1,w.min(),w.max(),w.mean(),avg.std(),min(a['inner']/a['non'][0]),min(a['inner']/a['non']),min(a['core']/a['total'][0]),max(abs(a['total']/a['total'][0]-1)))],sep=',')
