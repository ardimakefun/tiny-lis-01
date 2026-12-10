import os,bisect
f=os.listdir('/input')[0]
i=map(int,open('/input/'+f).read().split())
for _ in range(next(i)):
 d=[]
 for _ in range(next(i)):x=next(i);d[(j:=bisect.bisect(d,x-1)):j+1]=x,
 print(len(d),file=open('/output/'+f[:-2]+'out','a'))