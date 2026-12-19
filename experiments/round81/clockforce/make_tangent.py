from pathlib import Path
s=Path('force.cu').read_text()
p=s[:s.index('__global__ void init')]+s[s.index('__device__ double reduce'):s.index('template<bool sample>')]+s[s.index('__global__ void collapse'):s.index('__global__ void observe')]+Path('tangent.inc').read_text()
Path('tangent.cu').write_text(p)
