from os import environ, listdir, _exit
from gc import disable

disable()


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
        # Large: reversible map m->TAB, s->space, :->+, LF->comma, delete
        # "{} quotes, split on commas. The ms token becomes TAB+space+
        # '+'+digits, which int() accepts directly (no slice); service/
        # status byte 1 stays e/t. Names are unmapped at output (TAB/
        # space/+ never occur in a legal name). Count ok (the minority)
        # in the list head, cache last service, 64KiB chunks. After the
        # first chunk, dominant-service canonical records take an exact
        # double-token fast path.
        tab = bytes.maketrans(b'ms:\n', b'\t +,')
        untab = bytes.maketrans(b'\t +', b'ms:')
        pos = 0
        n = len(data)
        last = None
        llst = None
        dom = None
        dlst = None
        dapp = None
        while pos < n:
            end = pos + 65536
            if end < n:
                end = data.rfind(b'\n', pos, end) + 1
                if end <= pos:
                    end = n
            else:
                end = n
            toks = data[pos:end].translate(tab, b'"{}').split(b',')
            pos = end
            it = iter(toks)
            for a, b, c in zip(it, it, it):
                if a == dom:
                    if b == b' tatu +err':
                        dapp(int(c))
                        continue
                    if b == b' tatu +ok':
                        dapp(int(c))
                        dlst[0] -= 1
                        continue
                # Swap-normalize the three fields to service/status/ms.
                if a[1] != 101:
                    if b[1] == 101:
                        a, b = b, a
                    else:
                        a, c = c, a
                if b[1] != 116:
                    b, c = c, b
                ok = b[7] == 111
                ms = int(c)
                if a == last:
                    lst = llst
                else:
                    try:
                        lst = d[a]
                    except KeyError:
                        lst = d[a] = [0]
                    last = a
                    llst = lst
                lst.append(ms)
                if ok:
                    lst[0] -= 1
            if dom is None:
                dom = max(d, key=lambda s: len(d[s]))
                dlst = d[dom]
                dapp = dlst.append
        for svc, lst in d.items():
            okc = -lst[0]
            total = len(lst) - 1
            ap(b'%s,%d,%d,%d,%d' % (svc[8:].translate(untab), total,
                                     total - okc, sum(lst) + okc,
                                     max(lst)))
    else:
        # Small: map ,{} to spaces, keep quotes. Tokens are
        # "service":"NAME" / "status":"ok|err" / "ms":N; byte 2 is e/t/s.
        toks = data.translate(bytes.maketrans(b',{}', b'   ')).split()
        it = iter(toks)
        for a, b, c in zip(it, it, it):
            # Swap-normalize the three fields to service/status/ms.
            if a[2] != 101:
                if b[2] == 101:
                    a, b = b, a
                else:
                    a, c = c, a
            if b[2] != 116:
                b, c = c, b
            e = b[10] == 101
            ms = int(c[5:])
            try:
                lst = d[a]
            except KeyError:
                d[a] = [-e, ms]
            else:
                lst.append(ms)
                if e:
                    lst[0] -= 1
        for svc, lst in d.items():
            if len(lst) == 2:
                ap(b'%s,1,%d,%d,%d' % (svc[11:-1], -lst[0], lst[1], lst[1]))
            else:
                err = -lst[0]
                ap(b'%s,%d,%d,%d,%d' % (svc[11:-1], len(lst) - 1, err,
                                         sum(lst) + err, max(lst)))
    # Format-then-sort: the comma after the name (44) is below every
    # legal name character (min '-'), so row order equals name order.
    out.sort()
    stem = name.rsplit('.', 1)[0] if '.' in name else name
    with open(outdir + '/' + stem + '.out', 'wb') as f:
        f.write(b'\n'.join(out) + b'\n')
    _exit(0)


main()
