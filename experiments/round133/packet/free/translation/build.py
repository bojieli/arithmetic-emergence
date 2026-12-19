from pathlib import Path
s=Path('../free.cu').read_text()
pairs=[('int main(){',Path('read.inc').read_text()+'\nint main(){'),
 ('History a[3];','History a[3];Extra *x,*xo;OK(cudaMalloc(&x,sizeof(Extra)*nb));OK(cudaMalloc(&xo,sizeof(Extra)*(T+1)));'),
 ('   if(c.full)forecast<true>', '   if(c.full)forecast<true>'),
 ('    observe<<<nb,256>>>','    translations<<<nb,256>>>(c,a[0],a[1],a[2],x);collapse<12><<<1,256>>>(nb,x,xo+t/(4*c.n));\n    observe<<<nb,256>>>'),
 ('  vector<Short> y','  vector<Extra> h(T+1);OK(cudaMemcpy(h.data(),xo,(T+1)*sizeof(Extra),cudaMemcpyDeviceToHost));\n  vector<Short> y'),
 ('   cout<<id<<" "<<i;', '   if(i%(4*c.n)!=0)continue;\n   cout<<id<<" "<<i;'),
 ('for(double t:z[i/(4*c.n)].a)cout<<" "<<t;', 'for(double t:z[i/(4*c.n)].a)cout<<" "<<t;\n    for(double t:h[i/(4*c.n)].a)cout<<" "<<t;'),
 ('  OK(cudaFree(peaks));','  OK(cudaFree(x));OK(cudaFree(xo));OK(cudaFree(peaks));')]
for a,b in pairs:
 assert s.count(a)==1,a
 s=s.replace(a,b)
Path('read.cu').write_text(s)
