from pathlib import Path
s=Path('../../round124/noether/model.cu').read_text()
s=s.replace('V=M*n*n','V=M*n*(MIRROR?M:n)').replace('__device__ int mirrorY', '__device__ int Wi(int w){return MIRROR?fold(w):wrap(w);}\n__device__ int mirrorY')
for x in ['1','5','r']:
 for sign in ['+','-']:
  s=s.replace('wrap(w'+sign+x+')','Wi(w'+sign+x+')')
s=s.replace('int r=h==0?1:h==1?-1:h==2?5:-5;', 'int hop=BLEND?4:5;int r=h==0?1:h==1?-1:h==2?hop:-hop;')
s=s.replace('double weight=h<2?K:1.;','double weight=BLEND?(h<2?.8*K:.2*K):(h<2?K:1.);')
s=s.replace('src[k]=.2*sum;', '''double ss=bi/sqrt(1-bi*bi);
 src[k]=.2*sum-(SEXTIC?ss*ss*ss*ss*ss:0.);''')
s=s.replace('edgeSecond(const double*q,','edgeSecond(double gamma,const double*q,')
s=s.replace('edgeSecond<<<NB,BS>>>(q,','edgeSecond<<<NB,BS>>>(gamma,q,')
s=s.replace('sum+=t+db*m;', 'sum+=gamma*(t+db*m);')
s=s.replace('double g=gamma*(src[k]-','double g=(src[k]-')
s=s.replace('src[k]*(x&&x<H?2.:1.)','src[k]*(x&&x<H?2.:1.)*(MIRROR&&k/M/n>0&&k/M/n<H?2.:1.)')
s=s.replace('init<<<NB,BS>>>(q,p,-1,amp,7.5','init<<<NB,BS>>>(q,p,1,amp,24.')
start=s.index('  for(int hop=1;hop<=5;hop+=4)')
end=s.index('  d[4]=',start)
s=s[:start]+'''  #pragma unroll
  for(int t=0;t<6;t++){
   int len=t<2?1:t<4?4:5;
   if(!BLEND&&len==4)continue;
   int hop=t%2?-len:len;
   int jj=Wi(w+hop),j=k+M*n*(jj-w);
   double br,bi;
   harmonic(q,j,br,bi);
   double neutral=len==1?K:len==4?0.:1.;
   double bond=BLEND?(len==1?.8*K:len==4?.2*K:0.):neutral;
   double flux=.5*(neutral-gamma*bond*(b[k]+b[j]))*(ar*bi-ai*br);
   d[2]+=flux*.2*(cent(wrap(jj-center))-pos);
   d[3]+=flux*.2*hop;
  }
'''+s[end:]
s=s.replace('d[c]*=(x>0&&x<H?2:1);','d[c]*=(x>0&&x<H?2:1)*(MIRROR&&(w==0||w==H)?.5:1.);')
Path('model.cu').write_text(s)
