"""Vérifie la provenance et utilise des descripteurs sans redirection par lien."""
import errno
import os
import secrets
import sys

FLAGS = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
MOUNT = "/mnt/ex200-p20-static"


def write_probe(expected, mount=MOUNT):
    try:
        base = os.open(mount, FLAGS)
    except OSError:
        return 2
    try:
        device = os.fstat(base).st_dev
        if expected != f"{os.major(device)}:{os.minor(device)}":
            return 2
        try:
            directory = os.open("probe", FLAGS, dir_fd=base)
        except OSError as error:
            return 13 if error.errno in {errno.EACCES, errno.EPERM} else 2
        try:
            if os.fstat(directory).st_dev != device:
                return 2
            name = ".ex200-p20-" + secrets.token_hex(8)
            try:
                fd = os.open(name, os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_RDWR, mode=0o600, dir_fd=directory)
            except OSError as error:
                return 13 if error.errno in {errno.EACCES, errno.EPERM} else 2
            try:
                with os.fdopen(fd, "w+b") as stream:
                    stream.write(b"EX200 P20 probe\n")
                    stream.seek(0)
                    return 0 if stream.read(17) == b"EX200 P20 probe\n" else 2
            finally:
                os.unlink(name, dir_fd=directory)
        finally:
            os.close(directory)
    finally:
        os.close(base)


if __name__ == "__main__":
    sys.exit(write_probe(sys.argv[1]))
