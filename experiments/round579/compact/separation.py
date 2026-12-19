from identify import *
def calculate():
 M={D:model(path) for D,path in paths.items()}
 rows=[]
 for mode in modes():
    for D,H in itertools.combinations(M,2):
        b,x=affine(M[D]);a,y=affine(M[H])
        X=representation(x,mode).reshape(-1,8);Y=representation(y,mode).reshape(-1,8)
        A=np.column_stack([X,-Y]);v=representation(a-b,mode).ravel()
        sol=np.linalg.lstsq(A,v,rcond=None)[0]
        sep=np.linalg.norm(A@sol-v)/np.sqrt(len(v))
        rows.append([mode,D,H,len(v),np.linalg.matrix_rank(A),sep,sep/2])
 return rows
if __name__=='__main__':
 rows=calculate()
 with open('separations.csv','w') as f:
    c=csv.writer(f);c.writerow('mode D H count rank separation half'.split());c.writerows(rows)
 for m in modes():print(m,min(row[-1] for row in rows if row[0]==m))
