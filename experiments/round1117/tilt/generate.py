from pathlib import Path
p=Path('../../round1115/cauchy')
header,launch=(p/'cuda-init.txt').read_text().split('// In main replace the existing init<<<...>>> statement (preserve later code):')
base=Path('../../round1114/transfer/transfer.cu').read_text()
base=base[:base.index('__global__ void init')]+'#include "tilt.h"\n'+header+base[base.index('template<bool FREE'):]
base=base.replace('init<<<blocks,256>>>(x,u,g,pad);',launch).replace('int L=6000,U=6000;','int L=pad,U=pad;')
Path('tilt.cu').write_text(base)
