from pathlib import Path
base=Path('../../round946/impulse')
s=(base/'higher.cpp').read_text()
s=s.replace('double plane(double t,double r)','double one(double t,double r)').replace('double plane3(double t,double r)','double three(double t,double r)')
s=s.replace('225','180').replace('375','300').replace('x-300','x-240').replace('150','120')
# Replace only constants in analytic pulse regions. Check quadrature nodes intact.
src=(base/'higher.cpp').read_text()
for line in src.splitlines():
 if 'const double x[]' in line:
  cur=next(k for k in s.splitlines() if 'const double x[]' in k)
  s=s.replace(cur,line)
s=s.replace('int main(int','''double plane(double t,double r){return one(t,r)-2*one(t-210,r)+one(t-420,r);}
double plane3(double t,double r){return three(t,r)-2*three(t-210,r)+three(t-420,r);}
int main(int''')
Path('wave.cpp').write_text(s)
s=(base/'high.py').read_text().replace('./higher','./wave').replace('high/','')
Path('run.py').write_text(s)
