from pathlib import Path
s=Path('../../round149/rejection/projection.cpp').read_text()
s=s.replace('argc>14','argc>16').replace('cos(delta*z),D=3','cos(delta*z+atof(argv[14])),D=3').replace('cos(delta*mod(z+w-B));','cos(delta*mod(z+w-B)+atof(argv[15]));')
t=Path('../../round145/disorder/run_noise.py').read_text()
s=s[:s.index(' int kind=')]+t[t.index(' double noise='):t.index(' array<array<int,4>,125> links;\'\'\'')]+s[s.index(' array<array<int,4>,125> links;'):]
s=s.replace('    cout<<" "<<real(z)<<" "<<imag(z);','''    Z f{};double m=0;
    for(int i=0;i<125;i++){
     f+=u[B+j][i]*h1[i%5]/25.;
     m+=u[B+j][i]/125.;
    }
    cout<<" "<<real(z)<<" "<<imag(z)<<" "<<real(f)<<" "<<imag(f)<<" "<<m;''')
s=s.replace('if(n==0||n==nt)read(n);','if(n==nt||(atof(argv[12])==0&&n%40==0))read(n);')
Path('send.cpp').write_text(s)
