def M(x):
 c=np.cos(x)
 P=[55520,192512,658688,962560,1093120,4587520,7827456,98304,-2703360,21626880,43253760,30277632,7569408]
 return (2*np.sin(x/2)**2)**4*np.polynomial.polynomial.polyval(c,P)/312500
def G(x):
 v=4*np.sin(2.5*x)**2
 return (v/25+v*v/300)/h**2
