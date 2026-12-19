from pathlib import Path
s=Path('perturb.cu').read_text()
s=s[:s.index('__global__ void receive')]+Path('channels.inc').read_text()
s=s.replace('NC=7','NC=14')
base=Path('perturb.cu').read_text()
s+=base[base.index('__device__ double warpSum'):base.index('__global__ void measure')]
s+=Path('tangent-meter.inc').read_text()
s+=base[base.index(' __shared__ double tmp'):base.index('int main()')]
s+=Path('tangent-main.inc').read_text()
Path('predict.cu').write_text(s)
r=Path('real.cu').read_text().replace('NC=11','NC=10')
r=r[:r.index('__global__ void measure')]
r=r.replace('double width,bool upper){','double width,bool upper,double ca,double sa){')
r=r.replace('q[i]=f+env*co[z];','double c=ca*co[z]-sa*si[z],s=sa*co[z]+ca*si[z];\n  q[i]=f+env*c;')
r=r.replace('env*(re*co[z]-im*si[z]);','env*(re*c-im*s);')
r+=Path('tag.inc').read_text()
r+=base[base.index(' __shared__ double tmp'):base.index('int main()')]
r+=Path('full-main.inc').read_text()
Path('model.cu').write_text(r)
