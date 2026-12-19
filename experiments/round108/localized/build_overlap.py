from pathlib import Path
p=Path('force.cu').read_text().split('__global__ void accumulate_field')[0]
Path('overlap.cu').write_text(p+Path('overlap.inc').read_text())
