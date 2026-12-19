from pathlib import Path
s=Path('../../round503/late/evolve.cu').read_text()
step=s[s.index('__global__'):s.index('int main')]
e=step.replace('void step','void energy').replace('double dh,double dt,bool init','double dh,double dt,bool init,double* e').replace(' int n=nr*nz,c=blockIdx.y*n+p;', ' int n=nr*nz;').replace(' if(p>=n)return;', ' if(p>=nr*nz)return;').replace('j=p%nz,k=blockIdx.y;', 'j=p%nz;').replace('if(i>=nr-2||j<2||j>=nz-2){old[c]=x[c];return;}','''if(i>=nr-2||j<2||j>=nz-2){e[p]=0;return;}
 double total=0;
 for(int k=0;k<125;k++){
 int c=k*n+p;''')
e=e[:e.index(' old[c]=')]+''' double mom=init?old[c]:(v-old[c])/dt+.5*dt*acc;
 double uz=8*(q[1]-q[-1])+q[-2]-q[2];
 double ur=i?8*(q[nz]-q[-nz])+q[i==1?0:-2*nz]-q[2*nz]:0.;
 double f=v*(2+v);
 double a1=f-fld(y*25+(k+5)%25);
 double a2=f-fld(((y+1)%5)*25+a*5+(z+a)%5);
 total+=.5*(mom*mom+(uz*uz+ur*ur)*dh/12)+(a1*a1+a2*a2)/64;
 }
 e[p]=total/125;
}
'''
Path('diag.h').write_text(e)
s=s.replace('int main',e+'int main')
# kernel argument nr must be true stride. grid is truncated at R=64 for energy
s=s.replace(' double *x,*u,*out;', ''' double *x,*u,*out,*e;
 int nn=1+int(ceil(64/h));
 size_t records=(size_t)nn*nz*(T/10+1);
 CHECK(cudaMalloc(&e,8L*records));''')
s=s.replace(' if(p>=nr*nz)return;', ' if(p>=nr*nz||p>=(1+int(ceil(64/sqrt(1/(12*dh)))+1.e-10))*nz)return;')
s=s.replace('bool init,double* e)', 'bool init,double* e,int nn)').replace('(1+int(ceil(64/sqrt(1/(12*dh)))+1.e-10))*nz','nn*nz')
s=s.replace('  step<<<','''  if(t%(stride*10)==0)energy<<<(nn*nz+255)/256,256>>>(x,u,nr,nz,1/(12*h*h),dt,t==0,e+(size_t)nn*nz*(t/(stride*10)),nn);
  if(t%(stride*100)==0){CHECK(cudaDeviceSynchronize());fprintf(stderr,"t %d\\n",t/stride);}
  step<<<''')
s=s.replace(' fwrite(buf.data(),8,buf.size(),stdout);',''' fwrite(buf.data(),8,buf.size(),stdout);
 buf.resize(records);
 CHECK(cudaMemcpy(buf.data(),e,records*8,cudaMemcpyDeviceToHost));
 fwrite(buf.data(),8,records,stdout);''')
assert step in s
Path('evolve.cu').write_text(s)
s=Path('../../round503/late/run.py').read_text().replace("family,mode=sys.argv[1:3]","family,motion,case=sys.argv[1:4]\nmode='rest' if motion=='rest' else 'boost' if case=='B' else 'kick'").replace("'../r494/'+","").replace("name=f'{family}_{mode}_{T}_{h}_{dt}_{pad}.npz'","name=f'{family}_{motion}_{case}_{T}_{h}_{dt}'").replace('if Path(name).exists():return','if Path(name+".npz").exists():return')
s=s.replace(" print(name,'ready'",""" if case=='C':X*=.1
 if case=='D':
  for i in range(0,125,5):
   x=X[:,i:i+5];x+=.15*(x-x.mean(axis=1,keepdims=True))
 if case=='E':X-=X.mean(axis=1,keepdims=True)
 print(name,'ready'""")
s=s.replace("  assert proc.wait()",'''  shape=(T//10+1,1+int(np.ceil(64/h)),nz)
  E=np.frombuffer(proc.stdout.read(int(np.prod(shape))*8),float).reshape(shape)
  assert np.all(np.isfinite(E)) and np.min(E)>=0
  assert proc.wait()''')
s=s[:s.index(" np.savez(name")]+'''
 np.save(name+'.energy.npy',E)
 np.savez(name+'.tmp',z=z,W=W)
 os.replace(name+'.tmp.npz',name+'.npz')
 print(name,'done',time.time()-start,flush=True)
run(int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),96)
'''
Path('run.py').write_text(s)
