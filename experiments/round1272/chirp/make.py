from pathlib import Path
s=Path('../../round1271/focus/focus.cu').read_text().replace('double width=atof(argv[5]);','double width=70,kappa=atof(argv[5]);').replace('*(h<2?1.:pow(70./width,1.5))','')
s=s.replace('x[i]={f,0};v[i]={0,-f*sqrt(m[1])};','''double phase=(h<2?-1.:1.)*kappa*.5*r*r*dr*dr/(width*width);
   x[i]={f*cos(phase),f*sin(phase)};
   v[i]={sqrt(m[1])*x[i].y,-sqrt(m[1])*x[i].x};''').replace('dt,dr,width,h,pk','dt,dr,kappa,h,pk')
Path('chirp.cu').write_text(s)
