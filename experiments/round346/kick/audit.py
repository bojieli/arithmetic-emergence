from main import cases,execute
cases2={f'audit{x}':cases[f'd8-a{x}'] for x in [0,90]}
cases2['small']=(4,0,4,.65,160,0,.8,10,20,22,1)
if __name__=='__main__':execute(cases2,prefix='auditshape')
