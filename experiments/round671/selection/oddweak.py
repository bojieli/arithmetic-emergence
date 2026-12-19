from pathlib import Path
s=Path('universal.py').read_text().replace('B[:,p>0]','B[:,p<0]')
exec(s)
assert np.linalg.norm(chi)<1e-12
for w in [.414,.415,.4154]:
 d=m-w
 ref=.01490906509730235 if w==.414 else .014081018400448514 if w==.415 else .01377224386372325
 omega=ref+(-(eig+23.78439255)*np.sum(F**2*q**2)/(2*b*m*m))*d**2
 print(w,'Ω',omega,'ratio',(omega+b-2*w)/d)
