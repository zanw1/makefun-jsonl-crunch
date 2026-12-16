def run(d,name):
 r=d;ds=b'{}\\":,servictaumok';ok=False
 if any(48<=ch<=57 for ch in name):
  r=d.replace(b'"service":"'+name+b'"',b'')
  if b'v' in r:return None
  ok=True
 else:ds+=name
 x=r.translate(None,delete=ds)
 try:v=list(map(int,x.split()))
 except ValueError:return None
 if v and(ok or d.count(b'"service":"'+name+b'"')==len(v)):
  return [b'%s,%d,%d,%d,%d'%(name,len(v),
   len(d)-len(x)-len(v)*(34+len(name)),sum(v),max(v))],v
 return None
