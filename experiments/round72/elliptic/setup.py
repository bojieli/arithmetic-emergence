from pathlib import Path
p=Path('inverse.cpp').read_text().replace('double amplitude;','double amplitude;')
p=p.replace('struct Profile','double ellipticRatio=1.;\nstruct Profile',1)
p=p.replace('for(int n:{M,H}){','for(int index:{0,1}){\n  int n=200;double scale=index?1./ellipticRatio:ellipticRatio;')
p=p.replace('width*width','width*width*scale*scale').replace('double t=exp(logs[i])','double t=1.')
p=p.replace('ifstream in("profiles.txt");in>>cx;for(auto&x:lx)in>>x;in>>cy;for(auto&y:ly)in>>y;assert(in);','')
p=p.replace('while(cin>>id>>e>>v>>b){','''for(int group:{0,1}){
  ellipticRatio=1;
  double speed=group?.40:.27;
  auto circular=measurements({1.,1.,speed});
  e=circular[0];v=circular[1];b=circular[2];
  cout<<4*group<<" 1 1 1 "<<speed<<" 0 "<<e<<" "<<v<<" "<<b<<endl;
  ellipticRatio=1.25;
''').replace('cout<<id<<" "<<u[0]<<" "<<u[1]<<" "<<u[2]<<" "<<err<<" "<<it<<endl;', '''for(int j:{1,2,3}){
     double x=ellipticRatio*u[0],y=u[0]/ellipticRatio;
     if(j>1)swap(x,y);
     cout<<4*group+j<<" "<<x<<" "<<y<<" "<<u[1]<<" "<<u[2]<<" "<<int(j==3)<<" "<<e<<" "<<v<<" "<<b<<endl;
    }''')
Path('design.cpp').write_text(p)
for stage in ['truth','spatial']:
 s=Path('parent_'+stage+'.cu').read_text()
 s=s.replace('int m=extended?500:300,n=m,h=extended?150:120,T=extended?600:300;','int m=200,n=500,h=200,T=600;')
 s=s.replace('double A,double width){','double A,double wx,double wy,bool rot){')
 s=s.replace('(U*U+h*h*Y*Y)/(width*width)','U*U/(wx*wx)+h*h*Y*Y/(wy*wy)')
 s=s.replace('d=eps*env*cell(x,0)','d=eps*env*cell(rot?y:x,0)')
 s=s.replace('d*cos(2*TAU*r/5+F*S)','d*cos(2*TAU*(rot?(r+5-((x*y)%5))%5:r)/5+F*S)')
 s=s.replace('argc!=7','argc!=9').replace('width=atof(argv[6]);','wx=atof(argv[6]),wy=atof(argv[7]);bool rot=atoi(argv[8]);')
 s=s.replace('axis,v,i?.004:0,t,A,width);','axis,v,i?.004:0,t,A,wx,wy,rot);')
 s=s.replace('const Center*cen,double2*out){','const Center*cen,double2*out,bool rot){')
 s=s.replace('int base=g.id(x,0,(w0+l+g.n)%g.n);','int base=g.id(rot?0:x,rot?x:0,(w0+l+g.n)%g.n);')
 s=s.replace('centers+j,&rec->tag);','centers+j,&rec->tag,rot);').replace('centers+age+t,&data[age+t].tag);','centers+age+t,&data[age+t].tag,rot);')
 if stage=='truth':
  s=s.replace('printf("%.17g %.17g\\n",earlier.w,earlier.energy);','''double center,xplus,yplus;
 CHECK(cudaMemcpy(&center,ua[0],8,cudaMemcpyDeviceToHost));
 CHECK(cudaMemcpy(&xplus,ua[0]+25,8,cudaMemcpyDeviceToHost));
 CHECK(cudaMemcpy(&yplus,ua[0]+25*m,8,cudaMemcpyDeviceToHost));
 printf("%.17g %.17g %.17g %.17g %.17g\\n",earlier.w,earlier.energy,center,xplus,yplus);''')
 assert 'n=500,h=200' in s and 'rot?y' in s
 Path(stage+'.cu').write_text(s)
