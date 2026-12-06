# EX04 — Workshop portal access

The workshop portal is restricted to roles on an internal network. Establish dual-stack access while preserving the expected denials.

**105 minutes · 300 points.** Perform the tasks manually on the assigned target. [Candidate topology](topology.md)

Inputs /srv/ex200-exam-input/EX04, work directory /var/lib/ex200-work/EX04. Use local product documentation. Submit before the persistence reboot, except for boot tasks explicitly performed during the attempt. Record intermediate observations with the grader. Perform explicitly requested peer accesses only from the assigned guests. Persistent results must be observable after reboot without intervention.

## EX04-T08 — Networking

### EX04-C01 — Persistent network profile (24 pts)

Deliver active profile ex200-ex04 on the only inventoried adapter. Addresses 10.200.20.21/24 and fd52:4853:4100:20::21/64, manual addressing and autoconnect. No gateway or external route. Verify after reboot.

### EX04-C02 — Host name resolution (23 pts)

Set the static name ex04.lab.test. infra01 DNS, the configured resolver and NSS must return the exam addresses. No local hosts entry may mask this name. Observe after reboot.

### EX04-C03 — Enable SSH at boot (23 pts)

Make sshd.service active and enabled at boot on exam01.

### EX04-C04 — SSH peer availability (23 pts)

From server02, verify an exam01 SSH banner over IPv4 and IPv6, including after reboot.

### EX04-C05 — Restrict both source families (23 pts)

exam01 SSH port 22 accepts server02 and denies infra01 over both IPv4 and IPv6. Correlate the outcomes with source routing, the real service and effective firewalld policy. Repeat after reboot.

## EX04-T10 — Security

### EX04-C06 — Dedicated web opening (23 pts)

In zone ex200-ex04 on the sole internal adapter, allow TCP 18204 at runtime and permanently. Preserve the exercise SSH restrictions when assessed, and leave other zones intact.

### EX04-C07 — Creation mask (23 pts)

In a new exam-candidate login session, the default umask is 0027. Verify it on a newly created file and directory without changing existing permissions.

### EX04-C08 — SSH key authentication (23 pts)

From server02, reach exam-candidate with the approved exercise key and a console-verified host fingerprint. An unrelated key must be refused without password fallback in both families.

### EX04-C09 — Enforcing and permissive modes (12 pts)

Observe the controlled permissive transition and the immediate return to enforcing on the authorized snapshot. Both the current mode and the next-boot configuration must be enforcing.

### EX04-C10 — Identify contexts (23 pts)

Identify the real Apache process domain httpd_t and type httpd_sys_content_t on /srv/ex200-ex04-web/probe.txt. Preserve evidence linking the process and file to this exercise.

### EX04-C11 — Restore the path context (23 pts)

Restore the expected httpd_sys_content_t context of /srv/ex200-ex04-web/probe.txt. The effective path policy must match the real type after reboot.

### EX04-C12 — Confined Apache port (23 pts)

Publish /probe.txt on exam01 TCP port 18204 using real Apache in enforcing mode. Assign that port locally to http_port_t. The expected response is “EX04 web” with a newline and must survive reboot.

### EX04-C13 — Restricted reverse proxy (23 pts)

On port 18204, /relay/probe.txt must proxy only the “EX04 backend” fixture on infra01. Persist the specific relay boolean. Keep broad network connection permission off and /holdback.txt unavailable (HTTP 403).

### EX04-C14 — Observe temporary permissive mode (11 pts)

At the isolated VM console with the assessor, briefly observe permissive mode and restore enforcing in the same boot. Record both readings with their times and boot ID. Complete web tests in enforcing mode.
