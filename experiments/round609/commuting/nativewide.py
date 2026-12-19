from pathlib import Path
s=Path("nativefit.py").read_text().replace("Path('.').glob('nat_*.npz')","Path('.').glob('nat_pureypure*.npz')").replace(".00036,j",".002,j").replace("'fit_'","'wide_'")
exec(s)
