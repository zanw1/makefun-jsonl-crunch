from _collections import defaultdict
def run(d):
 B=bytes.maketrans;F=b'%s,%d,%d,%d,%d';I=int
 g=defaultdict([0].copy);out=[];ap=out.append
 t=B(b'ms:{}"',b'\t +,\r ');un=B(b'\t +',b'ms:')
 p=0;n=len(d)
 try:
  while p<n:
   e=p+65536
   if e<n:
    e=d.rfind(b'\n',p,e)+1
    if e<=p:e=n
   else:e=n
   toks=d[p:e].translate(t).split(b',');p=e
   it=iter(toks);next(it)
   for a,b,c in zip(it,it,it):
    m=I(c);l=g[a];l.append(m)
    if b[10]==101:l[0]-=1
   del toks,it
 except ValueError:
  return None
 if b'  tatu  + err ' in g or b'  tatu  + ok ' in g:
  return None
 for s,l in g.items():
  e=-l[0]
  ap(F%(s[11:-1].translate(un),len(l)-1,e,sum(l)+e,max(l)))
 return out,g
