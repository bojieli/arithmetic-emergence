from pathlib import Path
s=Path('run.py').read_text()
s=s.replace("if name=='phase':\n # time reverse only\n f[1]*=-1", """if name=='loaded':
 _,A=profile(tag)
 B=A.reshape(2,125,-1).mean(1)
 assert np.max(abs(B[1]))<1e-10
 b=B[0,np.minimum(np.rint(r/.02).astype(int),20000)]
 b[r>400]=B[0,-1]*400/r[r>400]
 # taper only outside the core's past domain for T≤1600
 a=np.clip((1820-r)/120,0,1)
 f[0]+=b*a**3*(10+a*(-15+6*a))
""")
s=s.replace("['./solve'","[('./later' if name=='later' else './solve')").replace('r[:int(200/h)]','r').replace('F[:,:int(200/h)]','F')
Path('control.py').write_text(s)
Path('later.cpp').write_text(Path('solve.cpp').read_text().replace('t-225','t-525'))
