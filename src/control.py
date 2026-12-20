"""Key-shuffle control: score the decryption under the recovered column order and under
1,000 random orders of the same 21 columns, with the same lost-group position.

Needs the 4-gram model `marginal.bin` (little-endian float32, 27^4, SHA-256
652fda4e9fc7105b1afcfc4b7ab52ef19d8b476171c51a4e52efc3ed791bcb0c) built by
targets/kopp1920no551/frozen/recovery/model.py in the Cyphersolver repository
(https://github.com/dbourdeau/cyphersolver, commit 77df329).

python3 src/control.py /path/to/marginal.bin
"""
import hashlib, random, sys
import numpy as np
import decrypt as D

SHA = '652fda4e9fc7105b1afcfc4b7ab52ef19d8b476171c51a4e52efc3ed791bcb0c'


def main(model_path, n=1000, seed=7):
    raw = open(model_path, 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == SHA, 'unexpected model file'
    T = np.frombuffer(raw, dtype='<f4').reshape((27,) * 4)
    key = D.load_key()
    stream = D.received_stream()

    def score(order):
        k = dict(key, order=order)
        p = D.decrypt(stream, k)
        v = np.array([26] * 3 + [26 if c == '.' else ord(c) - 97 for c in p])
        return float(T[v[:-3], v[1:-2], v[2:-1], v[3:]].sum())

    real = score(key['order'])
    rnd = random.Random(seed)
    vals = []
    for _ in range(n):
        o = list(range(key['width'])); rnd.shuffle(o); vals.append(score(o))
    v = np.array(vals)
    print(f'recovered order: {real:.2f}')
    print(f'{n} shuffled orders: max {v.max():.2f}, mean {v.mean():.2f}, >= recovered: {(v >= real).sum()}')


if __name__ == '__main__':
    main(sys.argv[1])
