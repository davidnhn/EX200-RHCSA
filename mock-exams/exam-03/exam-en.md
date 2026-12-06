# EX03 — Mercury production storage

Mercury is adding capacity to the server that holds its records. Preserve the initial data and make the new capacity and export available.

**90 minutes · 300 points.** Perform the tasks manually on the assigned target. [Candidate topology](topology.md)

Inputs /srv/ex200-exam-input/EX03, work directory /var/lib/ex200-work/EX03. Use local product documentation. Submit before the persistence reboot, except for boot tasks explicitly performed during the attempt. Record intermediate observations with the grader. Perform explicitly requested peer accesses only from the assigned guests. Persistent results must be observable after reboot without intervention.

## Approved storage layout

Bring both dedicated VDI media into compliance with the complete layout. The 8 GiB A and B media are identified by role, medium, port and by-id in the private inventory. Obtain confirmation before writes. If required, temporary PV partition B3 is 512 MiB in the separate session.

| Partition | Mio / MiB | Rôle / Role |
| --- | ---: | --- |
| A1 | 704 | keep |
| A2 | 288 | exchange |
| A3 | 896 | data |
| A4 | 352 | swap |
| B1 | 4096 | pv1 |
| B2 | 1024 | pv2 |

Use GPT Microsoft Basic for exchange, Linux FS for keep and data, swap for swap, and Linux LVM for pv1 and pv2. Mount points are /mnt/ex200-ex03-keep, /mnt/ex200-ex03-exchange, /mnt/ex200-ex03-data and /mnt/ex200-ex03-lv. A work LV being grown starts at 512 MiB and receives volume-witness.txt as witness.txt before growth. The preserved A1 file is named witness.txt.

## EX03-T05 — Local storage

### EX03-C01 — Partition GPT disks (18 pts)

On the two qualified VDI media only, deliver the numbered GPT partitions in the storage plan. Verify types and MiB alignment.

### EX03-C02 — Remove the temporary partition (18 pts)

Remove an empty temporary partition from the session and record its absence.

### EX03-C03 — Manage physical volumes (18 pts)

The designated B1 and B2 partitions are two PVs with distinct identities.

### EX03-C04 — Create and remove a temporary PV (18 pts)

In a separate snapshot exercise, create and remove empty temporary PV B3 outside any VG and show that its PV signature is gone.

### EX03-C05 — Build the volume group (18 pts)

Group ex200-ex03 contains exactly the inventoried B1 and B2. Verify the group after reboot.

### EX03-C06 — Record addition of B2 (18 pts)

Record B1 and B2 identities before and after B2 is added and the stable group identity.

### EX03-C07 — Manage logical volumes (18 pts)

Deliver linear LV work of 1408 MiB in ex200-ex03.

### EX03-C08 — Create and remove a temporary LV (18 pts)

Demonstrate creation and removal of an empty temporary LV in the same group without affecting in-use volumes.

### EX03-C09 — Persistent local mount (18 pts)

Mount the ext4 filesystem on A1 by its filesystem UUID at /mnt/ex200-ex03-keep with nodev,nosuid. Preserve other fstab entries and establish this mount automatically after reboot.

### EX03-C10 — Add storage and swap safely (18 pts)

Add swap on A4 and verify it is active after reboot. Verify the A1 witness at /mnt/ex200-ex03-keep. Preserve the initial witness throughout the changes.

## EX03-T06 — File systems

### EX03-C11 — Use three filesystem types (18 pts)

Deliver VFAT on A2, ext4 on A1 and XFS on A3. Use /mnt/ex200-ex03-exchange, /mnt/ex200-ex03-keep and /mnt/ex200-ex03-data with rw,nodev,nosuid.

### EX03-C12 — Test the mount lifecycle (17 pts)

Observe a read, write and controlled unmount, then restore the acceptance mounts.

### EX03-C13 — Use an NFS export (17 pts)

Mount 10.200.20.10:/srv/ex200-nfs/ex03 at /mnt/ex200-ex03-nfs using NFSv4.2, hard,nodev,nosuid. Read the “EX03 export” witness. Observe the unmount, then restore the view for grading.

### EX03-C14 — Automount the export (17 pts)

Provide 10.200.20.10:/srv/ex200-nfs/ex03 via an indirect map at /mnt/ex200-ex03-auto/share, using NFSv4.2, hard,nodev,nosuid. Observe triggering and expiration, then a new access to the witness. Repeat after reboot. Set the map expiry timeout to 30 seconds.

### EX03-C15 — Grow the LV and ext4 (17 pts)

Extend work LV in ex200-ex03 to 1408 MiB and its ext4 filesystem to the available size. Preserve the initial /mnt/ex200-ex03-lv/witness.txt, mount with nodev,nosuid, and verify integrity, capacity and availability after reboot. Have the identities, size and witness checksum recorded before extending.

### EX03-C16 — Restore team access (17 pts)

In /var/lib/ex200-work/EX03, make shared a directory of group atelier03 (GID 46103) with mode 2770. A member must have write access and an unrelated account must be denied.

### EX03-C17 — Verify effective access (17 pts)

A member must be able to write in shared and an unrelated account must be denied.
