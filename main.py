from glob import*;from bisect import*
p=glob('/input/*')[0];a=map(int,open(p).read().split());o='';n=next
for _ in range(n(a)):
 d=[]
 for _ in range(n(a)):x=n(a);k=bisect(d,x-1);d[k:k+1]=x,
 o+=f'{len(d)}\n'
open(p.replace('in','out'),'w').write(o)