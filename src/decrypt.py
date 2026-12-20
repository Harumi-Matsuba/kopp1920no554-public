"""Decrypt Kopp's dispatch 554 (SALAMBO 64999): single columnar transposition, 21 columns.

python3 src/decrypt.py            -> prints the raw decryption (999 letters, '.' = lost or unread)
python3 src/decrypt.py --check    -> also checks data/decryption.txt and data/restored.txt
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')


def load_key():
    return json.load(open(os.path.join(DATA, 'key.json')))


def received_stream(path=None):
    groups = open(path or os.path.join(DATA, 'ciphertext.txt')).read().split()
    return ''.join(groups)


def decrypt(stream, key):
    """stream: received letters ('?' = unread). Lost groups are inserted as '.'."""
    width, total = key['width'], key['length']
    s = stream.replace('?', '.')
    for pos, n in sorted(key['lost'], reverse=True):
        s = s[:pos] + '.' * n + s[pos:]
    assert len(s) == total, len(s)
    rows, extra = divmod(total, width)
    order = key['order']                      # order[c] = rank in which column c was sent
    cols = sorted(range(width), key=lambda c: order[c])
    plain = [None] * total
    i = 0
    for c in cols:
        for r in range(rows + (c < extra)):
            plain[c + width * r] = s[i]
            i += 1
    return ''.join(plain)


def apply_restorations(plain, rows):
    p = list(plain)
    for pos, dec, res in rows:
        assert p[pos] == dec, (pos, p[pos], dec)
        p[pos] = res
    return ''.join(p)


def load_restorations():
    out = []
    for line in open(os.path.join(DATA, 'restorations.tsv')).read().splitlines()[1:]:
        f = line.split('\t')
        out.append((int(f[0]), f[1], f[2]))
    return out


if __name__ == '__main__':
    key = load_key()
    plain = decrypt(received_stream(), key)
    print(plain)
    if '--check' in sys.argv:
        assert plain == open(os.path.join(DATA, 'decryption.txt')).read().strip()
        restored = apply_restorations(plain, load_restorations())
        assert restored == open(os.path.join(DATA, 'restored.txt')).read().strip()
        print('ok: decryption.txt and restored.txt reproduced', file=sys.stderr)
