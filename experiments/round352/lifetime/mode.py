from evolve import *
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/mode';sp.run(['c++','-O3','-std=c++17','mode.cpp','-o',exe],check=True)
 def solve(N,R=240,h=.25,w=.032,wall=0):
  row=list(map(float,sp.check_output([exe,*map(str,[N,R,h,w,wall])],cwd=tmp).split()))
  return row
 for N in (1,1.084,1.125):
  prepare(tmp,N)
  for h in (.5,.25,.125,.0625):
   for R in (240,480,960):print(*solve(N,R,h),flush=True)
