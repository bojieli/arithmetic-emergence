from pathlib import Path
base=Path('../../round919/positions')
s=(base/'scatter.cpp').read_text().split('int main(')[0]+'''
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 Row S;
 if(fread(idx,4,N*5,stdin)!=N*5)return 1;
 for(auto p:{&S.f,&S.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 V u(N*L),m(N*L);
 for(int n=0;n<=lround(T/dt);n++){
  if(n%lround(1./dt)==0){
   for(int k=0;k<N;k++)fwrite(S.f.data()+k*L,8,ceil(12/h)+1,stdout);
  }
  for(int j=0;j<N*L;j++)u[j]=S.f[j]*(2+S.f[j]);
  graph(u,m);
  for(int j=0;j<N*L;j++)u[j]=.5*(1+S.f[j])*m[j];
  S.step(u,n);
 }
}
'''
Path('rad.cpp').write_text(s)
s=(base/'run.py').read_text().split('records=[]')[0]
s=s.replace('pre.append(f.tobytes())','''q=subprocess.check_output(['./rad',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+f.tobytes())
 x=np.frombuffer(q,'d').reshape(T+1,65,int(np.ceil(12/h))+1).transpose(0,2,1)[:,:,cl]
 w=x.reshape(T+1,-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 ph=np.angle(np.sum(w[:,0,None].conj()*w,axis=-1))
 amp=np.linalg.norm(w,axis=-1)
 np.savez_compressed(f'{tag}_{h}_{dt}.npz',phase=ph,amp=amp,neutral=x.mean(2),a=w[:,0])''')
Path('make.py').write_text(s)
