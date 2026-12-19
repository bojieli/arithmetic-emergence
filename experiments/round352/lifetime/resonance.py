from pathlib import Path
s=Path('mode.py').read_text().split(' for N in (1,')[0]
exec(s+"""
 prepare(tmp,1.084)
 for h,N in [(.25,1.082602301510324),(.0625,1.083134184790334)]:
  for j in range(48,77):
   row=solve(N,480,h,j/1000)
   print(j,*row)
""")
