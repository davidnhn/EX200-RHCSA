# EX08 — Passation du site Dune

Take over the Dune site after handover. Verify the witnesses, complete service acceptance and collect delivery evidence.

**180 minutes · 300 points.** Work manually on the assigned target. [Candidate topology](topology.md)

Inputs /srv/ex200-exam-input/EX08, work /var/lib/ex200-work/EX08. Use local documentation. Hand in before the control reboot, except for boot tasks explicitly required during the attempt. Arrange intermediate evidence with the observer. The final persistence check occurs without intervention.

## Approved storage plan

The two 8 GiB VDI media are identified by role, medium, port and by-id. Wait for authorization before any write. Change only the partitions involved in the stated tasks. A temporary B3, when required, is 512 MiB. The keep partition is ext4. Exchange is VFAT, data is XFS. The A1 witness is witness.txt and the starting LV work, when present, is 512 MiB with witness.txt.

| Partition | MiB | Role |
| --- | ---: | --- |
| A1 | 1024 | keep |
| A2 | 448 | exchange |
| A3 | 1216 | data |
| A4 | 512 | swap |
| B1 | 4096 | pv1 |
| B2 | 1024 | pv2 |

## EX08-T01 — Essential tools

### EX08-C01 — Capture output (8 pts)

Save standard output containing all of /srv/ex200-exam-input/EX08/source.txt to /var/lib/ex200-work/EX08/redirected.txt. Preserve the bytes and keep the source.

### EX08-C02 — Remote session (8 pts)

Open a real session from server02 to exam01 as exam-candidate. Confirm the host fingerprint at the console before connecting. Show the resulting name and UID.

### EX08-C03 — Package files (8 pts)

Create /var/lib/ex200-work/EX08/backup.tar.bz2 using bzip2 compression. Include exactly source.txt and events.log from /srv/ex200-exam-input/EX08, as plain member names with their bytes intact.

### EX08-C04 — Edit a text file (8 pts)

Create /var/lib/ex200-work/EX08/notice.txt with the line “EX08 admissible” and its final newline.

### EX08-C05 — Create links (8 pts)

In /var/lib/ex200-work/EX08, retain links-source.txt. Create links-hard as its hard link and links-symbolic as a relative symbolic link whose target is exactly links-source.txt.

### EX08-C06 — Use system documentation (8 pts)

Find an applicable offline reference in man, info and /usr/share/doc. Explain a file verification option and demonstrate its effect during the session.

## EX08-T02 — Software

### EX08-C07 — Manage the exercise package (8 pts)

Install ex200-charlie-agent version 1.0-1 from the session’s signed sources and remove ex200-charlie-obsolete if present. Retain all required dependencies.

### EX08-C08 — Deploy a Flatpak application (8 pts)

Make org.example.Ex200.Checklist and its runtime available in system scope. Remove org.example.Ex200.Inventory from that scope and observe a launch of the retained application.

## EX08-T03 — Shell scripting

### EX08-C09 — Iterate through values (8 pts)

Write /var/lib/ex200-work/EX08/sum.sh. One argument names a file of nonnegative decimals, one per line. Print their sum on one line, including a final line without a newline. Missing or invalid input returns 64 and no standard output.

### EX08-C10 — Preserve arguments (8 pts)

Write /var/lib/ex200-work/EX08/enumerate.sh. For one or more arguments, print each argument without changing spaces as number:value, one per line from 1. With no arguments return 64 and emit no standard output.

## EX08-T04 — Operating systems

### EX08-C11 — One-time boot target (8 pts)

At the console, demonstrate one boot into rescue.target and then return to the normal target. Record the configured default before and after. Use the dedicated snapshot only.

### EX08-C12 — Identify and stop a workload (8 pts)

As the ordinary user, identify and stop only the bounded worker started by the observer. Record PID, UID, start tick and resource use. Show that the control worker remains.

### EX08-C13 — Apply a TuneD profile (8 pts)

Apply virtual-guest and verify its settings on the guest. The profile must remain effective after reboot.

### EX08-C14 — Preserve the journal (8 pts)

Make the journal persistent and record “EX08 cycle” under EX08-cycle before submission. The same event must remain visible in the preceding boot without re-emitting it.

### EX08-C15 — Transfer to the peer (8 pts)

Transfer /srv/ex200-exam-input/EX08/source.txt from exam01 to the learner account on server02 as EX08-received.txt. Confirm the SSH fingerprint independently and obtain the same SHA-256 on the peer.

## EX08-T05 — Local storage

### EX08-C16 — Manage physical volumes (8 pts)

The designated B1 and B2 partitions are two PVs with distinct identities.

### EX08-C17 — Create and remove a temporary PV (8 pts)

In a separate snapshot exercise, create and remove empty temporary PV B3 outside any VG and show that its PV signature is gone.

### EX08-C18 — Manage logical volumes (8 pts)

Deliver linear LV work of 2048 MiB in ex200-ex08.

### EX08-C19 — Create and remove a temporary LV (8 pts)

Demonstrate creation and removal of an empty temporary LV in the same group without affecting in-use volumes.

### EX08-C20 — Add storage and swap safely (8 pts)

Add swap on A4 and verify it is active after reboot. Verify the A1 witness at /mnt/ex200-ex08-keep. Preserve the initial witness throughout the changes.

## EX08-T06 — File systems

### EX08-C21 — Use an NFS export (8 pts)

Mount 10.200.20.10:/srv/ex200-nfs/ex08 at /mnt/ex200-ex08-nfs using NFSv4.2, hard,nodev,nosuid. Read the “EX08 export” witness. Observe the unmount, then restore the view for grading.

### EX08-C22 — Automount the export (8 pts)

Provide 10.200.20.10:/srv/ex200-nfs/ex08 via an indirect map at /mnt/ex200-ex08-auto/share, using NFSv4.2, hard,nodev,nosuid. Observe triggering and expiration, then a new access to the witness. Repeat after reboot. Set the map expiry timeout to 30 seconds.

### EX08-C23 — Restore team access (8 pts)

In /var/lib/ex200-work/EX08, make shared a directory of group atelier08 (GID 46108) with mode 2770. A member must have write access and an unrelated account must be denied.

### EX08-C24 — Verify effective access (8 pts)

A member must be able to write in shared and an unrelated account must be denied.

## EX08-T07 — Maintenance

### EX08-C25 — Automatic check service (8 pts)

Enable ex200-ex08-check.service at boot. Its successful run produces /var/lib/ex200-work/EX08/ready.txt containing “EX08 ready”. Stop and start it during the session, then confirm the effect after reboot.

### EX08-C26 — Synchronize within the isolated network (8 pts)

Configure Chrony to select 10.200.20.10, the lab’s stratum-10 source. The client must synchronize at stratum 11 with a recent sample after reboot.

### EX08-C27 — Install from local files (8 pts)

Install ex200-alpha-agent 1.0-1 and its signed dependency from provided local files. Retain the transaction plan and history ID before and after.

### EX08-C28 — Update from a signed repository (7 pts)

Update ex200-alpha-agent to 2.0-1 from the session’s signed HTTP repository and record the transaction origin. The RPM database must retain that version. Record the DNF transaction ID and the ex200-ex08-updates origin.

### EX08-C29 — Separate CDN session (7 pts)

Outside the timed attempt and exam network, complete the CDN supplement on the subscription-authorized VM only. The observer verifies version and origin. With no subscription, this criterion remains unevaluated.

### EX08-C30 — Change a kernel argument (7 pts)

Set ex200.intent=ex08 in the persistent entry of the boot kernel and show it on the actual kernel command line after reboot. Preserve the approved default and rollback path.

## EX08-T08 — Networking

### EX08-C31 — Host name resolution (7 pts)

Set the static name ex08.lab.test. infra01 DNS, the configured resolver and NSS must return the exam addresses. No local hosts entry may mask this name. Observe after reboot.

### EX08-C32 — Enable SSH at boot (7 pts)

Make sshd.service active and enabled at boot on exam01.

### EX08-C33 — SSH peer availability (7 pts)

From server02, verify an exam01 SSH banner over IPv4 and IPv6, including after reboot.

## EX08-T09 — Users and groups

### EX08-C34 — Password aging (7 pts)

Configure an active lab password for operator08, with minimum 1 day, maximum 60 and 7 days warning. Keep the password private.

### EX08-C35 — Team group (7 pts)

Deliver atelier08, GID 46108, with operator08 as its only declared supplementary member. Preserve all other groups.

## EX08-T10 — Security

### EX08-C36 — Dedicated web opening (7 pts)

In zone ex200-ex08 on the sole internal adapter, allow TCP 18208 at runtime and permanently. Preserve the exercise SSH restrictions when assessed, and leave other zones intact.

### EX08-C37 — Enforcing and permissive modes (4 pts)

Observe the controlled permissive transition and the immediate return to enforcing on the authorized snapshot. Both the current mode and the next-boot configuration must be enforcing.

### EX08-C38 — Restore the path context (7 pts)

Restore the expected httpd_sys_content_t context of /srv/ex200-ex08-web/probe.txt. The effective path policy must match the real type after reboot.

### EX08-C39 — Confined Apache port (7 pts)

Publish /probe.txt on exam01 TCP port 18208 using real Apache in enforcing mode. Assign that port locally to http_port_t. The expected response is “EX08 web” with a newline and must survive reboot.

### EX08-C40 — Observe temporary permissive mode (3 pts)

At the isolated VM console with the assessor, briefly observe permissive mode and restore enforcing in the same boot. Record both readings with their times and boot ID. Complete web tests in enforcing mode.
