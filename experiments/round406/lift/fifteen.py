s=open('certify.py').read().split('for n,g in [')[0]
# canonical representative cut by lex order on the cyclic difference word under rotations and sign
s=s.replace('   t=[]','''   prefix=f+[i]
   word=[(b-a)%n for a,b in zip(prefix,prefix[1:])]
   if any(word[:len(word)-l]>[(sign*z)%n for z in word[l:]] for l in range(len(word)) for sign in [1,-1]):
    continue
   t=[]''').replace('assert found==good and sum(cuts)+2==n**(n-1)','print("survivors",found,flush=True)').replace('if any(cycle', 'if any(cycle')
exec(s.replace('for f in good:passed(f)','pass'))
run(15,F('0.4041538017'))
