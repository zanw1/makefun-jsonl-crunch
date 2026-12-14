def run(d, t, chunks):
    rows = {}; nr = 0
    for toks in chunks(d, t):
        nr += len(toks) // 3
        it = iter(toks)
        for a, b, c in zip(it, it, it):
            if a[2] != 101:
                if b[2] == 101: a, b = b, a
                else: a, c = c, a
            if b[2] != 116: b, c = c, b
            m = c[5:]
            rows[a] = a[11:-1] + (b',1,1,' if b[10] == 101
                                   else b',1,0,') + m + b',' + m
        if len(rows) != nr:
            return None
    return list(rows.values()) if len(rows) == nr else None
