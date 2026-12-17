import unittest
from main import skala
class T(unittest.TestCase):
    def test_skala(self): self.assertEqual(skala(["tepung:200"],4,6),[("tepung",300.0)])
if __name__=="__main__": unittest.main()
