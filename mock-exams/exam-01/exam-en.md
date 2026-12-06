# EX01 — Access records for an archive branch

The Atlas branch is handing over its register. Deliver a checked workspace for the archive team.

**60 minutes · 300 points.** Perform the tasks manually on the assigned target. [Candidate topology](topology.md)

Inputs /srv/ex200-exam-input/EX01, work directory /var/lib/ex200-work/EX01. Use local product documentation. Submit before the persistence reboot, except for boot tasks explicitly performed during the attempt. Record intermediate observations with the grader. Perform explicitly requested peer accesses only from the assigned guests. Persistent results must be observable after reboot without intervention.

## EX01-T01 — Essential tools

### EX01-C01 — Shell session (16 pts)

In /var/lib/ex200-work/EX01, create shell.txt with one line, “EX01 session”, ending with a newline.

### EX01-C02 — Capture output (16 pts)

Save standard output containing all of /srv/ex200-exam-input/EX01/source.txt to /var/lib/ex200-work/EX01/redirected.txt. Preserve the bytes and keep the source.

### EX01-C03 — Extract incidents (16 pts)

Write the lines from /srv/ex200-exam-input/EX01/events.log whose level is ERROR to /var/lib/ex200-work/EX01/errors.txt, in order and without changing them. Fields are separated by a space.

### EX01-C04 — Remote session (16 pts)

Open a real session from server02 to exam01 as exam-candidate. Confirm the host fingerprint at the console before connecting. Show the resulting name and UID.

### EX01-C05 — Switch user (16 pts)

At the multi-user console, switch into a session as operator01 and show its UID, primary group and home directory. The observer records the switch. Perform this after creating the account required by the identities task.

### EX01-C06 — Package files (16 pts)

Create /var/lib/ex200-work/EX01/backup.tar.gz using gzip compression. Include exactly source.txt and events.log from /srv/ex200-exam-input/EX01, as plain member names with their bytes intact.

### EX01-C07 — Edit a text file (16 pts)

Create /var/lib/ex200-work/EX01/notice.txt with the line “EX01 admissible” and its final newline.

### EX01-C08 — Organize files (16 pts)

Move /var/lib/ex200-work/EX01/incoming.txt to /var/lib/ex200-work/EX01/outgoing.txt without overwriting other data or changing the contents. The original path must disappear.

### EX01-C09 — Create links (16 pts)

In /var/lib/ex200-work/EX01, retain links-source.txt. Create links-hard as its hard link and links-symbolic as a relative symbolic link whose target is exactly links-source.txt.

### EX01-C10 — Set standard permissions (16 pts)

Make /var/lib/ex200-work/EX01/access.txt readable and writable by its owner, readable by its group and inaccessible to others. Its final mode is 0640.

### EX01-C11 — Use system documentation (16 pts)

Find an applicable offline reference in man, info and /usr/share/doc. Explain a file verification option and demonstrate its effect during the session.

## EX01-T04 — Operating systems

### EX01-C12 — Transfer to the peer (16 pts)

Transfer /srv/ex200-exam-input/EX01/source.txt from exam01 to the learner account on server02 as EX01-received.txt. Confirm the SSH fingerprint independently and obtain the same SHA-256 on the peer.

## EX01-T06 — File systems

### EX01-C13 — Restore team access (16 pts)

In /var/lib/ex200-work/EX01, make shared a directory of group atelier01 (GID 46101) with mode 2770. A member must have write access and an unrelated account must be denied.

### EX01-C14 — Verify effective access (16 pts)

A member must be able to write in shared and an unrelated account must be denied.

## EX01-T09 — Users and groups

### EX01-C15 — Local account lifecycle (16 pts)

Deliver operator01, UID 46011, with /bin/bash and home /home/operator01. Remove obsolete-01 and preserve all other accounts.

### EX01-C16 — Password aging (15 pts)

Configure an active lab password for operator01, with minimum 1 day, maximum 60 and 7 days warning. Keep the password private.

### EX01-C17 — Team group (15 pts)

Deliver atelier01, GID 46101, with operator01 as its only declared supplementary member. Preserve all other groups.

### EX01-C18 — Bounded delegation (15 pts)

Allow operator01 to run “/usr/bin/systemctl --no-pager status sshd.service” with sudo. Deny sudo execution of /usr/bin/id. Preserve existing delegations. Limit this identity to groups operator01, atelier01 and this single sudo rule.

## EX01-T10 — Security

### EX01-C19 — Creation mask (15 pts)

In a new exam-candidate login session, the default umask is 0027. Verify it on a newly created file and directory without changing existing permissions.
