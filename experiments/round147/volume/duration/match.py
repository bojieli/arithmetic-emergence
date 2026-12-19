from pathlib import Path
import subprocess,sys
subprocess.run([sys.executable,'build.py'],check=True)
for kind in ('sphere','free'):
    t=Path(kind+'.cpp').read_text()
    t=t.replace(' auto launch=[&](int i,int j,int a)',' auto launch=[&](int i,int j,int a,double theta)')
    t=t.replace('return r>M*M?Z{}:radial[r];','''double beta=pow((1+1/(1+.04*(.2*log(84.79318771573914)-.8)))/2,2);
    double g0=1+.04*(.2*log(84.79318771573914)-.8);
    double om=sqrt(beta*(1+g0*g0)/2*K0*(5-sqrt(5.))/2+c2*4*pi*pi*r/(L*L));
    return r>M*M?Z{}:radial[r]*polar(1.,34.35*(theta/(4*h)-om));''')
    t=t.replace('launch(i,j,a)','launch(i,j,a,acos('+('trace' if kind=='sphere' else 'cos0')+'))')
    Path('matched'+kind+'.cpp').write_text(t)
s=Path('test.py').read_text().replace("['build.py']","['match.py']").replace("    subprocess.run([sys.executable,'build.py'],check=True)",'    pass').replace("exe+'.cpp'","'matched'+exe+'.cpp'").replace("f'd{d}","f'md{d}").replace("Path('test.json')","Path('match.json')")
Path('checkmatched.py').write_text(s)
