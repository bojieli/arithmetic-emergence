from pathlib import Path
for variant in ['slab','boost8192']:
 Path(f'{variant}_dense.cu').write_text(Path(f'{variant}.cu').read_text().replace('t%(d/5*2)','t%(d/20)'))
Path('dense.in').write_text(''.join(f'{m} {s} {5*s} 40 240 0 .01\n' for s in [4,8,16] for m in [5,25]))
