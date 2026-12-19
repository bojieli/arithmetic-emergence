from pathlib import Path
s=Path('run.py').read_text()
pos=s.index("Path('release.cpp')")
s=s[:pos]+"""s=s.replace('  for(int j=0;j<25;j++){\\n   int b=l+j;\\n   double lap','''  double S=0;
  for(int j=0;j<25;j++){
   int b=l+j;
   double l=z[nx[j]]-z[j],m=z[ny[j]]-z[j];
   S+=(l*l+m*m)/(32*25);
   double lap''').replace('  }\\n }};', '''  }
  if(mean==2)vel[i]-=d*(1+bg[i]/r)*S/r;
 }};''').replace('E+=K+J+U;', '''double ds=(bg[i+1]*i-bg[i]*(i+1))/sqrt(i*(i+1.))/h;
  E+=H+I+12.5*(vel[i]*vel[i]+B*ds*ds);''')
assert 'S/r;' in s and 'S+=' in s and 'E+=H+I' in s
"""+s[pos:]
s=s.replace('release.cpp','feedback.cpp').replace("'release'","'feedback'").replace('./release','./feedback').replace("'released'","'feedback'").replace("['vacuum','held','feedback','full']","['feedback']").replace("a['mean'][-1]]","a['mean'][-1],max(abs(a['total']/a['total'][0]-1))]").replace("phi128,phi768'","phi128,phi768,drift'")
exec(s)
