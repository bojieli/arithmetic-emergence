from pathlib import Path
src=Path('vary.cu').read_text()
body=src[src.index(' int dx=x-N/2',src.index('void step(')):src.index('constexpr int NS')]
body=body.replace(' T a=q[i],g=v[i],u=p[i],rad=', ' T rad=')
body=body.replace(' T lambda=lap(v,x,y,z,w,N,i);',''' T S=0,L=0,C=0;
 for(int j=0;j<5;j++){S+=T(.2)*q[i+j*N];L+=T(.2)*l[i+j*N];}
 for(int j=0;j<5;j++)C+=T(.2)*(q[i+j*N]-S)*(l[i+j*N]-L);
 for(int j=0;j<5;j++,i+=N){
 T a=q[i],g=v[i],u=p[i],lambda=l[i];''')
body=body.replace('(linear?T(1):1+a)*lambda+G.f','(1+a)*lambda+G.f-c*((a-S)*(lambda-L)-C)').replace('pp[i]=0;return','pp[i]=0;continue')
body=body.replace('vv[i]=linear?out:out+T(.5)*out*out;', '}')
src=src[:src.index('template<bool linear,bool save>')]+Path('kernels').read_text()+body+src[src.index('constexpr int NS'):]
src=src[:src.index('  #define UPDATE')]+'''  T coeff=atof(argv[15]);
  project<<<nb,128>>>(q,v,N,coeff);
  applyM<<<grid,block>>>(v,vv,N);
  #define UPDATE(B) advance<B><<<nb,128>>>(q,p,v,qq,pp,vv,b,e,N,N/2-16,width,damp,dt,k==0,bc,coeff)
  if(sample){UPDATE(true);}else{UPDATE(false);}
'''+src[src.index('  if(sample){\n   CK(cudaGetLastError()'):]
Path('intervene.cu').write_text(src)
