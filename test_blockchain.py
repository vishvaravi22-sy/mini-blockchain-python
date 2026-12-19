import hashlib
import unittest
from blockchain import sha256, Blockchain


class BlockchainTests(unittest.TestCase):
    def test_sha256_vectors(self):
        self.assertEqual(sha256(""), hashlib.sha256(b"").hexdigest())
        self.assertEqual(sha256("abc"), hashlib.sha256(b"abc").hexdigest())

    def test_chain_valid_and_tampering_detected(self):
        chain = Blockchain(difficulty=2)
        chain.add_block("A pays B")
        self.assertTrue(chain.is_valid())
        chain.chain[1].data = "A pays C"
        self.assertFalse(chain.is_valid())


if __name__ == "__main__":
    unittest.main()
