from pathlib import Path
s=Path('dynamic.cpp').read_text().replace('70','70')
s=s.replace('for(int i=1;i<n;i++){','''double ext=atof(argv[7]),s=atof(argv[8]);
 auto f=[&](double x){return ext*.5*erfc((2200-x)/(s*sqrt(2.)));};
 auto F=[&](double x){double t=(x-2200)/s;return (x-2200)*f(x)+ext*s*exp(-.5*t*t)/sqrt(2*M_PI);};
 for(int i=1;i<n;i++){''',1).replace('D[i]=1/x;','D[i]=1/x;a[i]=.5*(F(x)-F(-x));b[i]=.5*(f(x)-f(-x));').replace('8000*K','8010*K')
Path('extend.cpp').write_text(s)
