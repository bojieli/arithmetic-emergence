from pathlib import Path
s=Path('../../round513/breath/outgoing.cpp').read_text()
s=s.replace('void force(bool tangent)','void force(bool tangent, bool charge)').replace('force(tangent);','force(tangent,mode=="charged");')
s=s.replace('a[c][i]=lap(u[c])-x*M(g);','a[c][i]=lap(u[c])-x*M(g); d[c][i]+=0;')
idx=s.index('int main')
s=s[:idx].rstrip()[:-1]+'''
 for(int c=0;c<C;c+=5){
   row m={};
   for(int k=0;k<5;k++){
    auto &y=u[c+k];
    for(int i=1;i<N;i++){
      const double L=((i==1?y[i]:-y[i-2])+16*(y[i-1]+y[i+1])-30*y[i]-y[i+2])/(6*h*h);
      m[i]+=L*.2;
      if(charge)b[c+k][i]+=L;
    }
   }
   for(int k=0;k<5;k++)for(int i=1;i<N;i++)b[c+k][i]+=(charge?-1:1)*m[i];
 }
}
''' +s[idx:]
s=s[:s.index('   int k=round(4*r);')]+' }\n'+s[s.index(' for(int s=0;'):]
s=s.replace(' d[c][i]+=0;','')
Path('speed.cpp').write_text(s)
