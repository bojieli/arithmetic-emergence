from pathlib import Path
src=Path('signed.py').read_text()
src=src.replace("Path('signed.cpp').write_text(raw)", """raw=raw.replace('double I=0,Q=0;', '''double I=0,Q=0,R=0;
 for(int i=1;i<N;i++){
    double x[B],y[B],g[B],r=i*h;
    for(int j=0;j<B;j++)x[j]=u[i*B+j]/r;
    flip(x,y);
    R+=.5*r*r*(grad(x,g)-grad(y,g));
 }
 ''').replace('%.15g %.15g','%.15g %.15g %.15g').replace('I*4*M_PI*h/25.);','I*4*M_PI*h/25.,(1-mode)*R*4*M_PI*h/25./om);')
Path('improved.cpp').write_text(raw)""")
src=src.replace('signed.cpp -o signed','improved.cpp -o improved').replace('./signed','./improved').replace('f"s{profile}', 'f"i{profile}').replace('I=out[:,2]', 'I=out[:,2],R=out[:,3]').replace('[.05,-.05,.25,-.25,1,-1]', '[.05,1]')
exec(src)
