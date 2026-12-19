from pathlib import Path
s=Path(__file__).with_name('infer.py').read_text()
a=s.index(' origin=f[0]');b=s.index(' T=[[]')
s=s[:a]+' basis={}\n for origin in sorted(Q):\n  if origin in basis:continue\n'+''.join(' '+line.replace('origin=f[0];frame','frame').replace('basis={origin:frame}','basis[origin]=frame') for line in s[a:b].splitlines(True))+s[b:]
exec(s)
