#!/usr/bin/env python

from commandparser import CommandParser


class Example(object):
    """
    a random example
    """

    def __init__(self, foo=1, bar='fleem'):
        """
        - foo: a number
        - bar: a string
        """
        self.foo = foo
        self.bar = bar

    def execute(self, number):
        """
        do some stupid math
        - number: a number to multiply by foo
        """
        return self.foo * int(number)

if __name__ == '__main__':
    import sys
    parser = CommandParser(Example)
    parser.invoke(sys.argv[1:])
