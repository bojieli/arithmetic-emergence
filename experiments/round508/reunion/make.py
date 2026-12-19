from pathlib import Path
base=Path('../../round497/impulse')
s=(base/'ec.cu').read_text()
s=s.replace('double impulse){','double impulse,const double*ctr){').replace('double imp){','double imp,const double*ctr){').replace('impulse*z*','impulse*(z-(ctr?ctr[1]/ctr[0]:0.))*').replace('imp*z*','imp*(z-(ctr?ctr[1]/ctr[0]:0.))*')
s=s.replace('for(int i=0;i<=N;i++){','''double *measure;ck(cudaMalloc(&measure,6*8));int local=atoi(argv[8]);double spacing=atof(argv[9]);
 for(int i=0;i<=N;i++){''')
a=s.index('    double imp=')
b=s.index('    if(i%stride==0)energy',a)
s=s[:a]+'''    double imp=0;
    for(int j=0;j<3;j++){
      double t=i*dt-j*spacing;
      if(t>0&&t<D)imp+=(j==1?-2:1)*lam*dt*2*pow(sin(M_PI*t/D),2.)/D;
    }
    double*ctr=nullptr;
    if(local&&imp!=0){
      if(i%stride==0)ctr=stats+10*(i/stride);
      else {ck(cudaMemsetAsync(measure,0,6*8));moment<<<(R*Z+127)/128,128>>>(x,v,h,R,Z,measure);ctr=measure;}
    }
'''+s[b:]
s=s.replace('i?imp/dt:0);','i?imp/dt:0,ctr);').replace('dt/2,imp);','dt/2,imp,ctr);')
Path('reunite.cu').write_text(s)
s=(base/'ec.py').read_text().split('w=float(sys.argv')[0].replace("'./ec'","'./reunite'").replace('1-v*v),T))','1-v*v),T,int(style=="local"),300))')
s=s[:s.index('    span=')]+'''
    from read import lookup
    names=['track','e150','e100','peak','cent','origin']
    coords=[mom[:,1]/mom[:,0],mom[:,7]/mom[:,6],mom[:,9]/mom[:,8],np.array(peaks),cent,cent*0]
    traj={}
    for key,pos in zip(names,coords):
        traj[key]=pos
        traj['W'+key]=lookup(z,W[:,:,0],pos)
    np.savez_compressed(name,t=np.arange(len(I))*.5,mom=mom,width=width,w=w,D=D,v=v,h=h,dt=dt,L=L,**traj)
if __name__=='__main__':
 w=float(sys.argv[1])
 for h,dt,L in [(1,.05,900),(1,.025,900),(.75,.025,900)]:
    for v,D,style in [(0,0,'rest')]+[(v,120,s) for v in ([.02,.04,-.02] if dt==.05 else [.02]) for s in ['local','lab']]:
        start=time.time();run(w,D,v,h,dt,L,840,style=style)
        print(style,w,h,dt,L,v,D,time.time()-start,flush=True)
'''
Path('run.py').write_text(s)
