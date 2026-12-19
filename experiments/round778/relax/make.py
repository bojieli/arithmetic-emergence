from pathlib import Path
import numpy as np,sys
sys.path.insert(0,'../../round759/zero')
from init import profile,c,data
def prepare():
    ids,d,chi=data('uniform')
    Q,U=profile()
    U-=U.mean((1,2),keepdims=True)
    r=np.arange(801)
    t=np.clip((96-r*c)/16,0,1)
    win=t**3*(10+t*(-15+6*t))
    Z=U.reshape(2,125,-1)[:,:,::50]*r[:401]*win[:401]
    Z=np.pad(Z,((0,0),(0,0),(0,400)))
    with open('../../round657/leak/weak_0.bin','rb') as f:
        graph=np.fromfile(f,'i',625).reshape(125,5)
        w=np.fromfile(f,'d',5)
        W=np.fromfile(f,'d').reshape(2,125,801)
    assert np.array_equal(ids,graph) and np.allclose(w,[.5]+[-.125]*4)
    assert np.max(abs(Z-(W-W.mean(axis=1,keepdims=True))*win))<1e-12
    with open("Z_r657.bin","wb") as f:graph.tofile(f);w.tofile(f);Z.tofile(f)
    for tag,X in [('Z',Z),('W',W)]:
        with open(tag+'.bin','wb') as f:ids.tofile(f);X.tofile(f)
    print('initial Z mean errors',abs(Z.mean(1)).max(1))
    print('initial Z vs W transverse',np.max(abs(Z-(W-W.mean(axis=1,keepdims=True))*win)))
def build():
    s=Path('../../round683/split/split.cpp').read_text()
    i=s.index(' int ids[C]');j=s.index(' const int stride=',i)
    s=s[:i]+''' int ids[C][5];FILE*f=fopen(argv[6],"rb");
 if(!f||fread(ids,sizeof(ids),1,f)!=1||h!=1||N!=800)return 2;
 bool linear=argc>8&&atoi(argv[8]);
''' +s[j:]
    i=s.index('   for(int c=0;c<C;c++){');j=s.index(' const double ih=',i)
    s=s[:i]+''' }
 for(auto field:{a.data(),b.data()})for(int c=0;c<C;c++)if(fread(field+c*stride,8,n,f)!=n)return 2;
 fclose(f);
 double cs[C],sn[C];
 for(int c=0;c<C;c++){
  cs[c]=cos(4*pi*c/5)*(c<25?1.9021130325903068:.5877852522924738);
  sn[c]=sin(4*pi*c/5)*(c<25?1.9021130325903068:.5877852522924738);
 }
''' +s[j:]
    s=s[:s.index(' int every=')]+''' int every=round(1/dt);
''' +s[s.index(' for(int it='):];s=s.replace('it%(it*dt<=1500?every:late)==0','it%every==0')
    s=s.replace('double z[3][4]={},ap[3]={},mu=0;', 'double ap[3]={},mu=0,em=0,re=0,im=0,flux=0,mup=0,mud=0,core[C]={};')
    s=s.replace('x[i]*(2+x[i]*ir[i])','x[i]*(linear?2.:2+x[i]*ir[i])').replace('-.5*(1+u*ir[i])*g','-.5*(linear?1.:1+u*ir[i])*g')
    i=s.index('     if(i==1)mu');j=s.index('    y[i]=',i)
    s=s[:i]+'''     if(i==1){mu+=u/C;core[c]=u;re+=cs[c]*u/C;im+=sn[c]*u/C;}
     if(i<=100)em+=W*e*r*r;
     if(i==150){flux-=W*p*dr;mup+=p/C;mud+=dr/C;}
     for(int l=0;l<3;l++)if(i<=50*(l+1))ap[l]+=W*e;
    }
'''+s[j:]
    i=s.index('   t0=chrono');j=s.index('  a.swap(b)',i)
    s=s[:i]+'''   double row[]={it*dt,re,im,mu,ap[0],ap[1],ap[2],sqrt(em/ap[1]),flux,-4*pi*mup*mud};
   fwrite(row,8,10,stdout);
   fwrite(core,8,C,stdout);
   if(it%int(round(100/dt))==0){
    for(int c=0;c<C;c++)fwrite(&a[c*stride+1],8,100,stderr);
   }
  }
'''+s[j:]
    Path('radial.cpp').write_text(s)
if __name__=='__main__':prepare();build()
