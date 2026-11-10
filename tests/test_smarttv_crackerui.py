import unittest
import server

class TestSmartTV(unittest.TestCase):
    def test_channels(self):
        self.assertTrue(len(server.CHANNELS) >= 3)

if __name__ == "__main__":
    unittest.main()
