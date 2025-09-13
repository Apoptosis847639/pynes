import unittest
import src.cpu as cpu
import src.utils as utils

test_cpu = cpu.CPU()


class testCPU(unittest.TestCase):
    def test_read(self):
        test_cpu.RAM[utils.hexToInt('0x0500')] = utils.byte_signed(10)

        self.assertEqual(10, test_cpu.read(0x0500))

    def test_write(self):
        test_cpu.write(utils.hexToInt('0x0550'), utils.byte_signed(34))

        self.assertEqual(34, test_cpu.RAM[utils.hexToInt('0x0550')].get())


if __name__ == '__main__':
    unittest.main()
