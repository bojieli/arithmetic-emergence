from pathlib import Path
print(Path('base.cu').read_text().split('void observe(')[0])
print(Path('kernels.frag').read_text().split('__global__ void collect')[0])
print(Path('finite.frag').read_text())
