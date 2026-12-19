from pathlib import Path
s=Path('micro.cpp').read_text()
s=s.replace('''// The grating is exactly periodic in x,y with period five.
// The ±4 transverse charged shifts coincide with ∓1, and ±5 are identity.
// In W all displacements and weights are retained.''','// Unfolded ±1, ±4, ±5 stencil on the exact five-site transverse periods.')
s=s.replace(',.1,-.1};',',.1,-.1,.1,-.1};')
s=s.replace('for(int j=0;j<5;j++)q[0]', '''if(mode>=8)profile=w?(w%2?-1:1)*cos(.173*w*w+.47*w):1.;
   for(int j=0;j<5;j++)q[0]''')
l=s.index('    for(int h=0;h<10;h++){')
r=s.index('      T da=',l) if '      T da=' in s[l:] else s.index('     T da=',l)
s=s[:l]+'''    for(int axis=0;axis<3;axis++)for(int step:{1,-1,4,-4,5,-5}){
     int stride=axis==0?1:axis==1?5:25,width=axis==2?W:5;
     int u0=i/stride%width;
     int l=i+((u0+width+step)%width-u0)*stride;
     T m=abs(step)==1?K:abs(step)==5?H:0;
     T v=abs(step)==1?T(.8)*K:abs(step)==4?T(.2)*K:0;
'''+s[r:]
s=s.replace('int k=(h==2||h==3)?rot[f[i%5]][j][h-2]:j;','int k=(j+(axis==1?step*f[i%5]:0)+25)%5;')
s=s.replace('for(int d:{1,2,4,8,16,32})','for(int d:{1,8,32})').replace('for(int m=0;m<8;m++)','for(int m:{6,7,8,9})').replace('study<double>();study<float>();','study<double>();')
Path('literal.cpp').write_text(s)
