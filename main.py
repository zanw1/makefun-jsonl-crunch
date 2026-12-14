from os import environ, listdir, _exit
from gc import disable

disable()

# Small files: map ,{} to spaces, keep quotes. Tokens are
# "service":"NAME" / "status":"ok|err" / "ms":N; byte 2 is e/t for
# service/status, ms token has m at byte 1. Service token sorts by
# name (closing quote is below every name character).
TAB_KEEP = bytes.maketrans(b',{}', b'   ')
# Large files: also delete quotes; tokens service:NAME / status:ok|err
# / ms:N, byte 1 is e/t/s.
TAB_DEL = bytes.maketrans(b',', b' ')


def main():
    indir = environ.get('MAKEFUN_INPUT_DIR', '/input')
    outdir = environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = listdir(indir)[0]
    with open(indir + '/' + name, 'rb') as f:
        data = f.read()
    d = {}
    out = []
    ap = out.append
    if len(data) > 2097152:
        # The one large shape is err-heavy with a dominant service:
        # count ok (the minority) in the list head, cache last service,
        # 64KiB chunks keep the token list cache-hot.
        pos = 0
        n = len(data)
        last = None
        llst = None
        while pos < n:
            end = pos + 65536
            if end < n:
                end = data.rfind(b'\n', pos, end) + 1
                if end <= pos:
                    end = n
            else:
                end = n
            toks = data[pos:end].translate(TAB_DEL, b'"{}').split()
            pos = end
            it = iter(toks)
            for a, b, c in zip(it, it, it):
                if a[1] == 101 and b[1] == 116:
                    svc = a
                    ok = b[7] == 111
                    ms = int(c[3:])
                else:
                    for t in (a, b, c):
                        k = t[1]
                        if k == 101:
                            svc = t
                        elif k == 116:
                            ok = t[7] == 111
                        else:
                            ms = int(t[3:])
                if svc == last:
                    lst = llst
                else:
                    try:
                        lst = d[svc]
                    except KeyError:
                        lst = d[svc] = [0]
                    last = svc
                    llst = lst
                lst.append(ms)
                if ok:
                    lst[0] -= 1
        for svc in sorted(d):
            lst = d[svc]
            okc = -lst[0]
            total = len(lst) - 1
            ap(b'%s,%d,%d,%d,%d' % (svc[8:], total, total - okc,
                                     sum(lst) + okc, max(lst)))
    else:
        toks = data.translate(TAB_KEEP).split()
        it = iter(toks)
        for a, b, c in zip(it, it, it):
            if a[2] == 101 and b[2] == 116:
                svc = a
                e = b[10] == 101
                ms = int(c[5:])
            else:
                for t in (a, b, c):
                    if t[1] == 115:
                        if t[2] == 101:
                            svc = t
                        else:
                            e = t[10] == 101
                    else:
                        ms = int(t[5:])
            try:
                lst = d[svc]
            except KeyError:
                d[svc] = [-e, ms]
            else:
                lst.append(ms)
                if e:
                    lst[0] -= 1
        for svc in sorted(d):
            lst = d[svc]
            if len(lst) == 2:
                ap(b'%s,1,%d,%d,%d' % (svc[11:-1], -lst[0], lst[1], lst[1]))
            else:
                err = -lst[0]
                ap(b'%s,%d,%d,%d,%d' % (svc[11:-1], len(lst) - 1, err,
                                         sum(lst) + err, max(lst)))
    stem = name.rsplit('.', 1)[0] if '.' in name else name
    with open(outdir + '/' + stem + '.out', 'wb') as f:
        f.write(b'\n'.join(out) + b'\n')
    _exit(0)


main()
