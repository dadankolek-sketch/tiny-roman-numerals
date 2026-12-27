import glob;D={}
for i in range(1,4000):
 s='I'*i
 for a,b,c in'IVX','XLC','CDM','M  ':s=s.replace(a*5,b).replace(b+b,c).replace(b+a*4,a+c).replace(a*4,a+b)
 D[s]=k=str(i);D[k]=s
f,=glob.glob('/input/*')
open(f'/output/{f[7:-2]}out','w').write('\n'.join(D.get(x.strip(),'INVALID')for x in open(f)if x.strip()))