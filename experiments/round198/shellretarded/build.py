from pathlib import Path
s=Path('radial.cpp').read_text()
a=s.index(' // Integrate the receiver')
b=s.index(' for(int tick=',a)
s=s[:a]+r''' int nt=stop-start,det=edge+int(round(20/dx));
 struct Node {int i;double r,w,axial;};
 vector<vector<Node>> shell[3];
 vector<Wave> integral[3];
 vector<array<double,2>> source(sz);
 for(int q=0;q<3;q++){
  int nmu=64<<q;
  shell[q].resize(nt+1);integral[q].resize(nt+1);
  for(int d=1;d<=nt;d++){
   double rad=c*dt*d;
   for(int m=0;m<nmu;m++){
    double mu=(2*m+1.)/nmu-1.;
    double b=rad*sqrt(1-mu*mu)/dx;
    double w=rad*mu/dx+det;
    shell[q][d].push_back(Node{int(b)*W+int(w),b-int(b),w-int(w),rad*mu+20});
   }
  }
 }
''' +s[b:]
a=s.index('  printf("%.12g"')
b=s.index('  for(int j=1;j<W-1',a)
s=s[:a]+r'''  printf("%.12g %.17g %.17g %.17g",t,analytic[det],y[det][2],y[det][3]);
  for(int q=0;q<3;q++)for(double a:integral[q][tick-start])printf(" %.17g",a);
  putchar('\n');
''' +s[b:]
s=s.replace('    for(int k=0;k<4;k++){','    source[i]={force[2],force[3]};\n    for(int k=0;k<4;k++){')
s=s.replace('  y.swap(yp);x.swap(xp);',r'''  for(int q=0;q<3;q++){
   for(int d=1;d<=stop-tick;d++){
    Wave sum={};
    for(auto &u:shell[q][d]){
     bool allowed=abs(u.axial+20)<=9+c*t;
     for(int k=0;k<2;k++){
      int i=u.i;
      double val=(1-u.r)*((1-u.w)*source[i][k]+u.w*source[i+1][k])+u.r*((1-u.w)*source[i+W][k]+u.w*source[i+W+1][k]);
      sum[k]+=val;
      if(allowed)sum[k+2]+=val;
     }
    }
    double factor=(tick==start?.5:1.)*dt*dt*d/(64<<q);
    for(int j=0;j<4;j++)integral[q][tick-start+d][j]+=factor*sum[j];
   }
  }
  y.swap(yp);x.swap(xp);''')
Path('shell.cpp').write_text(s)
