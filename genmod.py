from _collections import defaultdict
def run(d):
 B=bytes.maketrans;F=b'%s,%d,%d,%d,%d';I=int
 g=defaultdict([0].copy)
 t=B(b'ms:{}"',b'\t +,, ');un=B(b'\t +',b'ms:')
 p=0;n=len(d)
 while p<n:
  e=p+65536
  if e<n:
   e=d.rfind(b'\n',p,e)+1
   if e<=p:e=n
  else:e=n
  toks=d[p:e].translate(t).split(b',');p=e
  it=iter(toks);next(it)
  for a,b,c,_x in zip(it,it,it,it):
   if b==b'  tatu  + ok ':
    if a[2]==101:g[a].append(I(c))
    else:g[c].append(I(a))
    continue
   if a[2]!=101:
    if b[2]==101:a,b=b,a
    else:a,c=c,a
   if b[2]!=116:b,c=c,b
   l=g[a];l.append(I(c))
   if b[10]==101:l[0]-=1
  del toks,it
 return [F%(s[11:-1].translate(un),len(l)-1,-l[0],sum(l)-l[0],max(l))for s,l in g.items()],g
