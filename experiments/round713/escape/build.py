from pathlib import Path
s=Path('../../round654/formation/run.cu').read_text().split('int main')[0]
s=s.replace('#include <cuda_runtime.h>','''#ifndef CPU
#include <cuda_runtime.h>
#else
#define __constant__
#define __global__
struct D {int x,y;};
D blockIdx,blockDim,threadIdx;
#endif''')
s=s.replace('bool first)','bool first,int onset)').replace('(R-400)','(R-onset)')
Path('run.cu').write_text(s+Path('body.h').read_text())
