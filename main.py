from os import environ, listdir, _exit, path
from gc import disable
disable()

def cold(name):
    import sys; sys.dont_write_bytecode = 1
    sys.path.insert(0, path.dirname(path.abspath(__file__)))
    return __import__(name).run

def main():
    i = environ.get('MAKEFUN_INPUT_DIR', '/input')
    o = environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    nm = listdir(i)[0]
    d = open(i + '/' + nm, 'rb').read()
    g = {}; out = []; ap = out.append; keep = None
    B = bytes.maketrans; F = b'%s,%d,%d,%d,%d'
    if len(d) > 2097152:
        out, keep = cold('bigmod')(d)
    else:
        h = d[:8192]; cut = h.rfind(b'\n'); sv = []
        if cut > 0:
            sv = [p[:p.find(b'"')] for p in h[:cut].split(b'"service":"')[1:]]
        done = False; u = len(set(sv))
        if len(sv) >= 16 and u == 1:
            name = sv[0]
            if name.isalpha():
                ds = b'{}\\":,\nservictaumok' + name
                try:
                    v = list(map(int, d.translate(
                        B(ds, b' ' * len(ds))).split()))
                except ValueError:
                    v = []
                if v and len(v) == d.count(b'\n') + (d[-1:] != b'\n') \
                        and d.count(b'"service":"' + name + b'"') == len(v):
                    ap(F % (name, len(v), d.count(b'"status":"err"'),
                            sum(v), max(v)))
                    done = True
            else:
                r = d.replace(b'"service":"' + name + b'"', b'')
                if b'v' not in r:
                    v = list(map(int, r.translate(
                        B(b'{}\\":,\nstaukermo', b' ' * 16)).split()))
                    ap(F % (name, len(v), r.count(b'e'), sum(v), max(v)))
                    done = True
        elif len(sv) >= 16 and u == len(sv):
            r = cold('uniqmod')(d)
            if r is not None:
                out, keep = r; done = True
        if not done:
            t = B(b'ms:{}"', b'\t +,, '); un = B(b'\t +', b'ms:')
            p = 0; n = len(d)
            while p < n:
                e = p + 65536
                if e < n:
                    e = d.rfind(b'\n', p, e) + 1
                    if e <= p: e = n
                else: e = n
                toks = d[p:e].translate(t).split(b','); p = e
                it = iter(toks); next(it)
                for a, b, c, _x in zip(it, it, it, it):
                    if a[2] != 101:
                        if b[2] == 101: a, b = b, a
                        else: a, c = c, a
                    if b == b'  tatu  + ok ':
                        m = int(c)
                        try: g[a].append(m)
                        except KeyError: g[a] = [0, m]
                        continue
                    if b[2] != 116: b, c = c, b
                    er = b[10] == 101; m = int(c)
                    try: l = g[a]
                    except KeyError: g[a] = [-er, m]
                    else:
                        l.append(m)
                        if er: l[0] -= 1
                del toks, it
            for s, l in g.items():
                e = -l[0]
                ap(F % (s[11:-1].translate(un), len(l) - 1, e,
                        sum(l) + e, max(l)))
    out.sort(); out.append(b'')
    with open(o + '/' + nm.rsplit('.', 1)[0] + '.out', 'wb') as f:
        f.write(b'\n'.join(out))
    _exit(0)

main()
