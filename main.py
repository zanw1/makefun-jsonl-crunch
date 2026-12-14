from os import environ, listdir

TAB = bytes.maketrans(b',', b' ')

def main():
    indir = environ.get('MAKEFUN_INPUT_DIR', '/input')
    outdir = environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = listdir(indir)[0]
    with open(indir + '/' + name, 'rb') as f:
        data = f.read()
    # Tokens after translate+split: service:NAME / status:ok|err / ms:N,
    # three per record in any order; second byte identifies the field
    # (s[e]rvice, s[t]atus, m[s]). Service token kept whole as dict key
    # (common prefix preserves sort order, stripped at output).
    # Per service: list whose head is the negated err count, then ms values.
    d = {}
    pos = 0
    n = len(data)
    while pos < n:
        end = pos + 262144
        if end < n:
            end = data.rfind(b'\n', pos, end) + 1
            if end <= pos:
                end = n
        else:
            end = n
        toks = data[pos:end].translate(TAB, b'"{}').split()
        pos = end
        it = iter(toks)
        for a, b, c in zip(it, it, it):
            if a[1] == 101 and b[1] == 116:
                svc = a; e = b[7] == 101; ms = int(c[3:])
            else:
                for t in (a, b, c):
                    k = t[1]
                    if k == 101:
                        svc = t
                    elif k == 116:
                        e = t[7] == 101
                    else:
                        ms = int(t[3:])
            try:
                lst = d[svc]
            except KeyError:
                lst = d[svc] = [0]
            lst.append(ms)
            if e:
                lst[0] -= 1
    out = []
    for svc in sorted(d):
        lst = d[svc]
        err = -lst[0]
        out.append(b'%s,%d,%d,%d,%d' % (svc[8:], len(lst) - 1, err,
                                         sum(lst) + err, max(lst)))
    stem = name.rsplit('.', 1)[0] if '.' in name else name
    with open(outdir + '/' + stem + '.out', 'wb') as f:
        f.write(b'\n'.join(out) + b'\n')

main()
