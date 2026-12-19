s=open('solve.py').read().split('for amp in [')[0]
exec(s)
for a in [1.3,1.4,1.5,1.6,1.7,1.8]:
 solve(300,2e-8,a)
s=open('mesh.py').read().split("for label in ['1.0'")[0]
exec(s)
for label in ['1.3','1.4','1.5','1.6','1.7','1.8']:solve_mesh(label,.25)
