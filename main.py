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
        # space/+ never occur in a legal name). After the first 64KiB
        # chunk, dominant-service canonical records take an exact
        # double-token fast path: errors append to a separate list (no
        # counter mutation), successes to the dominant list. Residual
        # records count errors in the list head (the residual population
        # is mostly ok, so the conditional rarely fires).
        tab = bytes.maketrans(b'ms:\n', b'\t +,')
        untab = bytes.maketrans(b'\t +', b'ms:')
        pos = 0
        n = len(data)
        dom = None
        dlst = None
        dapp = None
        derr = []
        deapp = derr.append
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
                        deapp(int(c))
                        continue
                    if b == b' tatu +ok':
                        dapp(int(c))
                        continue
                # Swap-normalize the three fields to service/status/ms.
                if a[1] != 101:
                    if b[1] == 101:
                        a, b = b, a
                    else:
                        a, c = c, a
                if b[1] != 116:
                    b, c = c, b
                e = b[7] == 101
                ms = int(c)
                try:
                    lst = d[a]
                except KeyError:
                    d[a] = [-e, ms]
                else:
                    lst.append(ms)
                    if e:
                        lst[0] -= 1
            if dom is None:
                dom = max(d, key=lambda s: len(d[s]))
                dlst = d[dom]
                dapp = dlst.append
        for svc, lst in d.items():
            err = -lst[0]
            total = len(lst) - 1
            s = sum(lst) + err
            mx = max(lst)
            if svc == dom and derr:
                err += len(derr)
                total += len(derr)
                s += sum(derr)
                dm = max(derr)
                if dm > mx:
                    mx = dm
            ap(b'%s,%d,%d,%d,%d' % (svc[8:].translate(untab), total,
                                     err, s, mx))
    else:
        # Small: sample the first 8KiB of service tokens to pick a shape
        # path. Single-service and all-unique inputs get C-level
        # reductions; both verify themselves on the whole file and fall
        # back to the general chunked parser when the sample misled.
        tab = bytes.maketrans(b',{}', b'   ')
        head = data[:8192]
        cut = head.rfind(b'\n')
        svcs = []
        if cut > 0:
            it = iter(head[:cut].translate(tab).split())
            for a, b, c in zip(it, it, it):
                if a[2] == 101:
                    svcs.append(a)
                elif b[2] == 101:
                    svcs.append(b)
                else:
                    svcs.append(c)
        done = False
        if svcs and len(set(svcs)) == 1:
            # Remove every exact service field in C. If no 'v' remains,
            # every record had that service (any other service key
            # contains 'v'); remaining 'e' bytes are exactly the err
            # records, and the only digits left are ms values.
            rest = data.replace(svcs[0], b'')
            if b'v' not in rest:
                ints = list(map(int, rest.translate(bytes.maketrans(
                    b'{}":,\nstaukermo', b' ' * 15)).split()))
                ap(b'%s,%d,%d,%d,%d' % (svcs[0][11:-1], len(ints),
                                         rest.count(b'e'), sum(ints),
                                         max(ints)))
                done = True
        elif svcs and len(set(svcs)) == len(svcs):
            # Speculative all-unique: store the finished row per service,
            # reusing the original decimal ms bytes; verify cardinality.
            rows = {}
            nrec = 0
            pos = 0
            n = len(data)
            while pos < n:
                end = pos + 65536
                if end < n:
                    end = data.rfind(b'\n', pos, end) + 1
                    if end <= pos:
                        end = n
                else:
                    end = n
                toks = data[pos:end].translate(tab).split()
                pos = end
                it = iter(toks)
                for a, b, c in zip(it, it, it):
                    nrec += 1
                    if a[2] != 101:
                        if b[2] == 101:
                            a, b = b, a
                        else:
                            a, c = c, a
                    if b[2] != 116:
                        b, c = c, b
                    msb = c[5:]
                    rows[a] = a[11:-1] + (b',1,1,' if b[10] == 101
                                           else b',1,0,') + msb + b',' + msb
                if len(rows) != nrec:
                    break
            if len(rows) == nrec and pos >= n:
                out = list(rows.values())
                done = True
        if not done:
            # General: map ,{} to spaces, keep quotes, 64KiB chunks.
            # Tokens are "service":"NAME" / "status":"ok|err" / "ms":N;
            # byte 2 is e/t/s. Exact canonical-ok records take a fast
            # branch; the rest swap-normalize to service/status/ms.
            pos = 0
            n = len(data)
            while pos < n:
                end = pos + 65536
                if end < n:
                    end = data.rfind(b'\n', pos, end) + 1
                    if end <= pos:
                        end = n
                else:
                    end = n
                toks = data[pos:end].translate(tab).split()
                pos = end
                it = iter(toks)
                for a, b, c in zip(it, it, it):
                    if a[2] == 101 and b == b'"status":"ok"':
                        ms = int(c[5:])
                        try:
                            d[a].append(ms)
                        except KeyError:
                            d[a] = [0, ms]
                        continue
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
                    ap(b'%s,1,%d,%d,%d' % (svc[11:-1], -lst[0],
                                            lst[1], lst[1]))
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
