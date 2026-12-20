"""Coverage of the reading, measured from data/words.txt and data/restorations.tsv.

A token of words.txt is a Russian word (in the telegram's Latin transliteration), the separator
'x', or an unread stretch (prefixed '?'). The tokens joined without spaces give data/restored.txt.

strict  : letters in words that contain no restored letter
lenient : letters in words, not counting the restored letters themselves
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')


def measure():
    toks = open(os.path.join(DATA, 'words.txt')).read().split()
    restored = {int(l.split('\t')[0]): l.split('\t')[3]
                for l in open(os.path.join(DATA, 'restorations.tsv')).read().splitlines()[1:]}
    pos = 0
    r = dict(total=0, words=0, sep=0, unread=0, strict=0, lenient=0, restored_in_words=0)
    for t in toks:
        n = len(t.lstrip('?'))
        span = range(pos, pos + n)
        if t == 'x':
            r['sep'] += 1
        elif t.startswith('?'):
            r['unread'] += n
        else:
            r['words'] += n
            k = sum(1 for p in span if p in restored)
            r['restored_in_words'] += k
            r['lenient'] += n - k
            if k == 0:
                r['strict'] += n
        pos += n
    r['total'] = pos
    r['restored'] = len(restored)
    r['restored_kinds'] = {k: list(restored.values()).count(k) for k in ('supplied', 'near', 'far')}
    return r


if __name__ == '__main__':
    r = measure()
    T = r['total']
    print(f"letters {T}; in words {r['words']}, separators x {r['sep']}, unread {r['unread']}")
    print(f"restored letters {r['restored']} {r['restored_kinds']}, of which inside words {r['restored_in_words']}")
    print(f"strict  : {r['strict']}/{T} = {100*r['strict']/T:.1f}%")
    print(f"lenient : {r['lenient']}/{T} = {100*r['lenient']/T:.1f}%")
    print(f"ceiling (every letter not restored, not a separator, not unread): {T-r['restored']-r['sep']-r['unread']}/{T}")
