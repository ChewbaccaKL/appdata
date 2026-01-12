#! python
# coding: utf-8
import sys, os, zipfile, io

"""Unified file opening for Python zipapps and directory-based applications.

Provides a single openfile() function that automatically handles both:
- Zipapp mode: Opens files from within the zipfile
- Directory mode: Opens files relative to the application directory (Unix only)

Note: Directory mode requires Unix-like systems (Linux, BSD, macOS, WSL).
Zipapps work on all platforms including Windows.
"""

__version__ = "0.9.0"
__all__ = ['openfile']
__author__ = "Krzysztof Leszczyński"
__email__  = "chris@camk.edu.pl"
__license__ = "MIT"


try:
    if openfile: # the value is irrelevant, just check if it already defined
        pass
except NameError:
    _f = sys.argv[0]
    try:
        # Try to open the main application file as a zip, if I cannot open it, try if it's a directory
        _f=zipfile.ZipFile(_f)
        def openfile( name: str, binary=False):
            """Open a file with a python application zip file"""
            f = _f.open(name)
            return f if binary else io.TextIOWrapper(f)
    except (zipfile.BadZipFile, IsADirectoryError):
        if sys.platform == 'win32':
            raise NotImplementedError(
                "Directory mode not supported on Windows (requires Unix dir_fd). "
                "This script must be packaged as a zipapp to run on Windows.")
        _f = os.path.dirname(_f) if not os.path.isdir(_f) else _f
        _f = os.open(_f, os.O_RDONLY)
        def _opener( path, flags ) :
            return os.open( path, flags, dir_fd = _f)
        def openfile( name : str, binary=False):
            return open( name, opener=_opener,
                         mode=("rb" if binary else "r"))
