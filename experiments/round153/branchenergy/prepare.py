from pathlib import Path
s=Path('base.cu').read_text().replace('int main(){',Path('meter.inc').read_text()+'\nint main(){')
s=s.replace('q,p,1,amp,12.*REF','q,p,SR,amp,SW*REF')
s=s.replace(' int center;',''' meter<<<NB,BS>>>(q,p,src);
 localSum<<<NB,BS>>>(src,part);
 totalSum<<<1,BS>>>(part,sums);
 double energy;
 OK(cudaMemcpy(&energy,sums,8,cudaMemcpyDeviceToHost));
 fprintf(stderr,"energy %.17g\\n",energy);
 int center;''')
assert 'energy %.17g' in s and 'SR,amp' in s
Path('model.cu').write_text(s)
