# EX05 — Nouveau serveur Amarante

A new server is due to host the Amarante teams. Bring up access, storage and the portal on the new machine.

**180 minutes · 300 points.** Work manually on the assigned target. [Candidate topology](topology.md)

Inputs /srv/ex200-exam-input/EX05, work /var/lib/ex200-work/EX05. Use local documentation. Hand in before the control reboot, except for boot tasks explicitly required during the attempt. Arrange intermediate evidence with the observer. The final persistence check occurs without intervention.

## Approved storage plan

The two 8 GiB VDI media are identified by role, medium, port and by-id. Wait for authorization before any write. Change only the partitions involved in the stated tasks. A temporary B3, when required, is 512 MiB. The keep partition is ext4. Exchange is VFAT, data is XFS. The A1 witness is witness.txt and the starting LV work, when present, is 512 MiB with witness.txt.

| Partition | MiB | Role |
| --- | ---: | --- |
| A1 | 832 | keep |
| A2 | 352 | exchange |
| A3 | 1024 | data |
| A4 | 416 | swap |
| B1 | 4096 | pv1 |
| B2 | 1024 | pv2 |

## EX05-T01 — Essential tools

### EX05-C01 — Shell session (8 pts)

In /var/lib/ex200-work/EX05, create shell.txt with one line, “EX05 session”, ending with a newline.

### EX05-C02 — Remote session (8 pts)

Open a real session from server02 to exam01 as exam-candidate. Confirm the host fingerprint at the console before connecting. Show the resulting name and UID.

### EX05-C03 — Package files (8 pts)

Create /var/lib/ex200-work/EX05/backup.tar.gz using gzip compression. Include exactly source.txt and events.log from /srv/ex200-exam-input/EX05, as plain member names with their bytes intact.

### EX05-C04 — Organize files (8 pts)

Move /var/lib/ex200-work/EX05/incoming.txt to /var/lib/ex200-work/EX05/outgoing.txt without overwriting other data or changing the contents. The original path must disappear.

### EX05-C05 — Set standard permissions (8 pts)

Make /var/lib/ex200-work/EX05/access.txt readable and writable by its owner, readable by its group and inaccessible to others. Its final mode is 0640.

## EX05-T02 — Software

### EX05-C06 — Configure an RPM repository (8 pts)

Configure enabled ex200-ex05 in /etc/yum.repos.d/EX05.repo at http://10.200.20.10/lab/rpm/base, using the approved /etc/pki/rpm-gpg/RPM-GPG-KEY-ex200 key. Require signatures on both packages and metadata.

### EX05-C07 — Configure the Flatpak source (8 pts)

Make the system remote ex200-ex05 available from http://10.200.20.10/lab/flatpak/v1. It must use only the lab’s approved key and keep signature checking enabled.

## EX05-T03 — Shell scripting

### EX05-C08 — Check a threshold (8 pts)

Write /var/lib/ex200-work/EX05/check.sh. Take two nonnegative decimal arguments, measurement then threshold. Print OK when the threshold is met, otherwise LOW, on one line. Invalid calls return 64 with no standard output.

### EX05-C09 — Preserve arguments (8 pts)

Write /var/lib/ex200-work/EX05/enumerate.sh. For one or more arguments, print each argument without changing spaces as number:value, one per line from 1. With no arguments return 64 and emit no standard output.

## EX05-T04 — Operating systems

### EX05-C10 — Clean shutdown and boot (8 pts)

Use the console to shut down exam01 normally, confirm power-off in VirtualBox, then start it. Record the identities and show two distinct boots. Observe transient activities before the shutdown.

### EX05-C11 — Identify and stop a workload (8 pts)

As the ordinary user, identify and stop only the bounded worker started by the observer. Record PID, UID, start tick and resource use. Show that the control worker remains.

### EX05-C12 — Apply a TuneD profile (8 pts)

Apply virtual-guest and verify its settings on the guest. The profile must remain effective after reboot.

### EX05-C13 — Preserve the journal (8 pts)

Make the journal persistent and record “EX05 cycle” under EX05-cycle before submission. The same event must remain visible in the preceding boot without re-emitting it.

### EX05-C14 — Transfer to the peer (7 pts)

Transfer /srv/ex200-exam-input/EX05/source.txt from exam01 to the learner account on server02 as EX05-received.txt. Confirm the SSH fingerprint independently and obtain the same SHA-256 on the peer.

## EX05-T05 — Local storage

### EX05-C15 — Partition GPT disks (7 pts)

On the two qualified VDI media only, deliver the numbered GPT partitions in the storage plan. Verify types and MiB alignment.

### EX05-C16 — Remove the temporary partition (7 pts)

Remove an empty temporary partition from the session and record its absence.

### EX05-C17 — Build the volume group (7 pts)

Group ex200-ex05 contains exactly the inventoried B1 and B2. Verify the group after reboot.

### EX05-C18 — Record addition of B2 (7 pts)

Record B1 and B2 identities before and after B2 is added and the stable group identity.

### EX05-C19 — Persistent local mount (7 pts)

Mount the ext4 filesystem on A1 by its filesystem UUID at /mnt/ex200-ex05-keep with nodev,nosuid. Preserve other fstab entries and establish this mount automatically after reboot.

## EX05-T06 — File systems

### EX05-C20 — Use three filesystem types (7 pts)

Deliver VFAT on A2, ext4 on A1 and XFS on A3. Use /mnt/ex200-ex05-exchange, /mnt/ex200-ex05-keep and /mnt/ex200-ex05-data with rw,nodev,nosuid.

### EX05-C21 — Test the mount lifecycle (7 pts)

Observe a read, write and controlled unmount, then restore the acceptance mounts.

### EX05-C22 — Automount the export (7 pts)

Provide 10.200.20.10:/srv/ex200-nfs/ex05 via an indirect map at /mnt/ex200-ex05-auto/share, using NFSv4.2, hard,nodev,nosuid. Observe triggering and expiration, then a new access to the witness. Repeat after reboot. Set the map expiry timeout to 30 seconds.

### EX05-C23 — Restore team access (7 pts)

In /var/lib/ex200-work/EX05, make shared a directory of group atelier05 (GID 46105) with mode 2770. A member must have write access and an unrelated account must be denied.

### EX05-C24 — Verify effective access (7 pts)

A member must be able to write in shared and an unrelated account must be denied.

## EX05-T07 — Maintenance

### EX05-C25 — One-time job (7 pts)

Schedule one write as exam-candidate to /var/lib/ex200-work/EX05/at.txt containing “EX05 at”. Show the queue ID before its due time and the actual event after it runs.

### EX05-C26 — Recurring cron job (7 pts)

Schedule a once-per-minute cron job as exam-candidate that writes “EX05 cron” to /var/lib/ex200-work/EX05/cron.txt. Correlate the crontab, launcher journal and two occurrences. Observe it after reboot.

### EX05-C27 — systemd timer (7 pts)

Make ex200-ex05-report.timer active and enabled at boot. Its matching service writes “EX05 timer” to the journal. Run every UTC minute at second 15.

### EX05-C28 — Set the persistent target (7 pts)

Set multi-user.target as the default. Show its configured state and reach this target after a normal reboot.

### EX05-C29 — Install from local files (7 pts)

Install ex200-charlie-agent 1.0-1 and its signed dependency from provided local files. Retain the transaction plan and history ID before and after.

### EX05-C30 — Update from a signed repository (7 pts)

Update ex200-charlie-agent to 2.0-1 from the session’s signed HTTP repository and record the transaction origin. The RPM database must retain that version. Record the DNF transaction ID and the ex200-ex05-updates origin.

### EX05-C31 — Separate CDN session (7 pts)

Outside the timed attempt and exam network, complete the CDN supplement on the subscription-authorized VM only. The observer verifies version and origin. With no subscription, this criterion remains unevaluated.

### EX05-C32 — Change a kernel argument (7 pts)

Set ex200.intent=ex05 in the persistent entry of the boot kernel and show it on the actual kernel command line after reboot. Preserve the approved default and rollback path.

## EX05-T08 — Networking

### EX05-C33 — Persistent network profile (7 pts)

Deliver active profile ex200-ex05 on the only inventoried adapter. Addresses 10.200.20.21/24 and fd52:4853:4100:20::21/64, manual addressing and autoconnect. No gateway or external route. Verify after reboot.

### EX05-C34 — Enable SSH at boot (7 pts)

Make sshd.service active and enabled at boot on exam01.

### EX05-C35 — SSH peer availability (7 pts)

From server02, verify an exam01 SSH banner over IPv4 and IPv6, including after reboot.

## EX05-T09 — Users and groups

### EX05-C36 — Local account lifecycle (7 pts)

Deliver operator05, UID 46015, with /bin/bash and home /home/operator05. Remove obsolete-05 and preserve all other accounts.

### EX05-C37 — Team group (7 pts)

Deliver atelier05, GID 46105, with operator05 as its only declared supplementary member. Preserve all other groups.

## EX05-T10 — Security

### EX05-C38 — Dedicated web opening (7 pts)

In zone ex200-ex05 on the sole internal adapter, allow TCP 18205 at runtime and permanently. Preserve the exercise SSH restrictions when assessed, and leave other zones intact.

### EX05-C39 — SSH key authentication (7 pts)

From server02, reach exam-candidate with the approved exercise key and a console-verified host fingerprint. An unrelated key must be refused without password fallback in both families.

### EX05-C40 — Identify contexts (7 pts)

Identify the real Apache process domain httpd_t and type httpd_sys_content_t on /srv/ex200-ex05-web/probe.txt. Preserve evidence linking the process and file to this exercise.

### EX05-C41 — Confined Apache port (7 pts)

Publish /probe.txt on exam01 TCP port 18205 using real Apache in enforcing mode. Assign that port locally to http_port_t. The expected response is “EX05 web” with a newline and must survive reboot.
