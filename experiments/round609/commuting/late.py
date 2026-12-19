from pathlib import Path
s=Path('out.cpp').read_text().replace('ifstream f("mixed_uniform.bin"','ifstream f(argv[6]').replace('if(m==0&&argc>6)','if(m==0&&argc>7)').replace('if(!m&&argc>6)','if(!m&&argc>7)').replace('round(50/dt)','round(1/dt)').replace('cout<<m*dt','fwrite(&re,sizeof(double),1,stdout);fwrite(&im,sizeof(double),1,stdout);if(false)cout<<m*dt')
s=s.replace('if(!isfinite(vv))break;','')
Path('late.cpp').write_text(s)
