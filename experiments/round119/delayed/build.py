from pathlib import Path
base=Path('../../round111/scale/model.cu').read_text()
s=base[:base.index('template<int mode>\n__global__ void step')]
s=s.replace(",R=406","")
s=s.replace('V=M*n*M','V=M*n*n').replace('NB=(V+BS-1)/BS','NB=(V+BS-1)/BS,MB=(151*151*151+BS-1)/BS')
s=s.replace('n*fold(w)', 'n*wrap(w)').replace('M*n*(fold(w','M*n*(wrap(w')
s=s.replace('double cell[5];','double cell[5],probe[5],co[5],si[5];')
s=s.replace('double*phi,double*old,','').replace(' phi[k]=old[k]=0.;','')
s+=Path('delay.inc').read_text()
s+=base[base.index(' __shared__ double tmp[NC]'):base.index('__global__ void observe')].replace('NB','MB')
s+=base[base.index('double* alloc'):base.index('int main()')]
s+=Path('main.inc').read_text()
Path('model.cu').write_text(s)
