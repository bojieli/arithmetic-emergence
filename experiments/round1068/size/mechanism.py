from pathlib import Path
src=Path('pipeline.py').read_text().replace('from predict1068 import predict',"""formula=Path('predict1068.py').read_text().replace("f'{tag}_{width}_{h}_{dt}.txt'", "f'split_{tag}_{width}.dat'")
formula=formula.replace('print(tag,width,R,*vals,file=dest)', '''aa,ss,zz=[mean(integ(f,initial=0))for f in [amp,scalarpart,aligned]]
            print(tag,width,R,a-bound,b,a-u,aa,ss,zz,mean(integ(-p/den0*(-x*g),initial=0)),(bound-a)/b,(u-a)/b,file=dest)''')
exec(formula)""")
exec(src)
