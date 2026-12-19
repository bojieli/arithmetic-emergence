from pathlib import Path
base=Path('base.cu').read_text()
s=base[:base.index('__global__ void emit')].replace('NC=7','NC=11')
s+=Path('expand.inc').read_text()
s+=base[base.index('__device__ double warpSum'):base.index('__global__ void measure')]
s+=Path('measure.inc').read_text()
s+=base[base.index(' __shared__ double tmp'):base.index('int main()')]
s+=Path('main.inc').read_text()
Path('predict.cu').write_text(s)
