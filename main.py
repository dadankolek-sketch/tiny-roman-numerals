import glob;d={}
for n in range(1,4000):
 p='I'*n
 for a,b,c in'IVX','XLC','CDM','M  ':p=p.replace(a*5,b).replace(b+b,c).replace(b+a*4,a+c).replace(a*4,a+b)
 d[p]=j=str(n);d[j]=p
rows,=glob.glob('/input/*')
open('/output/'+rows[7:-2]+'out','w').write('\n'.join(d.get(line.strip(),'INVALID')for line in open(rows)if line.strip()))