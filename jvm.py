import os
import sys
import argparse

from typing import List

from classpath import ClassPath
from classfile import ClassFile


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("-cp", "--classpath",
                        dest="classpath", help="classpath")
    parser.add_argument("class", help="java main class")
    parser.add_argument("args", nargs="*", help="java main class args")
    return vars(parser.parse_args())


def start_jvm(classpath: str, classname: str, args: List[str]):
    """
    start jvm
    :param classpath: class path
    :param classname: class name
    :param args: class args
    """
    print("classpath:", classpath)
    print("classname:", classname)
    print("args:", args)

    # read class file
    data = ClassPath.read_class(classpath, classname)
    print("data:", data.hex(' ').upper())
    # print(len(data))

    # parse class file
    class_file = ClassFile(data).parse()
    class_file.print()


if __name__ == '__main__':
    args = parse_args()
    start_jvm(args['classpath'], args['class'], args['args'])
