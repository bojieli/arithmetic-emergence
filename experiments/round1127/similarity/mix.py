from pathlib import Path
s=Path('rescale.cpp').read_text()
s=s.replace('int k=atoi','double U=atof(argv[9]); int k=atoi')
s=s.replace('auto step=[&]', 'auto L=&u[((j+4)%5)*n],D=&u[((j+1)%5)*n]; auto step=[&]')
s=s.replace('double F=(2*z[i]-l[i]-d[i])*.125*((3-sqrt(5.))/2);','double F=.125*(U*(2*z[i]-l[i]-d[i])*((3-sqrt(5.))/2)+(1-U)*(2*z[i]-L[i]-D[i]));')
s=s.replace('double energyV=((3-sqrt(5.))/2)*.125*restored(j)*.125*(2*restored(j)-restored((j+2)%5)-restored((j+3)%5));','double energyV=.125*restored(j)*.125*(U*((3-sqrt(5.))/2)*(2*restored(j)-restored((j+2)%5)-restored((j+3)%5))+(1-U)*(2*restored(j)-restored((j+1)%5)-restored((j+4)%5)));')
Path('mix.cpp').write_text(s)
