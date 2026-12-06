"""Écrit puis relit un fichier temporaire de séance, avec nettoyage local."""
import errno
import os
import sys
import tempfile


def write_probe(directory):
    if directory != "/mnt/ex200-p20-static/probe":
        return 2
    try:
        fd, path = tempfile.mkstemp(prefix=".ex200-p20-", dir=directory)
    except OSError as error:
        return 13 if error.errno in {errno.EACCES, errno.EPERM} else 2
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(b"EX200 P20 probe\n")
        with open(path, "rb") as stream:
            return 0 if stream.read(17) == b"EX200 P20 probe\n" else 2
    finally:
        os.unlink(path)


if __name__ == "__main__":
    sys.exit(write_probe(sys.argv[1]))
