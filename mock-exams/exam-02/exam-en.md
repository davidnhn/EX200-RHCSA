# EX02 — Collector service handover

The monitoring team has handed over an internal repository, a feed and a recurring maintenance window. Bring the collector into operation.

**75 minutes · 300 points.** Perform the tasks manually on the assigned target. [Candidate topology](topology.md)

Inputs /srv/ex200-exam-input/EX02, work directory /var/lib/ex200-work/EX02. Use local product documentation. Submit before the persistence reboot, except for boot tasks explicitly performed during the attempt. Record intermediate observations with the grader. Perform explicitly requested peer accesses only from the assigned guests. Persistent results must be observable after reboot without intervention.

## EX02-T02 — Software

### EX02-C01 — Configure an RPM repository (17 pts)

Configure enabled ex200-ex02-base in /etc/yum.repos.d/EX02.repo at http://10.200.20.10/lab/rpm/base, using the approved /etc/pki/rpm-gpg/RPM-GPG-KEY-ex200 key. Require signatures on both packages and metadata.

### EX02-C02 — Manage the exercise package (17 pts)

Install ex200-bravo-agent version 1.0-1 from the session’s signed sources and remove ex200-bravo-obsolete if present. Retain all required dependencies.

### EX02-C03 — Configure the Flatpak source (17 pts)

Make the system remote ex200-ex02 available from http://10.200.20.10/lab/flatpak/v1. It must use only the lab’s approved key and keep signature checking enabled.

### EX02-C04 — Deploy a Flatpak application (17 pts)

Make org.example.Ex200.Checklist and its runtime available in system scope. Remove org.example.Ex200.Relay from that scope and observe a launch of the retained application.

## EX02-T03 — Shell scripting

### EX02-C05 — Check a threshold (17 pts)

Write /var/lib/ex200-work/EX02/check.sh. Take two nonnegative decimal arguments, measurement then threshold. Print OK when the threshold is met, otherwise LOW, on one line. Invalid calls return 64 with no standard output.

### EX02-C06 — Iterate through values (17 pts)

Write /var/lib/ex200-work/EX02/sum.sh. One argument names a file of nonnegative decimals, one per line. Print their sum on one line, including a final line without a newline. Missing or invalid input returns 64 and no standard output.

### EX02-C07 — Preserve arguments (17 pts)

Write /var/lib/ex200-work/EX02/enumerate.sh. For one or more arguments, print each argument without changing spaces as number:value, one per line from 1. With no arguments return 64 and emit no standard output.

### EX02-C08 — Use command output (17 pts)

Write /var/lib/ex200-work/EX02/lines.sh. One argument names a text file. Consume the count from a system command and print only the number of newline characters and a newline. For an invalid call, missing file or command failure, return 64 with empty stdout.

## EX02-T04 — Operating systems

### EX02-C09 — Locate a log event (17 pts)

Locate “EX02 diagnostic” from identifier EX02-diag in the current boot. Show its priority and timestamp to the grader.

### EX02-C10 — Preserve the journal (17 pts)

Make the journal persistent and record “EX02 cycle” under EX02-cycle before submission. The same event must remain visible in the preceding boot without re-emitting it.

### EX02-C11 — Network status service (17 pts)

Make ex200-ex02-status.service active and reachable on exam01 TCP port 18402. GET /status.txt returns “EX02 status” with a newline. Demonstrate an observable stop and start.

## EX02-T07 — Maintenance

### EX02-C12 — One-time job (17 pts)

Schedule one write as exam-candidate to /var/lib/ex200-work/EX02/at.txt containing “EX02 at”. Show the queue ID before its due time and the actual event after it runs.

### EX02-C13 — Recurring cron job (16 pts)

Schedule a once-per-minute cron job as exam-candidate that writes “EX02 cron” to /var/lib/ex200-work/EX02/cron.txt. Correlate the crontab, launcher journal and two occurrences. Observe it after reboot.

### EX02-C14 — systemd timer (16 pts)

Make ex200-ex02-report.timer active and enabled at boot. Its matching service writes “EX02 timer” to the journal. Run every UTC minute at second 16.

### EX02-C15 — Automatic check service (16 pts)

Enable ex200-ex02-check.service at boot. Its successful run produces /run/ex200-ex02-ready containing “EX02 ready”. Stop and start it during the session, then confirm the effect after reboot.

### EX02-C16 — Install from local files (16 pts)

Install ex200-charlie-agent 1.0-1 and its signed dependency from provided local files. Retain the transaction plan and history ID before and after.

### EX02-C17 — Update from a signed repository (16 pts)

Update ex200-charlie-agent to 2.0-1 from the session’s signed HTTP repository and record the transaction origin. The RPM database must retain that version. Record the DNF transaction ID and the ex200-ex02-updates origin.

### EX02-C18 — Separate CDN session (16 pts)

Outside the timed attempt and exam network, complete the CDN supplement on the subscription-authorized VM only. The observer verifies version and origin. With no subscription, this criterion remains unevaluated.
