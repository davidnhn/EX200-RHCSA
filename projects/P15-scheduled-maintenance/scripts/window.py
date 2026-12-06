"""Vérifie l'origine, la fraîcheur et la répétition de marques de planification."""
import os
import pwd
import stat
import sys


def occurrences(records, mechanism, token, boot, low, high):
    instants = set()
    for line in records.splitlines():
        fields = line.split("\t")
        if len(fields) != 4 or not fields[0].isascii() or not fields[0].isdecimal() or len(fields[0]) > 12:
            continue
        moment = int(fields[0])
        if fields[1:] == [boot, mechanism, token] and low <= moment <= high:
            instants.add(moment)
    return sorted(instants)


def main():
    try:
        path, mechanism, token, boot, lower, upper = sys.argv[1:]
        start, end = int(lower), int(upper)
        limit = 256 * 1024
        # L'UID de planification détient les témoins. Ouvrir sans suivre de
        # lien et contrôler le descripteur déjà ouvert, même si le nom change.
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(fd, "rb") as stream:
            info = os.fstat(stream.fileno())
            if not (stat.S_ISREG(info.st_mode) and info.st_nlink == 1
                    and info.st_uid == pwd.getpwnam("ex200schedule").pw_uid and info.st_size <= limit):
                return 1
            data = stream.read(limit + 1)
            if len(data) > limit:
                return 1
        stamps = occurrences(data.decode("ascii"), mechanism, token, boot, start, end)
        if mechanism == "at":
            return 0 if len(stamps) == 1 else 1
        return 0 if len(stamps) >= 2 and stamps[-1] - stamps[0] >= 30 else 1
    except (OSError, ValueError, KeyError):
        return 1


if __name__ == "__main__":
    sys.exit(main())
