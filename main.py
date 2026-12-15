from os import environ, listdir, _exit, path
from gc import disable
disable()
DIR = path.dirname(path.abspath(__file__))

def cold(name):
    g = {}
    exec(open(DIR + '/' + name + '.py', 'rb').read(), g)
    return g['run']

def main():
    i = environ.get('MAKEFUN_INPUT_DIR', '/input')
    o = environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    nm = listdir(i)[0]
    d = open(i + '/' + nm, 'rb').read()
    out = []; keep = None
    if len(d) > 2097152:
        out, keep = cold('bigmod')(d)
    else:
        h = d[:8192]; cut = h.rfind(b'\n'); sv = []
        if cut > 0:
            sv = [p[:p.find(b'"')] for p in h[:cut].split(b'"service":"')[1:]]
        u = len(set(sv))
        if len(sv) >= 16 and u == 1:
            r = cold('onemod')(d, sv[0])
            if r is not None:
                out = [r]
            else:
                out, keep = cold('genmod')(d)
        elif len(sv) >= 16 and u == len(sv):
            r = cold('uniqmod')(d)
            if r is not None:
                out, keep = r
            else:
                out, keep = cold('genmod')(d)
        else:
            out, keep = cold('genmod')(d)
    out.sort(); out.append(b'')
    with open(o + '/' + nm.rsplit('.', 1)[0] + '.out', 'wb') as f:
        f.write(b'\n'.join(out))
    _exit(0)

main()
