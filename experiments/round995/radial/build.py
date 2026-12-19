from pathlib import Path
s=Path('../../round988/stress/stress.cpp').read_text()
s=s.replace('int wt[N];','int wt[N];\n'+Path('sums.cpp').read_text())
s=s.replace('if(obs)fwrite(data.data(),8,data.size(),stdout);','if(obs)measure(data,n*dt);')
Path('solve.cpp').write_text(s)
