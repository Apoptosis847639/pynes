def decimalToHexa(decimalNum: int):
    pass


def clampmin(x: int, min: int) -> int:
    if x < min:
        return min
    else:
        return x


def clampmax(x: int, max: int) -> int:
    if x > max:
        return max
    else:
        return x


def clamp(x: int, minVal: int, maxVal: int) -> int:
    return max(minVal, min(x, maxVal))


def isInbetween(x: int, minVal: int, maxVal: int) -> bool:
    return x > minVal and x < maxVal


def hexToInt(x: str) -> int:
    return int(x, 16)


class byte_signed():
    def __init__(self, number):
        self.number = clamp(number, -128, 127)

    def set(self, new_number: int):
        self.number = clamp(new_number, -128, 127)

    def inc(self, inc_by: int):
        if inc_by < 0:
            self.dec(self, inc_by.__abs__)
        if self.number + clamp(inc_by, 0, 255) > 127:
            self.number += clamp(inc_by, 0, 255) - 127
        else:
            self.number += inc_by

    def dec(self, dec_by: int):
        if dec_by > 0:
            self.inc(self, dec_by.__abs__())
        elif self.number - clamp(dec_by, 0, 255) < -128:
            self.number = clamp(dec_by, 0, 255) + 128

    def get(self) -> int:
        return self.number


class byte_unsigned():
    def __init__(self, number):
        self.number = clamp(number, 0, 255)

    def set(self, new_number: int):
        self.number = clamp(new_number, 0, 255)

    def inc(self, inc_by: int):
        if inc_by < 0:
            self.dec(self, inc_by.__abs__)
        if self.number + clamp(inc_by, 0, 510) > 255:
            self.number += clamp(inc_by, 0, 510) - 255
        else:
            self.number += inc_by

    def dec(self, dec_by: int):
        if dec_by > 0:
            self.inc(self, dec_by.__abs__())
        elif self.number - clamp(dec_by, 0, 255) < 0:
            self.number = clamp(dec_by, 0, 255) + 255

    def get(self) -> int:
        return self.number


class unsigned_dual_byte():
    def __init__(self, number):
        if number > 65536:
            self.number = 65536
        self.number = number

    def set(self, new_number: int):
        if new_number > 65536:
            self.number = 0
        else:
            self.number = new_number

    def inc(self, inc_by: int):
        if inc_by < 0:
            self.dec(self, inc_by.__abs__)
        if self.number + inc_by > 65536:
            self.number = 0
        else:
            self.number += inc_by

    def dec(self, dec_by: int):
        if dec_by < 0:
            self.inc(self, dec_by.__abs__())
        elif self.number - dec_by < 0:
            self.number = 65536
        else:
            self.number -= dec_by

    def get(self) -> int:
        return self.number
