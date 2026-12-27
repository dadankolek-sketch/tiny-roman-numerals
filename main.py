import glob;d={}
for n in range(1,4000):p='I'*n;[p:=p.replace(a*10,c).replace(a*9,a+c).replace(a*5,b).replace(a*4,a+b)for a,b,c in('IVX','XLC','CDM')];d[p]=j=str(n);d[j]=p
rows,=glob.glob('/input/*')
open(rows.replace('in','out'),'w').write('\n'.join(d.get(x,'INVALID')for line in open(rows)if(x:=line.strip())))