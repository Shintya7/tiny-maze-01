from glob import*
f=glob('/input/*')[0];l=open(f).readlines();o='';i=1
for _ in[0]*int(l[0]):
 r,c=map(int,l[i].split());i+=1;g=''.join(l[i:i+r]);i+=r;w=c+1;s=g.index('S');d={s:0};q=[s]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if 0<=y<len(g)and y not in d and g[y]in'.E':d[y]=d[x]+1;q+=y,
 o+=str(d.get(g.index('E'),-1))+'\n'
open('/output/'+f[7:-3]+'.out','w').write(o)
