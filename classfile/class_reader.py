import struct
import numpy as np

class ClassReader:

    def __init__(self, class_file_bytes: bytes):
        self._data = class_file_bytes

    def read_u1(self):
        (value,) = struct.unpack("B", self._data[0:1])
        self._data = self._data[1:]
        return value

    def read_u2(self):
        (value,) = struct.unpack(">H", self._data[0:2])
        self._data = self._data[2:]
        return value

    def read_u4(self):
        (value,) = struct.unpack(">I", self._data[0:4])
        self._data = self._data[4:]
        return value
