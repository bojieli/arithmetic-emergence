exec(open('solve.py').read().split('for amp in [')[0].replace("if tol<1.e-7:","if False:"))
for amp in [.65,.8,.9,1.,1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2.0]:
 try:solve(300,2e-8,amp)
 except AssertionError:print('failed',amp)
