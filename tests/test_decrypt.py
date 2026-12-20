import os, sys, unittest
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..', 'src'))
import decrypt as D
import count as C


class T(unittest.TestCase):
    def setUp(self):
        self.key = D.load_key()
        self.plain = D.decrypt(D.received_stream(), self.key)

    def test_lengths(self):
        self.assertEqual(len(D.received_stream()), 974)
        self.assertEqual(len(self.plain), 999)
        self.assertEqual(sorted(self.key['order']), list(range(21)))

    def test_decryption_file(self):
        self.assertEqual(self.plain, open(os.path.join(D.DATA, 'decryption.txt')).read().strip())

    def test_restored(self):
        r = D.apply_restorations(self.plain, D.load_restorations())
        self.assertEqual(r, open(os.path.join(D.DATA, 'restored.txt')).read().strip())
        self.assertTrue(r.startswith('prodnomerapiatqpiatqtristop'))
        self.assertTrue(r.endswith('stopxprodsledx'))

    def test_words_join_to_restored(self):
        toks = open(os.path.join(D.DATA, 'words.txt')).read().split()
        r = open(os.path.join(D.DATA, 'restored.txt')).read().strip()
        self.assertEqual(''.join(t.lstrip('?') for t in toks), r)

    def test_counts(self):
        m = C.measure()
        self.assertEqual((m['strict'], m['lenient'], m['restored']), (351, 862, 113))

    def test_wrong_key_breaks(self):
        k = dict(self.key, order=list(range(21)))
        self.assertNotIn('pilsudskii', D.decrypt(D.received_stream(), k))
        self.assertIn('pilsu', self.plain)


if __name__ == '__main__':
    unittest.main()
