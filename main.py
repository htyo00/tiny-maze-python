from glob import*
f=glob('/input/*')[0]
L=open(f).read().splitlines()
o='';i=1
while i<len(L):
 R,C=map(int,L[i].split())
 g='#'.join(L[i+1:i-~R])+'#'*-~C
 i-=~R
 q=v={g.find('S')};e=g.find('E')
 for d in range(R*C):
  if e in v:break
  q={y for x in q for y in(x-1,x+1,x+~C,x-~C)if g[y]!='#'}-v
  v|=q
 else:d=-1
 o+=f"{d}\n"
open('/output/'+f[7:-3]+'.out','w').write(o)
