from pathlib import Path
s=Path('parent.cu').read_text()
s=s.replace('M=n/2+1','M=n').replace('readlen=240*d,nrec=3*2*27','readlen=300,nrec=49')
s=s.replace(' if(x>n/2){x=n-x;y=-y;}','')
s=s.replace('double re,double im){','double re,double im,double shift){')
s=s.replace('int x=i%M,y=center(i/M%n),w=center(i/M/n);','int x=center(i%M),y=center(i/M%n),w=center(i/M/n);')
s=s.replace('wave[x%5]*envelope(sqrt(double(x*x+y*y+w*w))/(60*d))','wave[wrap(x)%5]*envelope(sqrt(.04*(x*x+w*w)+(.2*y-shift)*(.2*y-shift))/12.)')
s=s.replace('int mode,int sign){','int mode,int sign,int dist){').replace('w+100*d','w+dist*5/2')
s=s.replace('p[i]+=z;','p[i]+=z;').replace('precursor','precursor').replace(' if(mode==1){a[i]+=z;', ' z*=sin(2*M_PI*center(i/M%n)/n);\n if(mode==1){a[i]+=z;')
s=s.replace('void readout(const double*a,double*out){','void readout(const double*a,double*out,int dist){')
a=s.index(' int j=blockIdx.x,w=')
b=s.index(' double z=0;',a)
s=s[:a]+''' int j=blockIdx.x,w=dist*5/2,b=(j-24)*5;
''' +s[b:]
s=s.replace('point(x*d+(axis?0:b),y*d+(axis?b:0),w)','point(x,y+b,w)')
s=s.replace(' size_t avail,total;', ' int dist;double shift;if(scanf("%d%lf",&dist,&shift)!=2)return 1;\n size_t avail,total;')
s=s.replace('u,v,re,im);','u,v,re,im,shift);').replace('u,v,mode,sign);','u,v,mode,sign,dist);').replace('a,out+t*nrec);','a,out+t*nrec,dist);')
Path('model.cu').write_text(s)
