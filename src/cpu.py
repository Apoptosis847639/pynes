from .utils import byte_signed, byte_unsigned, unsigned_dual_byte, isInbetween, hexToInt


class CPU:

    def __init__(self):
        # Cycle Warning
        self.cycle_wait = 0

        # Define registers
        self.accumulator = byte_signed(0)
        self.index_x = byte_signed(0)
        self.index_y = byte_signed(0)
        self.program_counter = unsigned_dual_byte(0)
        self.stack_pointer = byte_signed(0)

        # Status Registers, Top is most significant, bottom is least
        self.negative = False
        self.overflow = False
        self.always1 = True
        self.bFlag = False
        self.decimal = False
        self.interrupt_disable = False
        self.zero = False
        self.carry = False

        # address space stuff

        # $0000-$1FFF - RAM(and it's mirrors)
        self.RAM = [byte_unsigned(0)] * hexToInt('0x0800')
        self.RAM_mirror1 = self.RAM
        self.RAM_mirror2 = self.RAM
        self.RAM_mirror3 = self.RAM

        # $2000 - $2007 - PPU Registers
        # TODO - Add PPU Registers

        # $2008 - $3FFF - Mirror of PPU Registers(for some reason?)

        # $4000 - $4017 - APU and IO stuff
        # $4018 - $401F - Testing Stuff

        # $4020 - $FFFF - Cartridge Stuff
        # - $6000 - $7FFF - Cartridge RAM(if present)
        # - $8000 - $FFFF - Cartridge ROM

    def read(self, address: int) -> int:

        # Reads a value from memory
        if isInbetween(address, 0, hexToInt('0x07FF')):
            print("Reading at Address: " + str(hex(address)) +
                  ". Value = " + str(hex(self.RAM[address].get())))
            return self.RAM[address].get()
        elif isInbetween(address, hexToInt('0x0800'), hexToInt('0x0FFF')):
            return self.RAM_mirror1[address - hexToInt('0x0800')].get()
        elif isInbetween(address, hexToInt('0x1000'), hexToInt('0x17FF')):
            return self.RAM_mirror2[address - (hexToInt('0x0800') * 2)].get()
        elif isInbetween(address, hexToInt('0x1800'), hexToInt('0x1FFF')):
            return self.RAM_mirror3[address - (hexToInt('0x0800') * 3)].get()
        else:
            print("Emulator tried reading at address: " + hex(address) +
                  ". But the address is unimplemented, bail out now!!!")
            raise NotImplementedError

    def write(self, address: int, value: byte_signed | byte_unsigned):
        if isInbetween(address, 0, hexToInt('0x07FF')):
            self.RAM[address] = value
            self.RAM_mirror1 = self.RAM
            self.RAM_mirror2 = self.RAM
            self.RAM_mirror3 = self.RAM
        elif isInbetween(address, hexToInt('0x0800'), hexToInt('0x0FFF')):
            self.RAM_mirror1[address - hexToInt('0x0800')] = value
            self.RAM = self.RAM_mirror1
            self.RAM_mirror2 = self.RAM_mirror1
            self.RAM_mirror3 = self.RAM_mirror1
        elif isInbetween(address, hexToInt('0x1000'), hexToInt('0x17FF')):
            self.RAM_mirror2[address - (hexToInt('0x0800') * 2)] = value
            self.RAM = self.RAM_mirror2
            self.RAM_mirror1 = self.RAM_mirror2
            self.RAM_mirror3 = self.RAM_mirror3
        elif isInbetween(address, hexToInt('0x1800'), hexToInt('0x1FFF')):
            self.RAM_mirror3[address - (hexToInt('0x0800') * 3)] = value
            self.RAM = self.RAM_mirror3
            self.RAM_mirror1 = self.RAM_mirror3
            self.RAM_mirror2 = self.RAM_mirror3
        elif isInbetween(address, hexToInt('0x8000'), hexToInt('0xFFFF')):
            print("Emulator tried to write to Cartridge rom, ignoring request")
        else:
            print(str(address) + ' is unimplemented, lol')
            raise NotImplementedError

    def set_flags(self, result):
        if result > hexToInt('0xFF'):
            self.overflow = True
        if result < 0:
            self.negative = True
        if result == 0:
            self.zero = True

    def clear(self):
        # Cycle Warning
        self.cycle_wait = 0

        # Define registers
        self.accumulator = byte_signed(0)
        self.index_x = byte_signed(0)
        self.index_y = byte_signed(0)
        self.program_counter = unsigned_dual_byte(0)
        self.stack_pointer = byte_signed(0)

        # Status Registers, Top is most significant, bottom is least
        self.negative = False
        self.overflow = False
        self.always1 = True
        self.bFlag = False
        self.decimal = False
        self.interrupt_disable = False
        self.zero = False
        self.carry = False

        # address space stuff

        # $0000-$1FFF - RAM(and it's mirrors)
        self.RAM = [byte_unsigned(0)] * hexToInt('0x0800')
        self.RAM_mirror1 = self.RAM
        self.RAM_mirror2 = self.RAM
        self.RAM_mirror3 = self.RAM

        # $2000 - $2007 - PPU Registers
        # TODO - Add PPU Registers

        # $2008 - $3FFF - Mirror of PPU Registers(for some reason?)

        # $4000 - $4017 - APU and IO stuff
        # $4018 - $401F - Testing Stuff

        # $4020 - $FFFF - Cartridge Stuff
        # - $6000 - $7FFF - Cartridge RAM(if present)
        # - $8000 - $FFFF - Cartridge ROM

    def cycle(self):
        if self.cycle_wait > 0:
            print(str(self.cycle_wait))
            self.cycle_wait -= 1
            return
        opcode = self.read(self.program_counter.get())
        if opcode == hexToInt('0x69'):
            # Add with carry - Immediate
            self.accumulator = self.accumulator + \
                self.read(self.program_counter.get() + 1) + \
                (1 if self.carry else 0)
            self.cycle_wait += 1
        elif opcode == hexToInt('0x65'):
            # Add with carry - Zero Page
            self.accumulator = self.accumulator + \
                self.read(self.read(self.program_counter.get() + 1)) + \
                (1 if self.carry else 0)
            self.cycle_wait += 2
        elif opcode == hexToInt('0x75'):
            # Add with carry - Zero Page + X
            self.accumulator = self.accumulator + \
                self.read(self.read((self.program_counter.get()) + 1) +
                          self.index_x) + (1 if self.carry else 0)
            self.cycle_wait += 3
        elif opcode == hexToInt('0x6D'):
            # Add with carry - Absolute
            self.accumulator = self.accumulator + self.readAbs() + (1 if self.carry else 0)
            self.cycle_wait += 3
        else:
            # NOP Insturction
            self.cycle_wait += 1
        self.program_counter.inc(1)

    def readAbs(self) -> byte_unsigned | byte_signed:
        return self.read(hexToInt(str(self.read(self.program_counter.get() + 2)) + str(self.read(self.program_counter.get() + 1) if self.read(self.program_counter.get() + 1) > 10 else "0" + str(self.read(self.program_counter.get() + 1)))))
