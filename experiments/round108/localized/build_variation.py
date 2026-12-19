from pathlib import Path
p=Path('force.cu').read_text()
q=p[:p.index('__global__ void relax')]+p[p.index('__device__ double reduce'):p.index('template<bool sample>')]+p[p.index('__global__ void collapse'):p.index('// L is the positive')]
Path('variation.cu').write_text(q+Path('variation.inc').read_text())
