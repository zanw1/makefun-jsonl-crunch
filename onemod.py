def run(d, name):
    r = d; ds = b'{}":,servictaumok'
    if any(48 <= ch <= 57 for ch in name):
        r = d.replace(b'"service":"' + name + b'"', b'')
        if b'v' in r: return None
    else:
        ds += name
    try:
        v = list(map(int, r.translate(None, delete=ds).split()))
    except ValueError:
        return None
    if v and len(v) == d.count(b'{') \
            and d.count(b'"service":"' + name + b'"') == len(v):
        return b'%s,%d,%d,%d,%d' % (name, len(v),
                                     d.count(b'"status":"err"'),
                                     sum(v), max(v))
    return None
