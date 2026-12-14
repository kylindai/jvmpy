import os
import sys


class ClassPath:

    @staticmethod
    def read_class(classpath: str, classname: str) -> bytes:
        file_name = f"{os.getcwd()}/{classpath}/{classname}.class"
        if not os.path.exists(file_name):
            raise FileNotFoundError(f"class file not exist! {file_name}")

        with open(file_name, "rb") as f:
            return f.read()
