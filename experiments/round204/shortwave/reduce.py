from pathlib import Path
s=Path('feedback.cpp').read_text().replace('argc!=5','argc!=6')
s=s.replace('vector<Wave> y','vector<array<double,2>> y').replace('vector<array<double,2>> source','vector<double> source')
s=s.replace('i%W-edge);','i%W-edge+int(round(20/dx)));').replace('det=edge+int(round(20/dx));','det=edge;')
s=s.replace('512<<q','atoi(argv[5])')
s=s.replace('double w=(j-edge)*dx;', 'double w=(j-edge+int(round(20/dx)))*dx;')
s=s.replace('  printf("%.12g %.17g %.17g %.17g",t,analytic[det],y[det][2],y[det][3]);','  printf("%.12g %.17g %.17g",t,analytic[det],integral[0][tick-start][0]);')
s=s.replace('  for(int q=0;q<1;q++)for(double a:integral[q][tick-start])printf(" %.17g",a);','  if(t>40/c+6){putchar(10);break;}')
s=s.replace('  for(int j=0;j<edge;j++){','  int extent=min(edge,int(ceil((40/c+6-t)/dt))+3);\n  for(int j=0;j<extent;j++){')
s=s.replace('for(int w=1;w<W-1;w++){','for(int w=edge-extent+1;w<edge+extent;w++){')
a=s.index('    Source q;')
b=s.index('     double f=y',a)
s=s[:a]+'''    double xr=(1-a)*x[r][0]+a*x[r+1][0],xi=(1-a)*x[r][1]+a*x[r+1][1];
    double u=analytic[w];
    double force[2]={2*a3*lambda*u*xr-mass[0]*y[i][0],2*a3*lambda*u*xi-mass[1]*y[i][1]};
    source[i]=2*a3*m0*(xr*y[i][0]+xi*y[i][1]);
    for(int k=0;k<2;k++){
''' +s[b:]
a=s.index('     bool allowed=')
b=s.index('   }\n  }\n  y.swap',a)
s=s[:a]+'''     int i=u.i;
     double val=(1-u.r)*((1-u.w)*source[i]+u.w*source[i+1])+u.r*((1-u.w)*source[i+W]+u.w*source[i+W+1]);
     sum[0]+=val;
    }
    double factor=(tick==start?.5:1.)*dt*dt*d/atoi(argv[5]);
    integral[q][tick-start+d][0]+=factor*sum[0];
''' + s[b:]
Path('reduced.cpp').write_text(s)
