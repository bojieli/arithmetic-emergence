from pathlib import Path
s=Path('../sum.cpp').read_text().replace('int nk=7','int nk=8').replace('1,2,4,8,16};','1,2,4,8,16,32};')
s=s.replace('vector<double>ray(hi+1);','vector<double>ray(hi+1),density(hi+1);')
s=s.replace('   if(tick-start==it)continue;','''   density[it]-=dt*((s==0||tick-start==it)?.5:1.)*(table[j0][3]*(1-(q0-j0))+table[j0+1][3]*(q0-j0));
   if(tick-start==it)continue;''')
s=s.replace('  auto u=profile(40-c*t);','  printf(" %.17g",density[it]/(2*c*c));\n  auto u=profile(40-c*t);')
Path('ray.cpp').write_text(s)
