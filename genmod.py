def run(d):
    B = bytes.maketrans; F = b'%s,%d,%d,%d,%d'
    g = {}; out = []; ap = out.append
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
    return out, g
