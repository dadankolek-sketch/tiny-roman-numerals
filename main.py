import os
D={}
for i in range(1,4000):
 n=i;s=''
 for a,b,c in'IVX','XLC','CDM','M  ':s=('',a,a*2,a*3,a+b,b,b+a,b+a*2,b+a*3,a+c)[n%10]+s;n//=10
 D[s]=k=str(i);D[k]=s
f,=os.listdir('/input')
open(f'/output/{f[:-2]}out','w').write('\n'.join(D.get(y,'INVALID')for x in open('/input/'+f)if(y:=x.strip())))
