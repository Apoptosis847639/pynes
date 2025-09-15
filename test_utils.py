import unittest
import src.utils as utils


class testUtils(unittest.TestCase):
    def test_clamp_min(self):
        self.assertEqual(3, utils.clampmin(1, 3))

    def test_clamp_max(self):
        self.assertEqual(56, utils.clampmax(437, 56))

    def test_clamping_func_min(self):
        self.assertEqual(24, utils.clamp(10, 24, 59))

    def test_clamping_func_max(self):
        self.assertEqual(59, utils.clamp(465, 10, 59))

    def test_isInbetween(self):
        self.assertEqual(True, utils.isInbetween(
            1, 0, utils.hexToInt('0x07FF')))

    def test_byte_set_clamp(self):
        test_byte = utils.byte_signed(0)
        test_byte.set(130)
        self.assertEqual(test_byte.get(), 127)

    def test_hextoint(self):
        self.assertEqual(2047, utils.hexToInt('0x07FF'))


if __name__ == '__main__':
    unittest.main()
