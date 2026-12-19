from pathlib import Path
s=Path('tangent.cpp').read_text().replace(' auto drift=', ''' for(int i=1;i<n;i++)for(int j=0;j<2;j++){
  double v=A[j][i];if(v>1e-12)a[i].U[j]=W[j]*W[j]+B*(A[j][i-1]-2*v+A[j][i+1])/(h*h*v);
 }
 auto drift=''')
Path('stable.cpp').write_text(s)
s=Path('run.py').read_text().replace('./tangent','./stable').replace("f't_", "f's_").replace('[(.5,4,768)','[(.125,4,768),(.5,4,768)')
Path('stable.py').write_text(s)
