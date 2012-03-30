#!/usr/bin/env python

from commandparser import CommandParser


class Example(object):
    """
    an example with a mandatory class argument
    """

    def __init__(self, foo):
        """
        - foo: a string
        """
        self.foo = foo

    def execute(self, arg=None):
        """
        do something stupid
        - arg: a pointless argument
        """
        print ':'.join([self.foo, str(arg)])

if __name__ == '__main__':
    import sys
    parser = CommandParser(Example)
    parser.invoke(sys.argv[1:])
