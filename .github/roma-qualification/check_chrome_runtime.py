"""Verify the Chrome shared libraries through the native loader."""

import ctypes
import os
import sys


REQUIRED_LIBRARIES = (
    "libnss3.so",
    "libnspr4.so",
    "libatk-1.0.so.0",
    "libatk-bridge-2.0.so.0",
    "libcups.so.2",
    "libdrm.so.2",
    "libxkbcommon.so.0",
    "libXcomposite.so.1",
    "libXdamage.so.1",
    "libXfixes.so.3",
    "libXrandr.so.2",
    "libgbm.so.1",
    "libpango-1.0.so.0",
    "libcairo.so.2",
    "libasound.so.2",
)


def main():
    failed = False
    for library in REQUIRED_LIBRARIES:
        try:
            ctypes.CDLL(library, mode=os.RTLD_NOW | os.RTLD_LOCAL)
        except OSError as error:
            print(f"::error::Cannot load Chrome runtime library {library}: {error}")
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
