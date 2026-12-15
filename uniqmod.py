def run(d):
    t = bytes.maketrans(b',{}', b'   ')
    rows = {}; nr = 0; p = 0; n = len(d)
    while p < n:
        e = p + 65536
        if e < n:
            e = d.rfind(b'\n', p, e) + 1
            if e <= p: e = n
        else: e = n
        toks = d[p:e].translate(t).split(); p = e
        nr += len(toks) // 3
        it = iter(toks)
        for a, b, c in zip(it, it, it):
            if a[2] != 101:
                if b[2] == 101: a, b = b, a
                else: a, c = c, a
            if b[2] != 116: b, c = c, b
            m = c[5:]
            rows[a] = b''.join((a[11:-1],
                                b',1,1,' if b[10] == 101 else b',1,0,',
                                m, b',', m))
        del toks, it
        if len(rows) != nr:
            return None
    return (list(rows.values()), rows) if len(rows) == nr else None
