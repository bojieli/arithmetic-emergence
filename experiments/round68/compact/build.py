from pathlib import Path
s=Path('../../round65/rings/wave.cu').read_text()
s=s[:s.index('__device__ inline int ring')]+Path('planner.cu').read_text()+s[s.index('__global__ void makemap'):]
s=s.replace(' Cache cache;', ' auto planner=prepare(table); Cache cache;').replace(' CK(cudaFree(dz));',' CK(cudaFree(planner)); CK(cudaFree(dz));')
Path('wave.cu').write_text(s)
