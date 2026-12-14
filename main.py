import glob,bisect
p,=glob.glob('/input/*');f=open('/out'+p[3:-2]+'out','w')
for s in[*open(p)][2::2]:
 d=[]
 for x in map(int,s.split()):k=bisect.bisect(d,x);d[k:k+1]=x+1,
 print(len(d),file=f)
