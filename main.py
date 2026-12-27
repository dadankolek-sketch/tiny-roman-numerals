import os
D={}
for i in range(1,4000):
 n=i;s=''
 for v,r in zip((1000,900,500,400,100,90,50,40,10,9,5,4,1),'M CM D CD C XC L XL X IX V IV I'.split()):s+=r*(n//v);n%=v
 D[str(i)]=s;D[s]=str(i)
e=os.getenv
a,b=[e('MAKEFUN_%s_DIR'%k)or'/'+k.lower()for k in('INPUT','OUTPUT')]
f=os.listdir(a)[0]
open(b+'/'+f[:-2]+'out','w').write('\n'.join(D.get(str(int(x))if x.isdigit()and x[0]>'0'else x,'INVALID')for x in map(str.strip,open(a+'/'+f).read().split('\n'))if x))
