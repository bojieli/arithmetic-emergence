from pathlib import Path
src=Path('forecast.py').read_text()
src=src.replace('def predict',"""
def grid(m):
 for k in range(m):
  x=cos(pi*(k+.75)/(m+.5))
  for i in range(12):
   a,b=1.,x
   for j in range(2,m+1):a,b=b,((2*j-1)*x*b-(j-1)*a)/j
   derivative=m*(x*b-a)/(x*x-1.)
   x-=b/derivative
  yield .7*(1+x),1/((1-x*x)*derivative**2)
def predict""")
src=src.replace('for j in range(m):\n   radius=1.4*(j+.5)/m','for radius,w in grid(m):').replace('weight=radius*','weight=w*radius*').replace('forecast.json','gauss.json')
exec(src)
