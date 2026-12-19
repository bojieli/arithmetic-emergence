from pathlib import Path
s=Path('../../round70/robustrings/wave.cu').read_text()
t=s[:s.index('__constant__ int routeDigit')].replace('K,g,F;','K,g,F,eps;').replace('.004*tag','m.eps*tag')
t+=Path('pilot.cu').read_text()
t+=s[s.index('int main(){'):s.index(' int table[2500]')]
t+="""
 int key;double rate,speed,eps,dt,lambda;
 while(cin>>key>>rate>>speed>>eps>>dt>>lambda){
   for(auto&v:g)cin>>v.x>>v.y;
   CK(cudaMemcpyToSymbol(cell,g,sizeof(g)));
   test(key,rate,speed,eps,dt,lambda,dz);
 }
 CK(cudaFree(dz));
}
"""
t=t.replace('m.v*m.h*k/m.c2','m.v*(m.h*k)/m.c2')
Path('wave.cu').write_text(t)
