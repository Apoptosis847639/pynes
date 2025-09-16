import unittest
import src.cpu as cpu
import src.utils as utils

test_cpu = cpu.CPU()
test_instructions = cpu.CPU()


class testCPU(unittest.TestCase):
    def test_read(self):
        test_cpu.RAM[utils.hexToInt('0x0500')] = utils.byte_signed(10)

        self.assertEqual(10, test_cpu.read(0x0500))

    def test_write(self):
        test_cpu.write(utils.hexToInt('0x0550'), utils.byte_signed(34))

        self.assertEqual(34, test_cpu.RAM[utils.hexToInt('0x0550')].get())


class testInstructions(unittest.TestCase):
    def test_ADC_I(self):
        test_instructions.clear()
        test_instructions.write(utils.hexToInt('0x00FC'),
                                utils.byte_signed(utils.hexToInt('0x69')))
        test_instructions.write(utils.hexToInt(
            '0x00FD'), utils.byte_signed(10))
        test_instructions.accumulator = 1
        test_instructions.carry = True
        test_instructions.program_counter = utils.unsigned_dual_byte(
            utils.hexToInt('0x00FC'))

        test_instructions.cycle()
        test_instructions.cycle()

        self.assertEqual(12, test_instructions.accumulator)

    def test_ADC_ZPG(self):
        test_instructions.clear()
        test_instructions.write(utils.hexToInt(
            '0x0040'), utils.byte_unsigned(utils.hexToInt('0x65')))
        test_instructions.write(utils.hexToInt(
            '0x0041'), utils.byte_unsigned(utils.hexToInt('0xFF')))
        test_instructions.write(utils.hexToInt(
            '0x00FF'), utils.byte_signed(10))
        test_instructions.accumulator = 2
        test_instructions.carry = True
        test_instructions.program_counter = utils.unsigned_dual_byte(
            utils.hexToInt('0x0040'))

        test_instructions.cycle()
        test_instructions.cycle()
        test_instructions.cycle()

        self.assertEqual(13, test_instructions.accumulator)

    def test_ADC_ABS(self):
        test_instructions.clear()
        test_instructions.write(utils.hexToInt(
            '0x25'), utils.byte_unsigned(utils.hexToInt('0x6D')))
        test_instructions.write(utils.hexToInt(
            '0x26'), utils.byte_unsigned(utils.hexToInt('0x08')))
        test_instructions.write(utils.hexToInt(
            '0x27'), utils.byte_unsigned(utils.hexToInt('0x07')))

        test_instructions.write(utils.hexToInt(
            '0x0708'), utils.byte_signed(2))
        test_instructions.accumulator = 5
        test_instructions.carry = False

        test_instructions.program_counter = utils.unsigned_dual_byte(
            utils.hexToInt('0x24'))

        test_instructions.cycle()
        test_instructions.cycle()
        test_instructions.cycle()
        test_instructions.cycle()
        test_instructions.cycle()
        test_instructions.cycle()

        self.assertEqual(7, test_instructions.accumulator)


if __name__ == '__main__':
    unittest.main()
