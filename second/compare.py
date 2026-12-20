"""Letter agreement between the first transcription and the independent readings.

First candidate counts ([ab] = struck-over letters read as a, then b). A reading of four letters
for a group with one unread letter is aligned at the unread position.
"""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(H, '..', 'data')


def toks(s):
    return re.findall(r'\[[a-z?]+\]|[a-z?]', s)


def agree(ref, other):
    ok = tot = 0
    for f, v in zip(ref, other):
        t = toks(v)
        if len(t) == len(f) - 1 and '?' in f:
            k = f.index('?'); t = t[:k] + ['?'] + t[k:]
        t += ['-'] * (len(f) - len(t))
        for a, b in zip(f, t):
            tot += 1
            ok += a == (b.strip('[]')[0] if b != '-' else '-')
    return ok, tot


first = open(os.path.join(D, 'ciphertext_first.txt')).read().split()
final = open(os.path.join(D, 'ciphertext.txt')).read().split()
for name in ('reading2', 'reading4', 'reading6'):
    r = open(os.path.join(H, name + '.txt')).read().split()
    a, b = agree(first, r), agree(final, r)
    print(f'{name}: vs first transcription {a[0]}/{a[1]} = {100*a[0]/a[1]:.1f}%   '
          f'vs final transcription {b[0]}/{b[1]} = {100*b[0]/b[1]:.1f}%')
