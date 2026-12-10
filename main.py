import bisect,glob
d=[*open(f:=glob.glob('/input/*')[0])]
p=open('/output'+f[6:-2]+'out','w')
for s in d[2::2]:
 t=[]
 for x in map(int,s.split()):i=bisect.bisect(t,x-1);t[i:i+1]=x,
 print(len(t),file=p)