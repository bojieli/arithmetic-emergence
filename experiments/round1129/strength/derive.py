from pathlib import Path
s=Path('../../round1121/plateau/plateau.cpp').read_text()
s=s[:s.index('  if(measure){\n   double E')]+'''  x.swap(b); y.swap(c);
 }
}
'''
s=s.replace('V x(N),','int strideGraph=atoi(argv[9]);double scale=strideGraph==1?1.:(3-sqrt(5.))/2; V y(N),c(N),dy(N); V x(N),')
s=s.replace('x[j*n+i]=amp*cos(theta)+g;', 'x[j*n+i]=amp*cos(theta);y[j*n+i]=g;')
s=s.replace('b[j*n+i]=amp*m*sin(theta)+.5*','b[j*n+i]=amp*m*sin(theta);c[j*n+i]=.5*')
s=s.replace('double A=0,B=0;', 'double A=0,B=0,C=0,D=0;')
s=s.replace('A+=x[j*n','C+=y[j*n+lround(10/h)]*cos(phase)/50; D+=y[j*n+lround(10/h)]*sin(phase)/50; A+=x[j*n')
s=s.replace('fwrite(&B,8,1,stdout);','fwrite(&B,8,1,stdout);fwrite(&C,8,1,stdout);fwrite(&D,8,1,stdout);')
s=s.replace('q[i]=p[i]*(2+r[i]*p[i]);','{q[i]=p[i]*(2+r[i]*p[i]);dy[j*n+i]=2*(1+r[i]*p[i])*y[j*n+i];}')
s=s.replace('auto step=[&]', '''auto Y=&y[j*n],C=&c[j*n],L=&dy[((j+4)%5)*n],Z=&dy[j*n],D=&dy[((j+1)%5)*n];
   auto step=[&]''').replace('j+4','j+5-strideGraph').replace('j+1','j+strideGraph')
s=s.replace('double F=(2*z[i]-l[i]-d[i])*.125;', '''double F=(2*z[i]-l[i]-d[i])*.125*scale;
    double dF=(2*Z[i]-L[i]-D[i])*.125*scale;
    double dlap=(16*(Y[i+1]+Y[i-1])-30*Y[i]-(i==1?-Y[1]:Y[i-2])-Y[i+2])/(12*h*h);
    double da=dlap-.5*((1+p[i]*r[i])*dF+Y[i]*r[i]*F);
    C[i]=t?2*Y[i]-C[i]+dt*dt*da:Y[i]+dt*(C[i]+.5*dt*da);''')
s=s.replace('q[n-2]=p[n-2];','C[n-2]=Y[n-2];C[n-1]=Y[n-1];q[n-2]=p[n-2];')
Path('tangent.cpp').write_text(s)
