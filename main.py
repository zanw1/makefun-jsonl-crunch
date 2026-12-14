from os import environ, listdir, _exit, path
from gc import disable
disable()

def chunks(d, t, sep=None):
    p = 0; n = len(d)
    while p < n:
        e = p + 65536
        if e < n:
            e = d.rfind(b'\n', p, e) + 1
            if e <= p: e = n
        else: e = n
        yield d[p:e].translate(t).split(sep)
        p = e

def main():
    i = environ.get('MAKEFUN_INPUT_DIR', '/input')
    o = environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    nm = listdir(i)[0]
    d = open(i + '/' + nm, 'rb').read()
    g = {}; out = []; ap = out.append
    B = bytes.maketrans; F = b'%s,%d,%d,%d,%d'
    if len(d) > 2097152:
        import sys; sys.dont_write_bytecode = 1
        sys.path.insert(0, path.dirname(path.abspath(__file__)))
        from bigmod import run
        out = run(d, chunks)
    else:
        t = B(b',{}', b'   ')
        h = d[:8192]; cut = h.rfind(b'\n'); sv = []
        if cut > 0:
            it = iter(h[:cut].translate(t).split())
            for a, b, c in zip(it, it, it):
                sv.append(a if a[2] == 101 else b if b[2] == 101 else c)
        done = False; u = len(set(sv))
        if sv and u == 1:
            r = d.replace(sv[0], b'')
            if b'v' not in r:
                v = list(map(int, r.translate(B(
                    b'{}":,\nstaukermo', b' ' * 15)).split()))
                ap(F % (sv[0][11:-1], len(v), r.count(b'e'),
                        sum(v), max(v)))
                done = True
        elif sv and u == len(sv):
            import sys; sys.dont_write_bytecode = 1
            sys.path.insert(0, path.dirname(path.abspath(__file__)))
            from uniqmod import run
            r = run(d, t, chunks)
            if r is not None:
                out = r; done = True
        if not done:
            for toks in chunks(d, t):
                it = iter(toks)
                for a, b, c in zip(it, it, it):
                    if a[2] != 101:
                        if b[2] == 101: a, b = b, a
                        else: a, c = c, a
                    if b == b'"status":"ok"':
                        m = int(c[5:])
                        try: g[a].append(m)
                        except KeyError: g[a] = [0, m]
                        continue
                    if b[2] != 116: b, c = c, b
                    e = b[10] == 101; m = int(c[5:])
                    try: l = g[a]
                    except KeyError: g[a] = [-e, m]
                    else:
                        l.append(m)
                        if e: l[0] -= 1
            for s, l in g.items():
                if len(l) == 2:
                    ap(b'%s,1,%d,%d,%d' % (s[11:-1], -l[0], l[1], l[1]))
                else:
                    e = -l[0]
                    ap(F % (s[11:-1], len(l) - 1, e, sum(l) + e, max(l)))
    out.sort()
    with open(o + '/' + nm.rsplit('.', 1)[0] + '.out', 'wb') as f:
        f.write(b'\n'.join(out) + b'\n')
    _exit(0)

main()
