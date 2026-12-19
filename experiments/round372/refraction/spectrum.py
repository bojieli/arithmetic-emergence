from pathlib import Path
src=Path("measure.py").read_text().split("if __name__")[0].replace("k=.12","k=k0").replace("N,eps,dt,d=args","N,eps,dt,d,k0=args").replace("return (*args,r,*vals,e,g)","return k,r,mz/(gz+mz),r/(mz/(gz+mz))")
exec(src)
with ProcessPoolExecutor(6) as pool:
 for z in pool.map(test,[(8192,.001,.5,'C',k) for k in [.06,.08,.10,.12,.15,.18]]):print(*z)
