def run(d):
    B = bytes.maketrans; F = b'%s,%d,%d,%d,%d'
    g = {}; out = []; ap = out.append
    t = B(b'ms:{}"', b'\t +,\r '); u = B(b'\t +', b'ms:')
    dom = None; da = None; de = []; dc = 0; ds = 0; dm = 0
    p = 0; n = len(d)
    while p < n:
        e = p + 65536
        if e < n:
            e = d.rfind(b'\n', p, e) + 1
            if e <= p: e = n
        else: e = n
        toks = d[p:e].translate(t).split(b','); p = e
        it = iter(toks); next(it)
        for a, b, c in zip(it, it, it):
            if a == dom:
                if b == b'  tatu  + err ': de.append(int(c)); continue
                if b == b'  tatu  + ok ': da(int(c)); continue
            if a[2] != 101:
                if b[2] == 101: a, b = b, a
                else:
                    a, c = c, a
                    a = a[:-2] if a[-1] == 10 else a[:-1]
            if b == b'  tatu  + ok ':
                m = int(c)
                try: g[a].append(m)
                except KeyError: g[a] = [0, m]
                continue
            if b[2] != 116: b, c = c, b
            er = b[10] == 101; m = int(c)
            if er and a == dom:
                de.append(m); continue
            try: l = g[a]
            except KeyError: g[a] = [-er, m]
            else:
                l.append(m)
                if er: l[0] -= 1
        del toks, it
        if de:
            dc += len(de); ds += sum(de)
            if dm != 1000000:
                x = max(de)
                if x > dm: dm = x
            de.clear()
        if dom is None:
            dom = max(g, key=lambda s: len(g[s])); da = g[dom].append
    for s, l in g.items():
        e = -l[0]; tt = len(l) - 1; sm = sum(l) + e; mx = max(l)
        if s == dom and dc:
            e += dc; tt += dc; sm += ds
            if dm > mx: mx = dm
        ap(F % (s[11:-1].translate(u), tt, e, sm, mx))
    return out, (g, de)
