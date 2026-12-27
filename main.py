import os
D={}
for i in range(1,4000):
 n=i;s=''
 for a,b,c in('IVX','XLC','CDM','M  '):s=('',a,a*2,a*3,a+b,b,b+a,b+a*2,b+a*3,a+c)[n%10]+s;n//=10
 D[i]=s;D[s]=str(i)
a,b=[os.getenv('MAKEFUN_%s_DIR'%k,'/'+k.lower())for k in('INPUT','OUTPUT')]
f=os.listdir(a)[0]
open(f'{b}/{f[:-2]}out','w').writelines(D.get(y.isdigit()and y[0]>'0'and int(y)or y,'INVALID')+'\n'for x in open(a+'/'+f)if(y:=x.strip()))
