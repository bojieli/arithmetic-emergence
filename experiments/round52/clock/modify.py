from pathlib import Path
x=Path('slab.cu').read_text()
for step in [4096,8192]:
 y=x.replace('int main()',Path('boost.inc').read_text()+'\nint main()').replace('vector<double> X(n)',f'Boost generator(q,lambda,eps,k,1./{step});vector<double> X(n)').replace('f=osc(J),','').replace('for(int i=0;i<m;i++){','Q sample=generator.get(J);for(int i=0;i<m;i++){').replace('A*(f+eps*q[b]*cos(B*(i%5)+sqrt(1.1+k*lambda)*J))','A*sample[5*b+(i%5)]')
 Path(f'boost{step}.cu').write_text(y)
Path('boost.in').write_text(''.join(f'{m} {s} {5*s} 120 240 {v} .01\n' for s in [4,8,16] for m in [5,25] for v in [0,.4]))
Path('validate.cu').write_text(x.replace('Z ep{},wp{};', 'for(int i=0;i<n;i++)printf("%.17g %.17g ",X[i],Z0[i]);printf("\\n"); swap(x,z);continue;Z ep{},wp{};'))
Path('validate.in').write_text('5 1 5 10 2 .4 .01\n25 1 5 10 2 .4 .01\n')
