#! /usr/bin/env python3

import toml


try:
    import appdata
except ModuleNotFoundError:
    import sys
    print("Please copy `appdata.py' to `example' directory or to zip file\n"
          "I didn't copy it by myself just to show, how this should work\n"
          "So do:\n"
          "cp appdata.py example",
          file=sys.stderr)
    sys.exit(1)

def Main():
    print("Hello, world")
    print("Printing example.txt")
    for L in appdata.openfile("example.txt"):
        print([L])
    print("\n\nParsing example.toml:")
    print(toml.load(appdata.openfile("example.toml")))

if __name__=="__main__": Main()
