from pathlib import Path
def edit(f,*pairs):
 p=Path(f);s=p.read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
edit('jobs.py',('ae1304','ae1313'),('[1.125,1.25,1,1.5]','[1,1.125,1.25,1.5]'))
for f in ['fetch.py','launch.py']:edit(f,('1301','1316'))
edit('launch.py',("'profile.txt',","'profile.txt','carriers.txt',"))
edit('monitor.py',('>=288','>=96'))
edit('equilibrium.cu',(' double u0,u1,tail;', ''' double modes[8][4][125];
 FILE *mfile=fopen("carriers.txt","r");
 if(!mfile)return 7;
 for(auto &pair:modes)for(auto &q:pair)for(double &val:q)if(fscanf(mfile,"%lf",&val)!=1)return 7;
 fclose(mfile);
 double u0,u1,tail;'''),('row[388]={','row[513]={'),('if(fwrite(row,sizeof(double),388,stdout)!=388)', '''CK(cudaMemcpy(row+388,a+offset+125*lround(100/h),125*sizeof(double),cudaMemcpyDeviceToHost));
    if(fwrite(row,sizeof(double),513,stdout)!=513)'''),*((x+'[j%25]',f'modes[ell][{k}][j]') for k,x in enumerate(('r0','i0','r1','i1'))))
edit('analyze.py',('9601,5,388','9601,5,513'),('384::2','384:388:2'),('385::2','385:388:2'),(' graph=np.zeros', ''' scale=float(Path(path).name.split('_')[0])
 m=np.array([.4156269377774534,.3594356706798569])
 w=np.loadtxt('params.txt')[:2]
 omega=np.sqrt(m*m-(m*m-w*w)/scale**2).sum()
 J=np.arange(125);x=J//5%5;y=J//25;z=J%5
 modes=[]
 for k in range(5):
  mode=(np.sqrt(5)*((x+k)%5==0)-1)*np.exp(2j*np.pi*(z+k*y)/5)
  modes.append(mode/np.sqrt(np.mean(abs(mode)**2)))
 modes=np.stack(modes,axis=1)
 assert np.max(abs(modes.conj().T@modes/125-np.eye(5)))<1e-12
 waves=(a[:-1,:,388:]@modes.conj())/125
 win=np.hanning(len(waves))
 spectrum=np.fft.fft(waves*win[:,None,None],axis=0)
 mask=abs(abs(2*np.pi*np.fft.fftfreq(len(waves),.5))-omega)<.02
 power=(abs(spectrum[mask])**2).sum(axis=(0,2))/(len(waves)*(win@win))
 total=(abs(waves)**2).sum(axis=2).mean(axis=0)
 graph=np.zeros'''),('rows.append(dict(rate0','rows.append(dict(power=float(power[i]),total=float(total[i]),rate0'))
