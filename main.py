from os import environ,listdir,_exit
from os.path import getsize
from gc import disable
disable()
D=__file__[:-7]
def C(n):
 g={};exec(open(D+n+'.py','rb').read(),g);return g['run']
i=environ.get('MAKEFUN_INPUT_DIR','/input');o=environ.get('MAKEFUN_OUTPUT_DIR','/output')
nm=listdir(i)[0];p=i+'/'+nm;r=None;z=getsize(p)
if z>2<<20:
 with open(p,'rb')as f:r=C('bigmod')(f)
else:
 d=open(p,'rb').read()
 if z<1<<14:r=C('tinymod')(d)
 else:exec('''
h=d[:4096];c=h.rfind(b'\\n')
sv=[q[:q.find(b'"')]for q in d[:c].split(b'"service":"')[1:]]if c>0 else[]
u=len(set(sv))
if len(sv)>15 and u in(1,len(sv)):r=C('onemod'if u<2 else'uniqmod')(d,sv[0])
elif c>0:
 s=h[:c+1]
 if s.count(b'{"service":"')==s.count(b'\\n')==s.count(b'","status":"'):r=C('canonmod')(d)
if r is None:r=C('genmod')(d)
''')
out=r[0];out.sort();out.append(b'')
open(o+'/'+nm[:-3]+'.out','wb').write(b'\n'.join(out))
_exit(0)
