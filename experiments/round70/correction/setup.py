from pathlib import Path
for stage in ['truth','spatial']:
 s=Path('source_'+stage+'.cu').read_text()
 s=s.replace('double eps,double t){','double eps,double t,double A,double width){').replace('U*U+h*h*Y*Y+V*V','(U*U+h*h*Y*Y)/(width*width)+V*V').replace('a=env*amp','a=A*env*amp')
 s=s.replace('argc!=5','argc!=7').replace('int early=atoi(argv[4]);','double A=atof(argv[5]),width=atof(argv[6]);int early=atoi(argv[4]);')
 s=s.replace('axis,v,i?.004:0,t);','axis,v,i?.004:0,t,A,width);')
 if stage=='truth':
  token=' for(int t=-age;t<=(early?0:T);t++){'
  assert token in s
  s=s.replace(token,'''
 CHECK(cudaMemcpy(P,ua[0],8ULL*N,cudaMemcpyDeviceToDevice));
 update<<<(N+255)/256,256>>>(graph,pa[0],P,N);
 measure(-age,0,pa[0],P);
 Sample earlier;
 CHECK(cudaMemcpy(&earlier,data,sizeof(Sample),cudaMemcpyDeviceToHost));
 printf("%.17g %.17g\\n",earlier.w,earlier.energy);
'''+token)
 Path(stage+'.cu').write_text(s)
p=Path('modes.cpp').read_text().replace('int speed,int age','double v,int age,int id,int label,double A,double pilot').replace('p[M],v=speed*.01,g','p[M],g').replace('=osc(s)*env;','=osc(s)*env*A;').replace('polar(.004*A.size*env,','polar(.004*A.size*env*pilot,').replace('int label,double A,double pilot','int label,double amp,double pilot').replace('=osc(s)*env*A;','=osc(s)*env*amp;')
p=p.replace('<<k<<" "<<l<<" "<<speed<<" "<<age<<" "<<i','<<id<<" "<<label<<" "<<i')
p=p.split(' for(int k:{8,24,48,96})')[0]+'''
 ifstream cases("cases.txt");int id;
 double width,a,v,E,velocity,x,y,scale,pilot,ra,rv;
 while(cases>>id>>width>>a>>v>>E>>velocity>>x>>y>>scale>>pilot>>ra>>rv){
   simulate(A,B,96,192,v,230,id,0,scale,pilot);
   simulate(A,B,96,192,rv,230,id,1,ra,1.);
   cerr<<id<<" elapsed "<<elapsed()<<endl;
 }
}
'''
Path('reduced.cpp').write_text(p)
