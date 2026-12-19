from costs import quartets
def formula(N,k):
 K=N//2
 L=K//k+1
 return 2*L-2-int(K%k==0 or N%k==0)
if __name__=='__main__':
 count=0
 for N in range(5,60,2):
    for k in range(1,N//2+1):
        d,q=quartets(N,k)
        assert formula(N,k)==d-2
        count+=1
 print('closed formula vs signed quartet search',count,'agreements')
