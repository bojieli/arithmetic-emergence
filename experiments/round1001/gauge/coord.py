from pathlib import Path
s=Path('energy.cpp').read_text().replace('mode<9','mode<11').replace('if(mode==3)','if(mode==3||mode==9)')
s=s.replace('A[a]=F[a]*(2+F[a]);','''if(mode>=9){
      double r=hypot((j-m)*h+z,l*dr),q=r/(.02*c),y=q-int(q);
      double b0=clamp((96-r)/16.,0.,1.),win=b0*b0*b0*(10+b0*(-15+6*b0));
      auto p=&u[int(q)*N+k];
      F[a]=win*((1-y)*p[0]+y*p[N]);p+=20001*N;
      ft[a]=win*((1-y)*p[0]+y*p[N]);
    }
    A[a]=F[a]*(2+F[a]);''')
Path('coord.cpp').write_text(s)
s=Path('run.py').read_text().replace("'./energy'","'./coord'").replace("f'{n}_","f'coord{n}_").replace('support=96','support=100')
Path('runcoord.py').write_text(s)
s=Path('scores.py').read_text().replace(",'global']",",'global','coordW','coordB']").replace("'[0-9]*.npz'","'coord[0-9]*.npz'")
Path('coordscore.py').write_text(s)
