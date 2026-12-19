from pathlib import Path
s=Path('../packet.cu').read_text().split('struct Row{')[0]
s=s.replace('struct Config{','struct Config{int probe;double source,bx,bw,sx;')
s=s[:s.index('__global__ void initial')]+s[s.index('// m is the ordinary residual'):]
Path('free.cu').write_text(s+Path('free.inc').read_text())
