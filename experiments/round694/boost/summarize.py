from score import *
for kind in ['sel','rnd']:
    for prefix,h,dt in [('',1,'.03125'),('late_',1,'.0625')]:
        f=Path(f'{prefix}{kind}_{h}_{dt}.txt')
        if not f.exists() or f.stat().st_size<2048:continue
        q=np.array(list(score(f)))
        print(f,'max ppm raw, fourth correction residual, velocity Richardson uncertainty, untilted, 24 vs12, 24 vs12, half-grid, even, v02, v04')
        print(*np.max(abs(q[:,8:]),axis=0).round(5))
        for r in q[q[:,1]==120]:print(*r[:12].round(6))
print('windowed 30k–40k at h2')
for line in open('window.log'):
 tok=line.split()
 if tok[1]=='2' and tok[4]=='30000':print(*tok[:4],*np.round(np.array(tok[6:],float),6))
