
from utils import AttrDict

from .class_reader import ClassReader

"""
ClassFile {
    u4				magic;
    u2				minor_version;
    u2				major_version;
    u2				constant_pool_count;
    cp_info			constant_pool[constant_pool_count-1]
    u2				access_flags;
    u2				this_class;
    u2				super_class;
    u2				interfaces_count;
    u2				interfaces[interfaces_count];
    u2				fields_count;
    field_info 		fields[fields_count]
    u2				methods_count;
    method_info		medthods[methods_count];
    u2				attributes_count;
    attribute_info	attributes[attributes_count];
}
"""


class ClassFile:

    def __init__(self, class_file_bytes: bytes):
        self._class_reader = ClassReader(class_file_bytes)
        self.data = AttrDict({
            "magic_number": None,
            "minor_version": None,
            "major_version": None,
            "constant_pool_count": None,
            "constant_pool": None,
        })

    def parse(self) -> ClassFile:
        self.parse_magic_number()
        self.parse_version()
        self.parse_constant_pool()
        return self

    def parse_magic_number(self):
        magic_number = self._class_reader.read_u4()
        if magic_number != 0xCAFEBABE:
            raise Exception("Not a valid class file")
        self.data.magic_number = magic_number

    def parse_version(self):
        self.data.major_version = self._class_reader.read_u2()
        self.data.minor_version = self._class_reader.read_u2()

    def parse_constant_pool(self):
        self.data.constant_pool_count = self._class_reader.read_u2()

    def print(self):
        print("magic_number:", self.hex_str(self.data.magic_number))
        print("major_version:", self.hex_str(self.data.major_version))
        print("minor_version:", self.hex_str(self.data.minor_version))
        print("constant_pool_count:", self.hex_str(
            self.data.constant_pool_count))

    def hex_str(self, data):
        return f"{data:02X}"
