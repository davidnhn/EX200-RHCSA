# EX07 — Reprise de la plateforme Cuivre

Several symptoms affect the Cuivre platform. Record intermediate observations, restore required functions and keep existing data.

**180 minutes · 300 points.** Work manually on the assigned target. [Candidate topology](topology.md)

Inputs /srv/ex200-exam-input/EX07, work /var/lib/ex200-work/EX07. Use local documentation. Hand in before the control reboot, except for boot tasks explicitly required during the attempt. Arrange intermediate evidence with the observer. The final persistence check occurs without intervention.

## Approved storage plan

The two 8 GiB VDI media are identified by role, medium, port and by-id. Wait for authorization before any write. Change only the partitions involved in the stated tasks. A temporary B3, when required, is 512 MiB. The keep partition is ext4. Exchange is VFAT, data is XFS. The A1 witness is witness.txt and the starting LV work, when present, is 512 MiB with witness.txt.

| Partition | MiB | Role |
| --- | ---: | --- |
| A1 | 960 | keep |
| A2 | 416 | exchange |
| A3 | 1152 | data |
| A4 | 480 | swap |
| B1 | 4096 | pv1 |
| B2 | 1024 | pv2 |

## EX07-T01 — Essential tools

### EX07-C01 — Shell session (9 pts)

In /var/lib/ex200-work/EX07, create shell.txt with one line, “EX07 session”, ending with a newline.

### EX07-C02 — Extract incidents (9 pts)

Write the lines from /srv/ex200-exam-input/EX07/events.log whose level is ERROR to /var/lib/ex200-work/EX07/errors.txt, in order and without changing them. Fields are separated by a space.

### EX07-C03 — Switch user (9 pts)

At the multi-user console, switch into a session as operator07 and show its UID, primary group and home directory. The observer records the switch. Perform this after creating the account required by the identities task.

### EX07-C04 — Organize files (9 pts)

Move /var/lib/ex200-work/EX07/incoming.txt to /var/lib/ex200-work/EX07/outgoing.txt without overwriting other data or changing the contents. The original path must disappear.

### EX07-C05 — Set standard permissions (8 pts)

Make /var/lib/ex200-work/EX07/access.txt readable and writable by its owner, readable by its group and inaccessible to others. Its final mode is 0640.

## EX07-T02 — Software

### EX07-C06 — Configure an RPM repository (8 pts)

Configure enabled ex200-ex07 in /etc/yum.repos.d/EX07.repo at http://10.200.20.10/lab/rpm/base, using the approved /etc/pki/rpm-gpg/RPM-GPG-KEY-ex200 key. Require signatures on both packages and metadata.

### EX07-C07 — Configure the Flatpak source (8 pts)

Make the system remote ex200-ex07 available from http://10.200.20.10/lab/flatpak/v1. It must use only the lab’s approved key and keep signature checking enabled.

## EX07-T03 — Shell scripting

### EX07-C08 — Check a threshold (8 pts)

Write /var/lib/ex200-work/EX07/check.sh. Take two nonnegative decimal arguments, measurement then threshold. Print OK when the threshold is met, otherwise LOW, on one line. Invalid calls return 64 with no standard output.

### EX07-C09 — Use command output (8 pts)

Write /var/lib/ex200-work/EX07/lines.sh. One argument names a text file. Consume the count from a system command and print only the number of newline characters and a newline. For an invalid call, missing file or command failure, return 64 with empty stdout.

## EX07-T04 — Operating systems

### EX07-C10 — Clean shutdown and boot (8 pts)

Use the console to shut down exam01 normally, confirm power-off in VirtualBox, then start it. Record the identities and show two distinct boots. Observe transient activities before the shutdown.

### EX07-C11 — Recover access (8 pts)

On an authorized disposable clone of exam01 separate from the attempt, recover the assigned fictitious account at the console. Demonstrate normal access and SELinux enforcing after recovery, then restore the clone.

### EX07-C12 — Adjust scheduling priority (8 pts)

Set the session CPU worker’s nice value to 12 before stopping it. Record the worker identity and effective value while it is running.

### EX07-C13 — Locate a log event (8 pts)

Locate “EX07 diagnostic” from identifier EX07-diag in the current boot. Show its priority and timestamp to the grader.

### EX07-C14 — Network status service (8 pts)

Make ex200-ex07-status.service active and reachable on exam01 TCP port 18407. GET /status.txt returns “EX07 status” with a newline. Demonstrate an observable stop and start.

## EX07-T05 — Local storage

### EX07-C15 — Partition GPT disks (8 pts)

On the two qualified VDI media only, deliver the numbered GPT partitions in the storage plan. Verify types and MiB alignment.

### EX07-C16 — Remove the temporary partition (8 pts)

Remove an empty temporary partition from the session and record its absence.

### EX07-C17 — Build the volume group (8 pts)

Group ex200-ex07 contains exactly the inventoried B1 and B2. Verify the group after reboot.

### EX07-C18 — Record addition of B2 (8 pts)

Record B1 and B2 identities before and after B2 is added and the stable group identity.

### EX07-C19 — Persistent local mount (8 pts)

Mount the ext4 filesystem on A1 by its filesystem UUID at /mnt/ex200-ex07-keep with nodev,nosuid. Preserve other fstab entries and establish this mount automatically after reboot.

## EX07-T06 — File systems

### EX07-C20 — Use three filesystem types (8 pts)

Deliver VFAT on A2, ext4 on A1 and XFS on A3. Use /mnt/ex200-ex07-exchange, /mnt/ex200-ex07-keep and /mnt/ex200-ex07-data with rw,nodev,nosuid.

### EX07-C21 — Test the mount lifecycle (8 pts)

Observe a read, write and controlled unmount, then restore the acceptance mounts.

### EX07-C22 — Grow the LV and ext4 (8 pts)

Extend work LV in ex200-ex07 to 1920 MiB and its ext4 filesystem to the available size. Preserve the initial /mnt/ex200-ex07-lv/witness.txt, mount with nodev,nosuid, and verify integrity, capacity and availability after reboot. Have the identities, size and witness checksum recorded before extending.

## EX07-T07 — Maintenance

### EX07-C23 — One-time job (8 pts)

Schedule one write as exam-candidate to /var/lib/ex200-work/EX07/at.txt containing “EX07 at”. Show the queue ID before its due time and the actual event after it runs.

### EX07-C24 — Recurring cron job (8 pts)

Schedule a once-per-minute cron job as exam-candidate that writes “EX07 cron” to /var/lib/ex200-work/EX07/cron.txt. Correlate the crontab, launcher journal and two occurrences. Observe it after reboot.

### EX07-C25 — systemd timer (8 pts)

Make ex200-ex07-report.timer active and enabled at boot. Its matching service writes “EX07 timer” to the journal. Run every UTC minute at second 17.

### EX07-C26 — Set the persistent target (8 pts)

Set multi-user.target as the default. Show its configured state and reach this target after a normal reboot.

### EX07-C27 — Install from local files (8 pts)

Install ex200-charlie-agent 1.0-1 and its signed dependency from provided local files. Retain the transaction plan and history ID before and after.

### EX07-C28 — Update from a signed repository (8 pts)

Update ex200-charlie-agent to 2.0-1 from the session’s signed HTTP repository and record the transaction origin. The RPM database must retain that version. Record the DNF transaction ID and the ex200-ex07-updates origin.

### EX07-C29 — Separate CDN session (8 pts)

Outside the timed attempt and exam network, complete the CDN supplement on the subscription-authorized VM only. The observer verifies version and origin. With no subscription, this criterion remains unevaluated.

## EX07-T08 — Networking

### EX07-C30 — Persistent network profile (8 pts)

Deliver active profile ex200-ex07 on the only inventoried adapter. Addresses 10.200.20.21/24 and fd52:4853:4100:20::21/64, manual addressing and autoconnect. No gateway or external route. Verify after reboot.

### EX07-C31 — Restrict both source families (8 pts)

exam01 SSH port 22 accepts server02 and denies infra01 over both IPv4 and IPv6. Correlate the outcomes with source routing, the real service and effective firewalld policy. Repeat after reboot.

## EX07-T09 — Users and groups

### EX07-C32 — Local account lifecycle (8 pts)

Deliver operator07, UID 46017, with /bin/bash and home /home/operator07. Remove obsolete-07 and preserve all other accounts.

### EX07-C33 — Bounded delegation (8 pts)

Allow operator07 to run “/usr/bin/systemctl --no-pager status sshd.service” with sudo. Deny sudo execution of /usr/bin/id. Preserve existing delegations. Limit this identity to groups operator07 and this single sudo rule.

## EX07-T10 — Security

### EX07-C34 — Creation mask (8 pts)

In a new exam-candidate login session, the default umask is 0027. Verify it on a newly created file and directory without changing existing permissions.

### EX07-C35 — SSH key authentication (8 pts)

From server02, reach exam-candidate with the approved exercise key and a console-verified host fingerprint. An unrelated key must be refused without password fallback in both families.

### EX07-C36 — Identify contexts (8 pts)

Identify the real Apache process domain httpd_t and type httpd_sys_content_t on /srv/ex200-ex07-web/probe.txt. Preserve evidence linking the process and file to this exercise.

### EX07-C37 — Restricted reverse proxy (8 pts)

On port 18207, /relay/probe.txt must proxy only the “EX07 backend” fixture on infra01. Persist the specific relay boolean. Keep broad network connection permission off and /holdback.txt unavailable (HTTP 403).
