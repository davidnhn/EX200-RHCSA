# EX06 — Extension de l’entrepôt Brume

The Brume server already collects records. Extend capacity, adapt services and preserve existing records without unnecessary interruption.

**180 minutes · 300 points.** Work manually on the assigned target. [Candidate topology](topology.md)

Inputs /srv/ex200-exam-input/EX06, work /var/lib/ex200-work/EX06. Use local documentation. Hand in before the control reboot, except for boot tasks explicitly required during the attempt. Arrange intermediate evidence with the observer. The final persistence check occurs without intervention.

## Approved storage plan

The two 8 GiB VDI media are identified by role, medium, port and by-id. Wait for authorization before any write. Change only the partitions involved in the stated tasks. A temporary B3, when required, is 512 MiB. The keep partition is ext4. Exchange is VFAT, data is XFS. The A1 witness is witness.txt and the starting LV work, when present, is 512 MiB with witness.txt.

| Partition | MiB | Role |
| --- | ---: | --- |
| A1 | 896 | keep |
| A2 | 384 | exchange |
| A3 | 1088 | data |
| A4 | 448 | swap |
| B1 | 4096 | pv1 |
| B2 | 1024 | pv2 |

## EX06-T01 — Essential tools

### EX06-C01 — Capture output (9 pts)

Save standard output containing all of /srv/ex200-exam-input/EX06/source.txt to /var/lib/ex200-work/EX06/redirected.txt. Preserve the bytes and keep the source.

### EX06-C02 — Extract incidents (9 pts)

Write the lines from /srv/ex200-exam-input/EX06/events.log whose level is ERROR to /var/lib/ex200-work/EX06/errors.txt, in order and without changing them. Fields are separated by a space.

### EX06-C03 — Switch user (9 pts)

At the multi-user console, switch into a session as operator06 and show its UID, primary group and home directory. The observer records the switch.

### EX06-C04 — Edit a text file (9 pts)

Create /var/lib/ex200-work/EX06/notice.txt with the line “EX06 admissible” and its final newline.

### EX06-C05 — Create links (9 pts)

In /var/lib/ex200-work/EX06, retain links-source.txt. Create links-hard as its hard link and links-symbolic as a relative symbolic link whose target is exactly links-source.txt.

### EX06-C06 — Use system documentation (9 pts)

Find an applicable offline reference in man, info and /usr/share/doc. Explain a file verification option and demonstrate its effect during the session.

## EX06-T02 — Software

### EX06-C07 — Manage the exercise package (9 pts)

Install ex200-bravo-agent version 1.0-1 from the session’s signed sources and remove ex200-bravo-obsolete if present. Retain all required dependencies.

### EX06-C08 — Deploy a Flatpak application (9 pts)

Make org.example.Ex200.Checklist and its runtime available in system scope. Remove org.example.Ex200.Inventory from that scope and observe a launch of the retained application.

## EX06-T03 — Shell scripting

### EX06-C09 — Iterate through values (9 pts)

Write /var/lib/ex200-work/EX06/sum.sh. One argument names a file of nonnegative decimals, one per line. Print their sum on one line, including a final line without a newline. Missing or invalid input returns 64 and no standard output.

### EX06-C10 — Use command output (9 pts)

Write /var/lib/ex200-work/EX06/lines.sh. One argument names a text file. Consume the count from a system command and print only the number of newline characters and a newline. For an invalid call, missing file or command failure, return 64 with empty stdout.

## EX06-T04 — Operating systems

### EX06-C11 — One-time boot target (9 pts)

At the console, demonstrate one boot into rescue.target and then return to the normal target. Record the configured default before and after. Use the dedicated snapshot only.

### EX06-C12 — Adjust scheduling priority (9 pts)

Set the session CPU worker’s nice value to 12 before stopping it. Record the worker identity and effective value while it is running.

### EX06-C13 — Locate a log event (9 pts)

Locate “EX06 diagnostic” from identifier EX06-diag in the current boot. Show its priority and timestamp to the grader.

### EX06-C14 — Network status service (9 pts)

Make ex200-ex06-status.service active and reachable on exam01 TCP port 18406. GET /status.txt returns “EX06 status” with a newline. Demonstrate an observable stop and start.

## EX06-T05 — Local storage

### EX06-C15 — Manage physical volumes (9 pts)

The designated B1 and B2 partitions are two PVs with distinct identities.

### EX06-C16 — Create and remove a temporary PV (9 pts)

In a separate snapshot exercise, create and remove empty temporary PV B3 outside any VG and show that its PV signature is gone.

### EX06-C17 — Manage logical volumes (9 pts)

Deliver linear LV work of 1792 MiB in ex200-ex06.

### EX06-C18 — Create and remove a temporary LV (9 pts)

Demonstrate creation and removal of an empty temporary LV in the same group without affecting in-use volumes.

### EX06-C19 — Add storage and swap safely (9 pts)

Add swap on A4 and verify it is active after reboot. Verify the A1 witness at /mnt/ex200-ex06-keep. Preserve the initial witness throughout the changes.

## EX06-T06 — File systems

### EX06-C20 — Use an NFS export (9 pts)

Mount 10.200.20.10:/srv/ex200-nfs/ex06 at /mnt/ex200-ex06-nfs using NFSv4.2, hard,nodev,nosuid. Read the “EX06 export” witness. Observe the unmount, then restore the view for grading.

### EX06-C21 — Grow the LV and ext4 (9 pts)

Extend work LV in ex200-ex06 to 1792 MiB and its ext4 filesystem to the available size. Preserve the initial /mnt/ex200-ex06-lv/witness.txt, mount with nodev,nosuid, and verify integrity, capacity and availability after reboot. Have the identities, size and witness checksum recorded before extending.

## EX06-T07 — Maintenance

### EX06-C22 — Automatic check service (9 pts)

Enable ex200-ex06-check.service at boot. Its successful run produces /var/lib/ex200-work/EX06/ready.txt containing “EX06 ready”. Stop and start it during the session, then confirm the effect after reboot.

### EX06-C23 — Synchronize within the isolated network (9 pts)

Configure Chrony to select 10.200.20.10, the lab’s stratum-10 source. The client must synchronize at stratum 11 with a recent sample after reboot.

### EX06-C24 — Install from local files (9 pts)

Install ex200-charlie-agent 1.0-1 and its signed dependency from provided local files. Retain the transaction plan and history ID before and after.

### EX06-C25 — Update from a signed repository (9 pts)

Update ex200-charlie-agent to 2.0-1 from the session’s signed HTTP repository and record the transaction origin. The RPM database must retain that version. Record the DNF transaction ID and the ex200-ex06-updates origin.

### EX06-C26 — Separate CDN session (9 pts)

Outside the timed attempt and exam network, complete the CDN supplement on the subscription-authorized VM only. The observer verifies version and origin. With no subscription, this criterion remains unevaluated.

## EX06-T08 — Networking

### EX06-C27 — Host name resolution (9 pts)

Set the static name ex06.lab.test. infra01 DNS, the configured resolver and NSS must return the exam addresses. No local hosts entry may mask this name. Observe after reboot.

### EX06-C28 — Restrict both source families (9 pts)

exam01 SSH port 22 accepts server02 and denies infra01 over both IPv4 and IPv6. Correlate the outcomes with source routing, the real service and effective firewalld policy. Repeat after reboot.

## EX06-T09 — Users and groups

### EX06-C29 — Password aging (8 pts)

Configure an active lab password for operator06, with minimum 1 day, maximum 60 and 7 days warning. Keep the password private.

### EX06-C30 — Bounded delegation (8 pts)

Allow operator06 to run “/usr/bin/systemctl --no-pager status sshd.service” with sudo. Deny sudo execution of /usr/bin/id. Preserve existing delegations. Limit this identity to groups operator06 and this single sudo rule.

## EX06-T10 — Security

### EX06-C31 — Creation mask (8 pts)

In a new exam-candidate login session, the default umask is 0027. Verify it on a newly created file and directory without changing existing permissions.

### EX06-C32 — Enforcing and permissive modes (4 pts)

Observe the controlled permissive transition and the immediate return to enforcing on the authorized snapshot. Both the current mode and the next-boot configuration must be enforcing.

### EX06-C33 — Restore the path context (8 pts)

Restore the expected httpd_sys_content_t context of /srv/ex200-ex06-web/probe.txt. The effective path policy must match the real type after reboot.

### EX06-C34 — Restricted reverse proxy (8 pts)

On port 18206, /relay/probe.txt must proxy only the “EX06 backend” fixture on infra01. Persist the specific relay boolean. Keep broad network connection permission off and /holdback.txt unavailable (HTTP 403).

### EX06-C35 — Observe temporary permissive mode (4 pts)

At the isolated VM console with the assessor, briefly observe permissive mode and restore enforcing in the same boot. Record both readings with their times and boot ID. Complete web tests in enforcing mode.
