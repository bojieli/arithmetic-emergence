from pathlib import Path
base=Path('../../round946/impulse')
for ell in [1,5]:
 s=(base/('impulse.cpp' if ell==1 else 'l5.cpp')).read_text()
 src=s
 s=s.replace('double plane(double t,double r)','double one(double t,double r)').replace('double plane3(double t,double r)','double three(double t,double r)')
 s=s.replace('225','180').replace('375','300').replace('x-300','x-240').replace('150','120')
 for line in src.splitlines():
  if 'const double x[]' in line or 'eval_jacobi' in line or 's+=w[k]' in line:
   target=line.replace('225','180').replace('375','300').replace('x-300','x-240').replace('150','120')
   s=s.replace(target,line)
 if ell==5:s=s.replace('int main(int','double plane3(double t,double r){return three(t,r)-2*three(t-210,r)+three(t-420,r);}\nint main(int')
 s=s.replace('int main(int','double plane(double t,double r){return one(t,r)-2*one(t-210,r)+one(t-420,r);}\nint main(int')
 Path(f'l{ell}.cpp').write_text(s)
 s=(base/('run.py' if ell==1 else 'l5.py')).read_text().replace('./impulse','./wave1')
 if ell==1:s=s.replace("f'{tag}_","f'l1/{tag}_")
 Path(f'l{ell}.py').write_text(s)
