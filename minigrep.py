#! /usr/bin/python3
# usage: ./mini-grep.py <pattern> <filepath>

import sys

args = sys.argv

# TODO: handle error if args are not given
# TODO: handle multiple files
pattern = args[1]
filepath = args[2]

# TODO: display a message if file does not exist
with open(filepath) as file:
    for line in file:
        if pattern in line:
            # TODO: don't print 2 newline characters
            print(line)
