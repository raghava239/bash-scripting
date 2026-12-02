# Databricks Senior Technical Solutions Engineer — 2-Day Interview Preparation Sprint

**Deadline:** Thursday, 3 December 2026 — 6:00 PM IST  
**Plan window:** Wednesday, 2 December 2026 (starting now) to Thursday, 3 December 2026  
**Format:** GitHub-ready Markdown  
**Goal:** Prepare for Databricks Technical Solutions Engineering interviews after completing the Hiring Manager screen. Prioritise live troubleshooting, Linux/networking/cloud fundamentals, application and JVM troubleshooting, DevOps, SQL, customer communication and senior-level problem solving. GCP is the primary cloud focus; retain AWS topics explicitly named in the interview guide.

**Cloud emphasis:** Prioritise Google Cloud Platform (GCP) for architecture, networking, IAM, diagnostics and incident scenarios. Retain AWS knowledge because the panel explicitly named Security Groups, NACLs, NAT Gateways, IGWs and cross-account S3. Be able to translate concepts between GCP and AWS.

---

## Interview process and preparation strategy

**Status:** Hiring Manager screen completed. The next stage and date should be confirmed with the recruiter. The supplied recruiting guide says Live Troubleshooting and Technical Interviews may happen in either order.

Expected stages in the guide:
1. Recruiter phone screen.
2. Hiring Manager screen.
3. Live Troubleshooting: 45–60 minutes; role-play as a Support Engineer and guide the interviewer through a customer issue.
4. Three Technical Interviews, up to approximately 45 minutes each, covering analytical thinking, problem solving/team skills, technical knowledge and strategic thinking.
5. Executive interview: leadership, collaboration, prioritisation, customer escalations and problem solving.
6. Cross-functional interview: qualifications, experience, fit and company principles.
7. Reference check.

**Principles shown in the guide:** Customer obsessed, Raise the bar, First principles, Truth-seeking, Bias for action and Company first. Prepare genuine examples; do not force a value into an unrelated story.

### Preparation priorities after the Hiring Manager screen
- **P0:** Live troubleshooting; Linux/OS; networking; public cloud; NAT/PrivateLink/firewalls; SSL; application and server troubleshooting. Use the Wednesday/Thursday sprint schedule as the time-boxed plan.
- **P1:** SQL; shell scripting; Python; Terraform; Kubernetes; Docker/containers; automation; storage/autoscaling; IAM.
- **Targeted gaps:** Java thread dumps/JVM troubleshooting, SQL DB/RDS concepts, NoSQL fundamentals and application-server diagnostics.

## 1. Strategy and interview answer framework

This is a compressed three-day plan. Prioritise explaining a troubleshooting approach, interpreting evidence and justifying the next diagnostic step—not memorising definitions.

For every troubleshooting question, structure your answer:

1. **Impact:** What is failing, who is affected and since when?
2. **Scope:** One host, subnet, AZ, account, application or widespread?
3. **Changes:** Recent deployment, firewall, route, IAM, DNS, certificate or OS changes?
4. **Trace the path:** Client → DNS → network → security controls → host → process → application → dependency.
5. **Evidence:** Logs, metrics, command output, packet captures, error messages and timestamps.
6. **Hypothesis:** State the likely fault domain and test it.
7. **Mitigation:** Restore service safely while preserving evidence.
8. **Validation:** Confirm recovery from the customer's perspective.
9. **Communication:** Share impact, findings, next action, owner and next update time.
10. **Prevention:** Root cause, corrective action and preventive action.

Priority:
- **P0:** Must know; explicitly named or very likely.
- **P1:** Strongly recommended; common follow-up.
- **P2:** Awareness; do not spend disproportionate time.

## 2. Revised two-day intensive schedule

**Starting point:** Wednesday, 2 December 2026, approximately 11:00 AM IST.  
**Finish line:** Thursday, 3 December 2026, 6:00 PM IST.

The Hiring Manager screen is complete. The immediate objective is to prepare for the next technical stages, especially the 45–60 minute Live Troubleshooting role-play and the three technical interviews described in the recruiting guide. The guide says Live Troubleshooting and Technical Interviews can happen in either order.

### Wednesday, 2 December — Linux, Unix networking, packet analysis and GCP

| Time (IST) | Focus | Required outcome |
|---|---|---|
| 11:00 AM–1:00 PM | Linux OS troubleshooting: CPU, memory, swap, OOM, disk, inode, processes, SSH, services, logs and `sar` | Diagnose a slow or unhealthy Linux VM using commands and evidence |
| 1:00–2:00 PM | Break / lunch | — |
| 2:00–3:15 PM | Unix networking: IP, routes, DNS, TCP/UDP, ports, iptables/nftables | Trace a client-to-server connection and isolate the failing layer |
| 3:15–4:15 PM | tcpdump and Wireshark | Capture a pcap; identify SYN/SYN-ACK/RST, retransmissions, DNS and TLS symptoms |
| 4:15–6:00 PM | GCP networking: VPC, subnet, routes, firewall, Cloud NAT, Cloud Router, PSC/PSA | Explain GCP traffic paths and troubleshoot a VM connectivity incident |
| 6:00–6:30 PM | Recall drill | Answer Linux/networking questions without notes |

**Wednesday completion gate**
- [ ] Find the top CPU and memory processes and explain the next diagnostic step.
- [ ] Explain load average, `%us`, `%sy`, `%wa`, `%id`, memory pressure and inode exhaustion.
- [ ] Explain DNS resolution and the TCP three-way handshake.
- [ ] Write a tcpdump command that saves a filtered pcap and identify useful Wireshark filters.
- [ ] Explain a GCP VM egress path with and without an external IP.

### Thursday, 3 December — Cloud security, TLS, JVM, DevOps, databases and mock interview

| Time (IST) | Focus | Required outcome |
|---|---|---|
| 9:00–10:15 AM | GCP advanced networking, IAM, service accounts, NAT cost and private connectivity | Troubleshoot permissions and private connectivity; explain cost trade-offs |
| 10:15–11:00 AM | AWS comparison: Security Groups, NACLs, route tables, IGW, NAT Gateway, PrivateLink, cross-account S3 | Answer the AWS topics explicitly listed by the panel |
| 11:00 AM–12:00 PM | SSL/TLS, certificates, SSO, Kerberos, LDAP and Entra ID | Explain TLS handshake and investigate certificate/authentication failures |
| 12:00–1:00 PM | Break / lunch | — |
| 1:00–2:00 PM | Java/JVM, thread dumps, application servers, HTTP 5xx and APIs | Explain high CPU, deadlocks, thread states, GC and backend failures |
| 2:00–3:00 PM | DevOps: Git, CI/CD, Terraform, Docker, Kubernetes/GKE and Ansible | Explain a commit-to-deployment pipeline and troubleshoot a failed rollout |
| 3:00–4:00 PM | SQL, Python, RDS/relational and NoSQL concepts | Solve basic queries and explain database connectivity/slow-query diagnosis |
| 4:00–5:30 PM | Live troubleshooting mock interview | Lead two customer-style incidents using a hypothesis-driven approach |
| 5:30–6:00 PM | Final recall and interview readiness | Review weak areas, STAR examples and questions for the interviewer |

**Thursday completion gate**
- [ ] Explain GCP IAM troubleshooting and the difference between Cloud NAT, PSC and PSA.
- [ ] Explain AWS Security Groups vs NACLs and cross-account S3 permissions.
- [ ] Walk through a TLS handshake and common failure causes.
- [ ] Explain how to capture and interpret a Java thread dump.
- [ ] Explain CI/CD, Terraform state, Docker troubleshooting and Kubernetes rollout recovery.
- [ ] Complete one SQL query exercise and one small Python/log-parsing exercise.
- [ ] Lead a live troubleshooting scenario from customer scoping to validation and next steps.

### Rules for this short preparation window

1. Prioritise P0 topics and the interview guide's explicitly named skills.
2. Do not spend hours memorising commands; know what each command proves and what you would do with each possible result.
3. Use the full topic sections below as reference notes; the time-boxed schedule above is the execution plan.
4. If a topic is weak, practise one realistic scenario rather than reading every subtopic.
5. Reserve Thursday 4:00–6:00 PM for mock troubleshooting and final recall. Avoid starting a large new topic after 4:00 PM.


---

# PART A — UNIX / LINUX

## 3. Linux fundamentals and system information

### P0 checklist
- [ ] Filesystem hierarchy: `/`, `/etc`, `/var`, `/var/log`, `/home`, `/tmp`, `/proc`, `/sys`, `/dev`
- [ ] Users, groups, UID/GID and `sudo`
- [ ] Permissions, ownership, `chmod`, `chown`, `umask`
- [ ] SUID, SGID and sticky bit
- [ ] systemd services and unit dependencies
- [ ] `journalctl`, `/var/log`, `dmesg`
- [ ] Package management basics: `apt`, `yum`, `dnf`
- [ ] System information: `uname`, `hostnamectl`, `uptime`, `date`, `timedatectl`

```bash
uname -a
hostnamectl
uptime
whoami
id
systemctl status <service>
journalctl -u <service> --since "30 minutes ago"
```

## 4. CPU troubleshooting

### Concepts
- [ ] CPU utilisation vs load average
- [ ] User, system, idle, I/O wait and steal time
- [ ] Per-core utilisation and CPU saturation
- [ ] Load average over 1, 5 and 15 minutes
- [ ] Runnable vs uninterruptible processes
- [ ] Context switching, CPU contention, processes and threads
- [ ] Cloud VM CPU credits / burst behaviour (conceptual)

### Commands
```bash
top
htop
uptime
mpstat -P ALL 1
sar -u 1 5
sar -q 1 5
ps aux --sort=-%cpu | head
pidstat 1
vmstat 1
```

### Scenarios
- [ ] CPU is at 100%. Explain your investigation.
- [ ] Load average is high but CPU utilisation is low. Why?
- [ ] Identify a CPU-heavy process, PID, owner, command and threads.
- [ ] CPU increased after deployment. Correlate metrics, logs and changes.

## 5. Memory and OOM troubleshooting

### Concepts
- [ ] RAM vs virtual memory vs swap
- [ ] Free memory vs available memory
- [ ] Page cache and buffers
- [ ] RSS vs VSZ/VIRT
- [ ] Memory leak vs workload spike
- [ ] OOM killer and kernel logs
- [ ] Host OOM vs cgroup/container memory limit
- [ ] Kubernetes `OOMKilled`; exit code 137 is a clue, not proof by itself

### Commands
```bash
free -h
vmstat 1
top
ps aux --sort=-%mem | head
cat /proc/meminfo
dmesg -T | grep -i -E 'oom|killed process|out of memory'
journalctl -k
```

### Scenarios
- [ ] Server is slow and memory is high. What do you check?
- [ ] Application was killed. How do you confirm an OOM event?
- [ ] Does low `free` memory always mean exhaustion?
- [ ] Distinguish host memory pressure from container memory limits.

## 6. Disk, filesystem and inode troubleshooting

### Concepts
- [ ] Filesystem capacity vs inode utilisation
- [ ] Mount points, partitions and filesystem types
- [ ] LVM: PV, VG and LV
- [ ] Deleted-but-open files
- [ ] Disk capacity vs I/O latency and throughput
- [ ] Read-only filesystem and mount failures
- [ ] Safe cleanup and log rotation

### Commands
```bash
df -h
df -i
du -xhd1 /var 2>/dev/null | sort -h
lsblk
blkid
findmnt
iostat -xz 1
iotop
lsof +L1
```

### Scenarios
- [ ] `df -h` shows 100% but `du` does not. Explain possible causes.
- [ ] Disk space is available but files cannot be created. Check inodes and permissions.
- [ ] Identify the largest directories.
- [ ] Investigate disk latency when capacity is not exhausted.

## 7. Process tables, services and file descriptors

### Concepts
- [ ] Process vs thread; PID, PPID, UID
- [ ] Process states: running, sleeping, uninterruptible, zombie
- [ ] Zombie vs orphan process
- [ ] File descriptors and process limits
- [ ] Listening sockets and process mapping
- [ ] Graceful termination vs force kill
- [ ] systemd service lifecycle

### Commands
```bash
ps aux
ps -ef
pstree -p
pgrep -af <name>
pidof <process>
top -H
kill -15 <PID>
kill -9 <PID>        # only when justified
ulimit -n
cat /proc/<PID>/limits
ls /proc/<PID>/fd | wc -l
lsof -p <PID>
systemctl list-units --failed
```

## 8. SSH troubleshooting

### P0 checklist
- [ ] SSH client/server roles; TCP port 22
- [ ] Host reachability vs authentication
- [ ] Public/private key authentication
- [ ] Key and `.ssh` directory permissions
- [ ] `authorized_keys`, `known_hosts`, host-key verification
- [ ] `sshd_config` basics and `sshd` service
- [ ] Host firewall, cloud firewall and NACL
- [ ] DNS and destination IP
- [ ] Timeout vs connection refused vs Permission denied

### Commands
```bash
ssh -vvv user@host
systemctl status ssh
systemctl status sshd
ss -tlnp | grep ':22'
journalctl -u ssh --since "30 minutes ago"
tail -f /var/log/auth.log       # Debian/Ubuntu
tail -f /var/log/secure         # RHEL-family
nc -vz <host> 22
```

### Scenario
- [ ] VM responds to ping but SSH times out. Separate route, SG, NACL, host firewall, listener and authentication.

## 9. `sar` and historical performance

- [ ] System Activity Reporter purpose
- [ ] Real-time collection vs historical reports
- [ ] CPU: `sar -u`
- [ ] Run queue/load: `sar -q`
- [ ] Memory/swap: `sar -r`, `sar -S`
- [ ] Block device I/O: `sar -d`
- [ ] Network: `sar -n DEV`
- [ ] Read prior-day data with `-f`
- [ ] Historical data requires `sysstat` collection and retention

```bash
sar -u 1 5
sar -r 1 5
sar -q 1 5
sar -d 1 5
sar -n DEV 1 5
sar -f /var/log/sysstat/sa01
```

## 10. Linux logs and troubleshooting workflow

- [ ] `journalctl`, `dmesg`, `/var/log/syslog`, `/var/log/messages`
- [ ] Authentication, application, web-server and cron logs
- [ ] Timestamps, time zones and clock synchronisation
- [ ] Correlate metrics, logs and events
- [ ] Build a timeline and compare healthy vs failing periods

```bash
journalctl -xe
journalctl -b
journalctl -k
dmesg -T
grep -iE 'error|failed|timeout' /var/log/syslog
tail -f /var/log/<application>.log
```

---

# PART B — UNIX NETWORKING

## 11. IP addressing, routing and interfaces

- [ ] IPv4, subnet mask, CIDR and private/public ranges
- [ ] Network address, broadcast and usable host range
- [ ] Default gateway and default route
- [ ] Longest-prefix route selection
- [ ] Static vs dynamic routing
- [ ] Source address selection
- [ ] ARP and neighbour table
- [ ] MTU, MSS and Path MTU Discovery

```bash
ip addr
ip link
ip route
ip route get 8.8.8.8
ip neigh
ip -s link
tracepath 8.8.8.8
traceroute 8.8.8.8
```

## 12. DNS resolution and troubleshooting

### P0 checklist
- [ ] Stub resolver and recursive resolver
- [ ] DNS query flow
- [ ] A, AAAA, CNAME, MX, TXT, NS, PTR and SOA
- [ ] Recursive vs iterative query
- [ ] Authoritative vs recursive DNS
- [ ] TTL, positive and negative caching
- [ ] `/etc/hosts`, `/etc/resolv.conf`, NSS and `getent`
- [ ] Search domains and `ndots` awareness
- [ ] Split-horizon DNS and private hosted zones
- [ ] Timeout vs NXDOMAIN vs SERVFAIL
- [ ] DNS over UDP and TCP port 53

```bash
cat /etc/resolv.conf
cat /etc/hosts
getent hosts example.com
dig example.com
dig A example.com
dig AAAA example.com
dig +trace example.com
dig @<resolver-ip> example.com
nslookup example.com
resolvectl status
```

### Scenarios
- [ ] IP connectivity works but hostname access fails.
- [ ] DNS works from one subnet but not another.
- [ ] DNS record changed but clients resolve the old IP.
- [ ] `dig` works but the application cannot resolve the hostname.

## 13. TCP, UDP and connection troubleshooting

- [ ] TCP three-way handshake: SYN, SYN-ACK, ACK
- [ ] Connection termination: FIN and ACK
- [ ] RST and connection refused
- [ ] Retransmissions, packet loss and timeouts
- [ ] Flow control and congestion control concepts
- [ ] UDP characteristics and common uses
- [ ] Source/destination and ephemeral ports
- [ ] Listening vs established sockets
- [ ] Connection tracking and stateful firewalls
- [ ] Timeout vs refused vs reset vs unreachable

```bash
ss -tulpen
ss -s
ss -tan
nc -vz <host> <port>
curl -v https://<host>
tcpdump -nn -i any host <ip>
tcpdump -nn -i any port 443
mtr -T -P 443 <host>
```

### Packet capture and analysis: tcpdump + Wireshark

**Goal:** Capture traffic at the right point, preserve useful evidence, and use Wireshark to identify where a connection is failing. Be ready to explain both the commands and what you expect to see in the capture.

#### 1. Capture traffic with tcpdump

```bash
# Identify interfaces
ip -br addr
tcpdump -D

# Capture on a specific interface (use -i any when the interface is unknown)
sudo tcpdump -i eth0 -nn

# Limit capture to a host, port, or protocol
sudo tcpdump -i eth0 -nn host 10.0.0.10
sudo tcpdump -i eth0 -nn 'host 10.0.0.10 and port 443'
sudo tcpdump -i eth0 -nn 'tcp port 443'
sudo tcpdump -i eth0 -nn 'udp port 53'
sudo tcpdump -i eth0 -nn icmp

# Capture to a file for later Wireshark analysis
sudo tcpdump -i eth0 -nn -s 0 -w /tmp/https-capture.pcap 'host 10.0.0.10 and port 443'

# Read an existing capture
tcpdump -nn -r /tmp/https-capture.pcap

# Capture a limited number of packets
sudo tcpdump -i eth0 -nn -c 500

# Rotate captures to avoid one unbounded file (10 MB per file, keep up to 5 files)
sudo tcpdump -i eth0 -nn -s 0 -C 10 -W 5 -w /tmp/capture.pcap
```

- `-i`: interface; `-i any` captures across supported interfaces.
- `-nn`: do not resolve hostnames or service names; keeps output fast and unambiguous.
- `-s 0`: capture the full packet (rather than a short snap length).
- `-w`: write packets to a pcap file; `-r`: read a pcap file.
- `-c`: stop after the specified packet count.
- `-v`, `-vv`, `-vvv`: increase packet detail.
- Use a narrow capture filter and a bounded duration/size in production. Captures can contain credentials, tokens, personal data or other sensitive information; obtain approval, protect the file, and follow retention policy.

#### 2. Open and investigate the capture in Wireshark

1. Transfer the `.pcap` / `.pcapng` file securely to an approved analysis workstation.
2. Open it in Wireshark and confirm the capture interface, timestamps and packet volume.
3. Apply a **display filter** to focus the investigation. Display filters do not change the original capture.
4. Select a packet and inspect Ethernet, IP, TCP/UDP, DNS, TLS and application layers as applicable.
5. Use **Statistics → Conversations** to identify endpoints and ports, and **Follow → TCP Stream** to reconstruct a TCP conversation.
6. Use **Statistics → I/O Graphs** or TCP stream analysis to correlate bursts, gaps, retransmissions and resets with the reported failure time.
7. Save a filtered copy only when needed; preserve the original capture as evidence.

Useful Wireshark display filters:

```text
ip.addr == 10.0.0.10
tcp.port == 443
udp.port == 53
dns
icmp
tcp.flags.syn == 1 && tcp.flags.ack == 0
tcp.flags.reset == 1
tcp.analysis.retransmission
tcp.analysis.duplicate_ack
tls.handshake
http.response
```

**Capture filter vs display filter**
- tcpdump capture filter (BPF syntax): `host 10.0.0.10 and port 443`
- Wireshark display filter: `ip.addr == 10.0.0.10 && tcp.port == 443`
- They use different syntaxes. Capture filters decide what is recorded; display filters decide what is shown from the recorded packets.

#### 3. Interpret common packet patterns

| Observation | What it may indicate | Next checks |
|---|---|---|
| Repeated SYN, no SYN-ACK | Traffic is not reaching a responding endpoint, or return traffic is blocked/lost | Routes, firewall rules, security policy, listener, packet capture at both ends |
| SYN followed by RST | Destination actively rejected the connection, often no listener or an explicit reject | Listening socket, service state, host firewall |
| SYN, SYN-ACK, ACK | TCP handshake completed | Continue into TLS/application exchange; handshake alone does not prove application health |
| Repeated retransmissions / duplicate ACKs | Packet loss, congestion, path issue, or receiver not acknowledging expected data | Compare captures at both endpoints, interface counters, MTU and network path |
| DNS query with no response | Resolver/path issue, blocked UDP/TCP 53, or resolver not responding | Resolver configuration, DNS logs, firewall and capture at resolver |
| ICMP fragmentation-needed / packet-too-big | Possible path-MTU issue | MTU, MSS, tunnel/encapsulation overhead, ICMP handling |
| TLS alert or handshake stops | TLS version, cipher, certificate, SNI, trust or middlebox issue | `openssl s_client`, certificate chain/SAN, client/server TLS logs |

Important cautions:
- A packet absent from one capture point is not proof that it was dropped by a specific firewall; capture at the sender and receiver where possible.
- NAT changes addresses/ports across the translation point. Compare captures on both sides and correlate timestamps/ports.
- A TLS packet capture normally exposes handshake metadata, not encrypted application payload. Decryption requires the appropriate session secrets/keys and authorization.
- Check offload effects (for example, GRO/GSO/TSO) before interpreting apparent packet sizes or checksums from host-side captures.
- For GCP, use VPC Flow Logs, Firewall Rules Logging, Connectivity Tests and (where appropriate) Packet Mirroring alongside VM-level tcpdump. These provide different evidence; none should be treated as a universal substitute for the others.

#### 4. Interview troubleshooting workflow

1. Clarify source, destination, protocol/port, time window, frequency and exact error.
2. Confirm the expected path and identify a safe capture point on the client, server or both.
3. Start a narrow tcpdump capture before reproducing the issue; record the exact reproduction timestamp.
4. Check whether packets leave the source, arrive at the destination, and whether replies return.
5. Open the pcap in Wireshark; filter by endpoint/port and inspect the TCP handshake, DNS, retransmissions, resets and TLS handshake.
6. Correlate packet evidence with `ss`, application logs, firewall logs, VPC Flow Logs and route configuration.
7. State what the capture proves, what it does not prove, and the next targeted test. Do not make a production firewall change based only on an unverified assumption.

#### Practice scenarios

- [ ] Capture a failed TCP connection to port 443 and distinguish timeout from connection refused.
- [ ] Identify SYN retransmissions and explain possible causes.
- [ ] Find DNS queries and determine whether the resolver replied.
- [ ] Identify TCP resets and determine which endpoint sent the RST.
- [ ] Compare client-side and server-side captures to narrow down the network segment.
- [ ] Explain why a successful TCP handshake does not guarantee a successful TLS handshake or HTTP request.
- [ ] Explain how you would combine tcpdump/Wireshark with GCP VPC Flow Logs and Packet Mirroring.

## 14. iptables, nftables and Linux firewalls

### P0 checklist
- [ ] Netfilter and iptables purpose
- [ ] Tables: filter, nat, mangle, raw and security (awareness)
- [ ] Chains: INPUT, OUTPUT, FORWARD, PREROUTING, POSTROUTING
- [ ] ACCEPT, DROP, REJECT and RETURN
- [ ] Rule order and first matching rule implications
- [ ] Stateful matching: `ESTABLISHED,RELATED`
- [ ] INPUT vs OUTPUT vs FORWARD
- [ ] DNAT vs SNAT vs MASQUERADE
- [ ] Persisting firewall rules safely
- [ ] nftables and modern Linux firewalling

```bash
iptables -L -n -v
iptables -S
iptables -t nat -L -n -v
nft list ruleset
conntrack -L
```

### Scenarios
- [ ] Service listens on 8080 but remote clients cannot connect.
- [ ] Outbound requests fail but inbound traffic works.
- [ ] Host reaches gateway but not external endpoint.
- [ ] Explain how SNAT/DNAT changes packet addresses.

**Safety:** Never flush firewall rules on a remote or production server without approved change, recovery access and rollback.

## 15. OSI and TCP/IP end to end

- [ ] OSI seven layers and responsibilities
- [ ] TCP/IP four-layer model and mapping to OSI
- [ ] Encapsulation and decapsulation
- [ ] Data, segment/datagram, packet, frame and bits
- [ ] MAC vs IP vs port
- [ ] ARP and local next-hop delivery
- [ ] Routing between subnets
- [ ] DNS, TCP handshake and TLS in practical protocol stacks
- [ ] Troubleshoot by layer without assuming every real protocol maps perfectly to one OSI layer

---

# PART C — GCP NETWORKING (PRIMARY CLOUD FOCUS)

## 16. GCP architecture and resource hierarchy

### P0 checklist
- [ ] Resource hierarchy: organisation, folders, projects and resources
- [ ] Projects as billing, IAM and API enablement boundaries
- [ ] IAM inheritance and policy hierarchy
- [ ] Organisation policies and constraints
- [ ] Regions, zones and global vs regional resources
- [ ] GCP VPC networks are global; subnets are regional
- [ ] Shared VPC host project and service projects
- [ ] Service accounts and workload identity basics
- [ ] Enable APIs and understand service-agent identities

## 17. GCP VPC, subnetworks and routing

### P0 checklist
- [ ] Custom-mode vs auto-mode VPC
- [ ] Global VPC network and regional subnetworks
- [ ] Primary and secondary subnet ranges
- [ ] Subnet expansion and IP planning
- [ ] VM internal and external IP addresses
- [ ] System-generated subnet routes and custom static/dynamic routes
- [ ] Route priority and longest-prefix match
- [ ] Global vs regional dynamic routing mode
- [ ] Policy-based routes (awareness)
- [ ] VPC Network Peering and route-exchange limitations
- [ ] Shared VPC and cross-project network attachment
- [ ] Overlapping CIDR and hybrid routing considerations

### Commands and tools
```bash
gcloud compute networks list
gcloud compute networks subnets list --network=<VPC>
gcloud compute routes list --filter="network:<VPC>"
gcloud compute instances describe <VM> --zone=<ZONE>
gcloud compute networks peerings list --network=<VPC>
```

## 18. GCP firewall rules and network security

### P0 checklist
- [ ] VPC firewall rules and implied rules
- [ ] Ingress vs egress rules
- [ ] Direction, priority, action, target and source/destination filters
- [ ] Target tags and target service accounts
- [ ] Stateful connection tracking behaviour
- [ ] Firewall rule logging
- [ ] Hierarchical firewall policies at organisation/folder/project scope
- [ ] Network firewall policies and policy evaluation (awareness)
- [ ] Implied deny ingress and implied allow egress behaviour
- [ ] Firewall rule vs route vs host firewall distinction
- [ ] Effective firewall rules and policy precedence

### Troubleshooting
- [ ] Identify source VM, destination, protocol and port.
- [ ] Confirm route and next hop independently of firewall rules.
- [ ] Inspect applicable VPC and hierarchical firewall policies.
- [ ] Check rule priority, target and source ranges.
- [ ] Check host firewall and service listener.
- [ ] Enable/use firewall logging where available.
- [ ] Use Connectivity Tests and VPC Flow Logs to gather evidence.

### Commands
```bash
gcloud compute firewall-rules list --format="table(name,direction,priority,disabled,network)"
gcloud compute firewall-rules describe <RULE>
gcloud compute firewall-policies list
gcloud compute firewall-policies rules list <POLICY>
```

## 19. Cloud NAT, internet egress and GCP cost optimisation

### P0 checklist
- [ ] Cloud NAT purpose and supported traffic direction
- [ ] Public NAT vs Private NAT (high-level distinction)
- [ ] Cloud Router relationship to Cloud NAT control plane
- [ ] NAT IP allocation: automatic vs manual
- [ ] Endpoint-independent mapping and port allocation concepts
- [ ] NAT port allocation, minimum ports and exhaustion symptoms
- [ ] NAT logging and Monitoring metrics
- [ ] VM without external IP accessing internet through Cloud NAT
- [ ] Return traffic and connection tracking
- [ ] Cloud NAT is not a route target in the same way as a VM next hop; understand how it serves eligible subnet traffic
- [ ] Cost components: gateway uptime, data processing and network egress
- [ ] Avoid unnecessary internet egress; use private Google access or PSC where appropriate
- [ ] Compare Cloud NAT vs proxy/appliance designs only when requirements justify them

### Troubleshooting sequence
1. Confirm VM has no external IP (if intended) and has a valid default route.
2. Check egress firewall policy.
3. Confirm Cloud NAT covers the VM subnet and primary/secondary ranges as required.
4. Check NAT IP allocation, port usage and allocation errors.
5. Verify DNS separately from direct-IP connectivity.
6. Inspect NAT logs/metrics and VPC Flow Logs.
7. Validate return traffic and destination-side allowlists.
8. Review data-processing and egress costs before proposing optimisation.

### Commands and tools
```bash
gcloud compute routers list
gcloud compute routers describe <ROUTER> --region=<REGION>
gcloud compute routers get-nat-mapping-info <ROUTER> --region=<REGION>
gcloud compute routers get-nat-ip-info <ROUTER> --region=<REGION>
```

## 20. Cloud Router, BGP and hybrid connectivity

### P0 checklist
- [ ] Cloud Router role and control-plane nature
- [ ] BGP peer, peer ASN and interface concepts
- [ ] Advertised vs learned routes
- [ ] Custom route advertisements
- [ ] BGP session states and timers (conceptual)
- [ ] HA VPN and high-availability tunnel design
- [ ] VPN tunnel up vs data-plane connectivity working
- [ ] Cloud Interconnect and VLAN attachments
- [ ] Dedicated vs Partner Interconnect (awareness)
- [ ] Redundancy, SLA design and routing priorities
- [ ] Dynamic routing mode and route propagation
- [ ] Asymmetric routing, overlapping CIDRs and MTU considerations

### Troubleshooting scenarios
- [ ] HA VPN tunnel is up but traffic does not pass.
- [ ] BGP session is down or routes are not learned.
- [ ] On-premises can reach GCP but GCP cannot reach on-premises.
- [ ] Interconnect VLAN attachment is up but expected prefix is absent.
- [ ] Route advertisements are missing or more-specific route wins.

### Commands
```bash
gcloud compute routers list
gcloud compute routers get-status <ROUTER> --region=<REGION>
gcloud compute vpn-tunnels list
gcloud compute interconnects attachments list
```

## 21. Private Google Access, PSC, PSA and DNS

### P0 checklist
- [ ] Private Google Access for eligible Google APIs from VMs without external IPs
- [ ] Private Google Access for Google APIs vs Private Service Connect for Google APIs
- [ ] Private Service Connect (PSC) endpoints and service attachments
- [ ] PSC producer/consumer model, forwarding rules and DNS
- [ ] Private Service Access (PSA) and Service Networking peering
- [ ] PSA allocated range and IP exhaustion symptoms
- [ ] PSC vs PSA: when and why to use each
- [ ] Cloud DNS private zones, forwarding zones and peering zones
- [ ] DNS policies and inbound/outbound forwarding (awareness)
- [ ] Split-horizon DNS and private service resolution
- [ ] Endpoint reachability, producer acceptance and firewall/routing checks

### Troubleshooting scenarios
- [ ] VM without external IP cannot access Google APIs.
- [ ] PSC endpoint resolves but connection times out.
- [ ] PSA-backed managed service cannot be reached.
- [ ] Private DNS resolves differently from public DNS.
- [ ] PSA range is exhausted or service networking provisioning fails.

## 22. GCP load balancing and backend connectivity

- [ ] Application Load Balancer vs Network Load Balancer
- [ ] External vs internal load balancers
- [ ] Global vs regional load-balancing scope
- [ ] Proxy-based vs passthrough load balancing (high level)
- [ ] Forwarding rule, target proxy, URL map, backend service and health check
- [ ] Instance groups, zonal NEGs, serverless NEGs and hybrid NEGs
- [ ] Health-check source ranges and firewall rules
- [ ] Backend protocol, port, named ports and serving capacity
- [ ] TLS termination, certificates, SNI and SSL policies
- [ ] HTTP 502, 503 and 504 fault isolation
- [ ] GKE Ingress/Gateway integration (awareness)

### Troubleshooting scenarios
- [ ] Backend is unhealthy even though application responds locally.
- [ ] Load balancer returns 502/503/504.
- [ ] Health check fails due to firewall or wrong port/path.
- [ ] External load balancer works but internal load balancer does not.
- [ ] Serverless NEG backend fails due to application or ingress configuration.

## 23. GKE networking and workload connectivity

### P1 checklist
- [ ] VPC-native GKE and alias IPs
- [ ] Pod and Service secondary IP ranges
- [ ] Node, Pod and Service IP distinction
- [ ] ClusterIP, NodePort and LoadBalancer Services
- [ ] Ingress and Gateway concepts
- [ ] GKE network policies
- [ ] DNS: kube-dns, CoreDNS and NodeLocal DNSCache concepts
- [ ] Pod-to-Pod, Pod-to-Service and Pod-to-internet packet paths
- [ ] Cloud NAT for private nodes / Pod egress considerations
- [ ] IP exhaustion and secondary range utilisation
- [ ] NetworkPolicy vs VPC firewall distinction
- [ ] Container port vs Service targetPort vs nodePort

### Troubleshooting scenarios
- [ ] Pod cannot resolve DNS.
- [ ] Pod can reach Service IP but not backend Pod.
- [ ] GKE nodes are private and workload needs internet egress.
- [ ] Pod IP range is exhausted.
- [ ] NetworkPolicy blocks traffic while VPC firewall allows it.

## 24. GCP observability and network diagnostics

### P0 checklist
- [ ] VPC Flow Logs: purpose, sampling, aggregation and limitations
- [ ] Firewall Rules Logging
- [ ] Cloud Logging and Log Explorer filters
- [ ] Cloud Monitoring metrics, dashboards and alerting
- [ ] Network Intelligence Center
- [ ] Connectivity Tests and route/firewall analysis
- [ ] Performance Dashboard (latency/loss where supported)
- [ ] Packet Mirroring, tcpdump capture filters, pcap handling and Wireshark analysis
- [ ] Correlate timestamps across VM, firewall, NAT, load balancer and application
- [ ] Distinguish control-plane configuration from data-plane evidence

### Useful tools and commands
```bash
gcloud network-management connectivity-tests list
gcloud network-management connectivity-tests describe <TEST>
gcloud logging read '<FILTER>' --limit=50
gcloud monitoring policies list
```

## 25. GCP IAM, service accounts and organisation controls

### P0 checklist
- [ ] Organisation, folder, project and resource IAM inheritance
- [ ] Basic, predefined and custom roles
- [ ] Primitive roles and why least privilege is preferred
- [ ] Service accounts vs human users
- [ ] Service account keys vs attached service accounts
- [ ] Service account impersonation and short-lived credentials
- [ ] Workload Identity Federation for external workloads
- [ ] Service agents and API enablement dependencies
- [ ] IAM Conditions and conditional bindings
- [ ] Deny policies and organisation policies (conceptual)
- [ ] VPC Service Controls: service perimeters, ingress/egress and common denial patterns
- [ ] Cloud KMS IAM and key-level permissions
- [ ] Audit Logs: Admin Activity, Data Access and System Event
- [ ] Policy Troubleshooter and Policy Analyzer

### Troubleshoot GCP permission denied
1. Identify the principal (user, service account or service agent).
2. Identify the exact permission and resource.
3. Check inherited and direct IAM bindings.
4. Check role contents; do not infer permission from role name alone.
5. Check IAM Conditions and deny policies.
6. Check organisation policy and VPC Service Controls where relevant.
7. Check service account impersonation and token scope/context.
8. Review audit logs for the denied operation.
9. Grant the narrowest required permission and retest.

### Commands
```bash
gcloud projects get-iam-policy <PROJECT_ID>
gcloud projects get-ancestors <PROJECT_ID>
gcloud iam service-accounts list --project=<PROJECT_ID>
gcloud iam service-accounts get-iam-policy <SERVICE_ACCOUNT>
gcloud logging read 'protoPayload.status.code=7' --limit=50
```

## 26. GCP cost optimisation topics

- [ ] Cloud NAT usage and data-processing cost
- [ ] Network egress pricing: internet, inter-region and cross-zone patterns
- [ ] Cloud Storage access patterns and location selection
- [ ] Private Google Access / PSC where appropriate to avoid public egress paths
- [ ] Load balancer and forwarding-rule cost awareness
- [ ] Cloud Logging ingestion, retention and exclusions
- [ ] VPC Flow Logs sampling and aggregation trade-offs
- [ ] GKE IP range planning and avoiding unnecessary network resources
- [ ] Billing reports, labels, budgets and alerts
- [ ] Measure before/after; preserve security, availability and compliance

---

# PART D — AWS NETWORKING (SECONDARY / PANEL-SPECIFIC COMPARISON)

## 27. AWS VPC architecture and subnetting

- [ ] VPC and CIDR planning
- [ ] Public and private subnets
- [ ] A subnet is not inherently public/private; routes determine reachability
- [ ] Availability Zones and subnet scope
- [ ] Route table association: main vs explicit
- [ ] Local VPC route
- [ ] Longest-prefix match
- [ ] Overlapping CIDRs
- [ ] VPC peering limitations and non-transitive routing

## 28. Route tables, Internet Gateway and NAT Gateway

### P0 checklist
- [ ] Internet Gateway attachment and public-subnet route
- [ ] Public IPv4 address / Elastic IP requirement for IPv4 internet reachability
- [ ] Private subnet default route to NAT Gateway
- [ ] NAT Gateway placement and AZ design
- [ ] NAT Gateway outbound connectivity and unsolicited inbound limitations
- [ ] Return traffic and connection tracking
- [ ] NAT instance vs NAT Gateway (awareness)
- [ ] Route-table troubleshooting
- [ ] Cross-AZ NAT traffic and resilience/cost considerations
- [ ] IPv6 egress-only internet gateway

**Typical public-subnet route table**
```text
Destination       Target
VPC-CIDR          local
0.0.0.0/0         igw-xxxxxxxx
```

**Typical private-subnet route table**
```text
Destination       Target
VPC-CIDR          local
0.0.0.0/0         nat-xxxxxxxx
```

### Scenarios
- [ ] EC2 in public subnet cannot access internet.
- [ ] EC2 in private subnet cannot download packages.
- [ ] NAT Gateway exists but traffic times out.
- [ ] Public IP exists but instance is unreachable.
- [ ] One AZ has a connectivity issue due to NAT design.

## 29. Security Groups vs Network ACLs

| Feature | Security Group | Network ACL |
|---|---|---|
| Scope | Network interface/resource | Subnet |
| Behaviour | Stateful | Stateless |
| Rules | Allow rules | Allow and deny |
| Return traffic | Automatically allowed for tracked connections | Must be allowed explicitly |
| Evaluation | All applicable allow rules | Ordered rules; first match |

### P0 checklist
- [ ] Inbound vs outbound rules
- [ ] Stateful vs stateless filtering
- [ ] Ephemeral return ports for NACLs
- [ ] NACL rule priority and first-match
- [ ] Security Group references
- [ ] Source/destination CIDR selection
- [ ] SG vs NACL vs OS firewall
- [ ] Timeout vs connection refused
- [ ] Least privilege and rule hygiene

## 30. AWS connectivity and network security components

- [ ] VPC Flow Logs and accepted/rejected traffic
- [ ] Reachability Analyzer purpose
- [ ] VPC peering and route exchange
- [ ] Transit Gateway fundamentals
- [ ] Site-to-Site VPN basics
- [ ] Direct Connect fundamentals
- [ ] Route propagation and static routes
- [ ] VPC DNS support and DNS hostnames
- [ ] Route 53 private hosted zones and Resolver endpoints
- [ ] AWS Network Firewall (awareness)
- [ ] Load balancer security groups and target health checks

---

# STORAGE, CAPACITY AND AUTOSCALING

## Storage troubleshooting
- [ ] Separate capacity problems from performance/latency problems.
- [ ] Check filesystem space, inode utilisation, disk latency, IOPS and throughput.
- [ ] Understand block storage vs object storage vs shared file storage.
- [ ] Correlate storage metrics with application latency and host symptoms.

```bash
df -h
df -i
lsblk
lsblk -f
mount
iostat -xz 1 5
```

## Autoscaling
- [ ] Horizontal vs vertical scaling.
- [ ] Signals: CPU, memory, request rate, queue depth and custom metrics.
- [ ] Minimum/maximum capacity, cooldown/stabilisation, health checks and scaling limits.
- [ ] Reasons scaling may fail: metric missing, threshold not reached, cooldown, quota/capacity, permissions or unhealthy instances.
- [ ] GCP: Managed Instance Group autoscaling and GKE Horizontal Pod Autoscaler.
- [ ] AWS: EC2 Auto Scaling Groups and scaling policies.

**Practice:** high storage latency with free disk space; VM not scaling despite high CPU; scaling out but latency persists due to a downstream bottleneck.

---

# PART E — CLOUD COST, PRIVATE CONNECTIVITY AND IAM (GCP-FIRST, AWS COMPARISONS)

## 31. NAT cost optimisation — GCP and AWS comparison

### P0 checklist
- [ ] NAT hourly and data-processing cost components
- [ ] Identify traffic volume/destination using VPC Flow Logs and cost data
- [ ] Avoid routing AWS service traffic through NAT when a suitable VPC endpoint exists
- [ ] S3 and DynamoDB Gateway Endpoints
- [ ] Interface Endpoints powered by PrivateLink
- [ ] Compare endpoint hourly/data-processing charges with NAT charges
- [ ] Correct endpoint, DNS, route and security configuration
- [ ] Same-AZ routing and cross-AZ data-transfer cost
- [ ] Avoid unnecessary public internet egress
- [ ] Validate usage and cost after changes

### Scenario: S3 traffic through NAT

1. Confirm destination traffic and current route.
2. Check whether an S3 Gateway Endpoint is suitable.
3. Add the endpoint and associate correct route tables.
4. Validate endpoint policy and bucket/IAM permissions.
5. Test DNS and object access.
6. Confirm S3 traffic no longer traverses NAT.
7. Monitor NAT bytes and cost impact.

## 32. PrivateLink and VPC endpoints

- [ ] What PrivateLink solves
- [ ] Interface VPC Endpoints
- [ ] Gateway VPC Endpoints
- [ ] Gateway Load Balancer Endpoint (awareness)
- [ ] Endpoint ENIs and private DNS
- [ ] Endpoint policies and security groups
- [ ] Provider endpoint service and consumer endpoint
- [ ] Acceptance and allowed principals
- [ ] PrivateLink vs VPC peering vs VPN
- [ ] Cost and AZ design considerations

## 33. IAM and service permissions — GCP IAM first, AWS IAM comparison

### P0 checklist
- [ ] IAM users, groups, roles and policies
- [ ] Identity-based vs resource-based policies
- [ ] Trust policy vs permissions policy
- [ ] AssumeRole and STS temporary credentials
- [ ] Cross-account access
- [ ] Explicit Deny overrides Allow
- [ ] Permission boundaries
- [ ] Service Control Policies (SCPs)
- [ ] Session policies (awareness)
- [ ] IAM policy evaluation
- [ ] Least privilege
- [ ] EC2 instance profiles and role credentials
- [ ] IAM Access Analyzer and CloudTrail

### Troubleshoot AccessDenied

- [ ] Identify principal, API action and resource ARN.
- [ ] Inspect identity-based policy.
- [ ] Inspect resource-based policy.
- [ ] Check role trust relationship if assuming a role.
- [ ] Check permissions boundary and SCP.
- [ ] Check session policy and explicit Deny.
- [ ] Check KMS key policy/grants if encryption is involved.
- [ ] Review CloudTrail denied API event.
- [ ] Re-test using least privilege.

---

# PART F — S3 AND CROSS-ACCOUNT ACCESS (AWS PANEL TOPIC)

## 34. S3 fundamentals and security

- [ ] Bucket vs object
- [ ] Bucket ARN vs object ARN
- [ ] IAM identity policy vs bucket policy
- [ ] S3 Block Public Access
- [ ] Object Ownership and ACLs
- [ ] Versioning and lifecycle
- [ ] SSE-S3 vs SSE-KMS
- [ ] KMS key policy and grants
- [ ] VPC endpoint policy
- [ ] S3 Gateway Endpoint routing
- [ ] CloudTrail data events (awareness)
- [ ] S3 access logging and request error investigation

## 35. Cross-account S3 bucket access

### P0 checklist
- [ ] Consumer Account A and bucket-owner Account B
- [ ] Consumer identity policy
- [ ] Bucket-owner resource policy
- [ ] Cross-account role assumption pattern
- [ ] Role trust policy
- [ ] `s3:ListBucket` vs `s3:GetObject` / `s3:PutObject`
- [ ] Bucket ARN vs object ARN
- [ ] Explicit Deny and Block Public Access
- [ ] Object Ownership and ACL considerations
- [ ] SSE-KMS key policy and decrypt permissions
- [ ] VPC endpoint policy
- [ ] Region and endpoint correctness
- [ ] CloudTrail and S3 error investigation

### Illustrative consumer identity policy
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:ListBucket"],
      "Resource": "arn:aws:s3:::example-shared-bucket"
    },
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject"],
      "Resource": "arn:aws:s3:::example-shared-bucket/*"
    }
  ]
}
```

The bucket-owner account must also grant the relevant consumer principal access in its bucket policy. If SSE-KMS is used, validate the KMS key policy and cryptographic permissions.

```bash
aws sts get-caller-identity
aws s3 ls s3://example-shared-bucket
aws s3 cp s3://example-shared-bucket/path/file.txt .
aws s3api get-bucket-policy --bucket example-shared-bucket
aws s3api get-public-access-block --bucket example-shared-bucket
```

---

# PART G — TLS, CERTIFICATES AND IDENTITY

## 36. SSL/TLS fundamentals

### P0 checklist
- [ ] SSL is deprecated; modern systems use TLS
- [ ] Encryption, integrity and authentication
- [ ] ClientHello and ServerHello
- [ ] TLS version and cipher-suite negotiation
- [ ] Certificate chain and trust store
- [ ] Certificate SAN, CN and hostname validation
- [ ] Certificate expiry and not-before date
- [ ] SNI and virtual hosting
- [ ] ALPN and HTTP/2 negotiation (awareness)
- [ ] Client certificate and mutual TLS (mTLS)
- [ ] Private key vs public key
- [ ] Root, intermediate and leaf certificates
- [ ] CRL and OCSP (awareness)
- [ ] TLS termination at load balancer, proxy or web server

## 37. TLS handshake and failure troubleshooting

### High-level TLS 1.2 handshake
1. ClientHello: supported versions, cipher suites, random and extensions.
2. ServerHello: selected parameters.
3. Server sends certificate and related handshake messages as required by key exchange.
4. Client validates certificate chain and hostname.
5. Key agreement establishes shared traffic secrets.
6. Finished messages verify the handshake.
7. Encrypted application data begins.

TLS 1.3 has a shorter handshake and different message flow. Know the high-level difference.

### Common failure causes
- [ ] Expired certificate
- [ ] Hostname/SAN mismatch
- [ ] Missing intermediate certificate
- [ ] Untrusted root CA
- [ ] No compatible TLS version
- [ ] No common cipher suite
- [ ] SNI mismatch
- [ ] Incorrect system time
- [ ] Missing/rejected mTLS client certificate
- [ ] Proxy/load balancer TLS configuration
- [ ] DNS points to wrong endpoint
- [ ] Network device terminates or interferes with TLS

### Commands
```bash
curl -v https://example.com
openssl s_client -connect example.com:443 -servername example.com -showcerts
openssl s_client -connect example.com:443 -tls1_2 -servername example.com
openssl x509 -in certificate.pem -noout -subject -issuer -dates -ext subjectAltName
date -u
```

### TLS failure investigation
1. Capture exact error and timestamp.
2. Verify DNS and destination IP.
3. Check TCP connectivity to 443.
4. Inspect handshake with `openssl s_client`.
5. Validate chain, hostname, dates and SNI.
6. Compare client/server TLS versions and ciphers.
7. Check proxy, load balancer and server logs.
8. Compare a known-good client and failing client.

## 38. SSO, Kerberos, LDAP and Microsoft Entra ID

### SSO
- [ ] Authentication vs authorisation
- [ ] Identity Provider (IdP) vs Service Provider (SP)
- [ ] SAML 2.0 flow
- [ ] OpenID Connect (OIDC) vs OAuth 2.0
- [ ] Redirects, assertions, tokens and claims
- [ ] MFA and Conditional Access (awareness)
- [ ] Invalid audience, issuer, signature, expiry, clock skew and redirect URI errors

### Kerberos
- [ ] Ticket-based authentication
- [ ] Key Distribution Center (KDC)
- [ ] Authentication Service (AS)
- [ ] Ticket Granting Ticket (TGT)
- [ ] Ticket Granting Service (TGS)
- [ ] Service ticket and SPN
- [ ] Time synchronisation and clock skew
- [ ] Keytab and service principal (awareness)

### LDAP
- [ ] Directory service and hierarchical entries
- [ ] Bind, search and authentication
- [ ] Distinguished Name (DN), Base DN, OU and CN
- [ ] LDAP vs LDAPS
- [ ] Ports 389 and 636
- [ ] Bind credentials, certificate trust and connectivity troubleshooting

### Microsoft Entra ID (formerly Azure AD)
- [ ] Tenant, users, groups and enterprise applications
- [ ] App registrations and service principals
- [ ] SAML and OIDC federation
- [ ] Conditional Access and MFA (awareness)
- [ ] Claims, roles and group assignment
- [ ] Entra ID vs on-premises Active Directory

## 39. Hive Metastore and data access

- [ ] What Hive Metastore stores: databases, tables, schemas, partitions and metadata
- [ ] Metastore vs actual data storage
- [ ] Managed vs external table concepts
- [ ] Metastore service and backing relational database (high level)
- [ ] Authentication and authorisation integration
- [ ] Network connectivity and DNS to metastore
- [ ] JDBC connectivity and TLS trust
- [ ] Permission and credential issues
- [ ] Metadata unavailable vs underlying data unavailable
- [ ] Unity Catalog vs legacy Hive Metastore (conceptual, if Databricks context arises)

---

# JAVA, JVM AND APPLICATION SERVER TROUBLESHOOTING

## Java and JVM fundamentals
- [ ] Identify the Java process, command line, runtime version and service owner.
- [ ] Understand heap vs non-heap memory, young/old generation, metaspace and garbage collection.
- [ ] Recognise high CPU, memory pressure, `OutOfMemoryError`, long GC pauses and thread exhaustion.
- [ ] Correlate application symptoms with JVM, host and dependency metrics.

```bash
ps -ef | grep '[j]ava'
jps -lv
jstat -gcutil <pid> 1s 10
jcmd <pid> VM.version
jcmd <pid> VM.flags
jcmd <pid> GC.heap_info
jcmd <pid> Thread.print
```

## Thread dumps
A thread dump is a point-in-time view of Java threads, their states, stack traces and lock/wait information. Use it to investigate hangs, deadlocks, blocked threads and thread-pool exhaustion.

- [ ] Capture multiple thread dumps several seconds apart and compare them.
- [ ] Understand `RUNNABLE`, `BLOCKED`, `WAITING` and `TIMED_WAITING`.
- [ ] Look for deadlock reports, repeated stack traces, lock contention and slow dependencies.
- [ ] Correlate thread IDs with OS-level CPU; `RUNNABLE` alone does not prove high CPU.

```bash
jcmd <pid> Thread.print
jstack -l <pid>
top -H -p <pid>
ps -L -p <pid> -o pid,tid,pcpu,stat,comm
```

**High-CPU Java troubleshooting:** confirm impact/time → identify Java PID → find hot threads with `top -H` → capture multiple dumps → correlate hot thread IDs and stack traces → check GC, locks, pools and downstream latency → validate a safe mitigation.

## Application server troubleshooting
- [ ] Check service status, startup logs, listening ports and recent configuration changes.
- [ ] Investigate failed deployments, missing environment variables/secrets, certificates and file permissions.
- [ ] Check worker/thread pools, database connection pools and downstream timeouts.
- [ ] Distinguish process health from application readiness and end-user availability.
- [ ] Correlate proxy/load-balancer logs with application access and error logs.

```bash
systemctl status <service>
journalctl -u <service> --since "30 minutes ago"
ss -lntp
curl -vk https://127.0.0.1:<port>/health
```

**Practice:** thread dump purpose; deadlock identification; heap vs non-heap; `OutOfMemoryError`; high JVM CPU; application running but returning 503; slow database vs exhausted connection pool.

---

# PART H — WEB SERVER, HTTP AND API TROUBLESHOOTING (GCP-FIRST, EC2 COMPARISON)

## 40. Web server on Compute Engine / EC2

### P0 checklist
- [ ] EC2 instance state and system status checks
- [ ] Public/private IP and subnet route
- [ ] IGW / NAT route
- [ ] Security Group inbound/outbound
- [ ] NACL inbound/outbound and ephemeral ports
- [ ] OS firewall: iptables, nftables, firewalld, ufw
- [ ] Web server process: Apache / Nginx
- [ ] Listening address and port
- [ ] Application health and backend dependencies
- [ ] DNS record and hostname
- [ ] TLS certificate and virtual host configuration
- [ ] EC2 user data and cloud-init logs
- [ ] Instance logs and system journal
- [ ] Load balancer target health checks (if present)

### Commands
```bash
systemctl status nginx
systemctl status httpd
systemctl status apache2
ss -tulpen
curl -v http://127.0.0.1
curl -v http://<private-ip>
nginx -t
apachectl configtest
journalctl -u nginx
journalctl -u httpd
```

### Troubleshooting sequence
1. Confirm EC2 state and status checks.
2. Confirm DNS resolves to the intended endpoint.
3. Verify route table and IGW/NAT design.
4. Verify Security Group and NACL.
5. Verify OS firewall.
6. Confirm web server is running and listening on correct address/port.
7. Test locally with `curl`.
8. Inspect web-server and application logs.
9. Check backend dependencies and health checks.
10. Validate externally and check TLS for HTTPS.

## 41. HTTP status codes

- [ ] `200`: Success
- [ ] `301/302`: Redirect
- [ ] `400`: Bad Request
- [ ] `401`: Unauthenticated
- [ ] `403`: Forbidden
- [ ] `404`: Not Found
- [ ] `408`: Request Timeout
- [ ] `429`: Too Many Requests
- [ ] `500`: Internal Server Error
- [ ] `502`: Bad Gateway
- [ ] `503`: Service Unavailable
- [ ] `504`: Gateway Timeout

A status code alone does not prove which component failed. Correlate proxy, load balancer and application logs.

## 42. API troubleshooting

- [ ] REST API fundamentals
- [ ] GET, POST, PUT, PATCH and DELETE
- [ ] Idempotency and safe methods
- [ ] Headers, body, query and path parameters
- [ ] API keys, Basic, Bearer tokens and OAuth 2.0
- [ ] HTTP status codes
- [ ] TLS and DNS dependencies
- [ ] Connection timeout vs read timeout
- [ ] Retries, backoff and rate limits
- [ ] Pagination and request size limits
- [ ] Correlation IDs / request IDs
- [ ] JSON parsing and schema errors

```bash
curl -v https://api.example.com/health
curl -i -X GET https://api.example.com/resource
curl -i -X POST https://api.example.com/resource \
  -H 'Content-Type: application/json' \
  -d '{"name":"test"}'
```

## 43. Reading error traces and logs

- [ ] Identify the first meaningful error, not just the final exception
- [ ] Separate root cause from cascading errors
- [ ] Identify timestamp, thread/process, host, request ID and component
- [ ] Recognise timeout, refused, reset, DNS and TLS errors
- [ ] Distinguish authentication vs authorisation
- [ ] Trace nested exceptions and stack traces
- [ ] Correlate client, proxy, server and dependency logs
- [ ] Redact tokens, credentials, personal data and secrets before sharing traces

---

# DATABASE CONCEPTS — SQL, RDS AND NOSQL

## Relational database and RDS fundamentals
- [ ] Tables, rows, columns, primary/foreign keys and indexes.
- [ ] `SELECT`, `WHERE`, `JOIN`, `GROUP BY`, `HAVING`, `ORDER BY` and aggregates.
- [ ] Transactions and ACID at a high level.
- [ ] Index trade-offs: read performance vs write/storage overhead.
- [ ] Connection limits, pooling, slow queries, locks and database availability.
- [ ] Managed database responsibilities: provider-managed infrastructure vs customer-managed schema, queries, access and workload configuration.
- [ ] AWS RDS concepts are explicitly listed in the recruiting guide; be ready to discuss equivalent managed database concepts in GCP.

## NoSQL fundamentals
- [ ] Key-value, document, wide-column and graph data models.
- [ ] Relational vs NoSQL trade-offs.
- [ ] Partition keys/sharding, replication and consistency at a high level.
- [ ] Choose based on access patterns, consistency, scale and query requirements.
- [ ] Be transparent about conceptual knowledge vs hands-on experience.

**Practice:** database connection timeout; slow query; high database CPU; distinguish database bottleneck from application connection-pool exhaustion.

---

# PART I — SQL AND BASIC CODING

## 44. SQL

### P0 checklist
- [ ] SELECT, WHERE, ORDER BY, LIMIT
- [ ] AND, OR, IN, BETWEEN, LIKE
- [ ] NULL handling: IS NULL / IS NOT NULL
- [ ] COUNT, SUM, AVG, MIN, MAX
- [ ] GROUP BY and HAVING
- [ ] INNER JOIN and LEFT JOIN
- [ ] Join keys and duplicate rows
- [ ] Subqueries and CTEs
- [ ] CASE WHEN and DISTINCT
- [ ] ROW_NUMBER, RANK and DENSE_RANK
- [ ] Find duplicates
- [ ] Second-highest salary
- [ ] Filtering and aggregation order
- [ ] Basic indexes and query plans

### Practice
- [ ] Find the second-highest salary.
- [ ] Find duplicate email addresses.
- [ ] Count employees by department.
- [ ] Find employees without a matching department.
- [ ] Find top three salaries in each department.
- [ ] Find customers with no orders.
- [ ] Explain WHERE vs HAVING.
- [ ] Explain INNER JOIN vs LEFT JOIN.
- [ ] Explain NULL behaviour in comparisons and aggregates.

## 45. Python / basic coding

### P0 checklist
- [ ] Variables, strings, numbers and booleans
- [ ] Lists, tuples, sets and dictionaries
- [ ] if/else and loops
- [ ] Functions and return values
- [ ] String manipulation
- [ ] File read/write
- [ ] Exception handling
- [ ] JSON parsing
- [ ] HTTP requests basics
- [ ] Exit codes and subprocess basics
- [ ] Log parsing and counting
- [ ] Basic time-complexity awareness

### Practice
- [ ] Count word frequency in a string.
- [ ] Find duplicates in a list.
- [ ] Find largest and second-largest number.
- [ ] Reverse a string.
- [ ] Read a log file and count ERROR lines.
- [ ] Parse JSON and handle missing keys safely.
- [ ] Write a TCP port reachability checker with timeout/error handling.
- [ ] Explain a short code snippet line by line.

---

# PART J — DEVOPS, CI/CD AND INFRASTRUCTURE AUTOMATION

## DevOps fundamentals and delivery lifecycle

**Interview objective:** Explain how code moves safely from a developer's change to a monitored production deployment, and how you troubleshoot failures at each stage.

### 1. DevOps principles and workflow

- [ ] DevOps as collaboration, automation, feedback and shared ownership—not just a toolset
- [ ] Continuous Integration (CI) vs Continuous Delivery vs Continuous Deployment
- [ ] Typical flow: plan → code → commit → build → test → package → scan → deploy → verify → monitor
- [ ] Immutable artifacts and environment promotion
- [ ] Deployment strategies: rolling, recreate, blue/green and canary
- [ ] Rollback vs roll-forward; define health checks and rollback criteria
- [ ] Reduce deployment risk with small changes, automated tests and progressive delivery

### 2. Git and source control

```bash
git status
git clone <repository-url>
git switch -c feature/my-change
git add .
git commit -m "Add health check"
git fetch
git pull --rebase
git log --oneline --graph --decorate
git diff
git show <commit>
git revert <commit>
```

- [ ] Working tree, staging area, commit and remote repository
- [ ] Branching, pull requests, code review and merge conflicts
- [ ] `git revert` vs `git reset`; explain why revert is safer for shared history
- [ ] Tags and release versioning
- [ ] Never commit secrets; use secret scanning and managed secret stores

### 3. CI/CD pipelines — Cloud Build, Jenkins and GitHub Actions

- [ ] Pipeline stages: checkout, dependency install, lint, unit test, build, scan, publish, deploy and smoke test
- [ ] Build once and promote the same artifact across environments
- [ ] Pipeline triggers: push, pull request, tag, manual approval and scheduled run
- [ ] Pipeline variables, secrets, service identities and least-privilege permissions
- [ ] Artifact Registry / container registry and immutable image tags or digests
- [ ] Approval gates, environment protection, audit logs and deployment identity
- [ ] Handle flaky tests, failed builds, unavailable runners and deployment timeouts

**GCP focus — Cloud Build**
- [ ] Explain `cloudbuild.yaml`: steps, images, args, substitutions, secrets and artifacts
- [ ] Explain the identity Cloud Build uses and the IAM permissions it needs
- [ ] Build a Docker image and push it to Artifact Registry
- [ ] Deploy to a target such as GKE or Cloud Run, with appropriate approvals and validation
- [ ] Troubleshoot build logs, wrong Dockerfile/context path, missing permissions, image push failures and deployment errors

Example simplified pipeline:

```yaml
steps:
  - name: 'gcr.io/cloud-builders/docker'
    args: ['build', '-t', 'us-central1-docker.pkg.dev/PROJECT/REPO/app:${SHORT_SHA}', '.']
  - name: 'gcr.io/cloud-builders/docker'
    args: ['push', 'us-central1-docker.pkg.dev/PROJECT/REPO/app:${SHORT_SHA}']
images:
  - 'us-central1-docker.pkg.dev/PROJECT/REPO/app:${SHORT_SHA}'
```

Treat this as an illustrative build-and-push example; deployment, tests, scanning, substitutions and IAM must be configured for the actual environment.

### 4. Terraform and Infrastructure as Code

- [ ] Why IaC: repeatability, reviewability, version control and reduced configuration drift
- [ ] Terraform workflow: `init` → `fmt` → `validate` → `plan` → review → `apply`
- [ ] Providers, resources, data sources, variables, outputs and modules
- [ ] State file purpose; local vs remote state and state locking
- [ ] State drift, import, refresh behaviour and safe state operations
- [ ] `count` vs `for_each`; implicit and explicit dependencies
- [ ] Module inputs/outputs and reusable environment design
- [ ] Sensitive variables and secret handling; do not store plaintext secrets in source control or state without appropriate protection
- [ ] Separate projects/environments and least-privilege deployment identities
- [ ] Plan review, approval and controlled apply in CI/CD

```bash
terraform init
terraform fmt -check
terraform validate
terraform plan -out=tfplan
terraform show tfplan
terraform apply tfplan
terraform output
terraform state list
```

**GCP interview examples**
- Provision a VPC, subnet, firewall rule, service account and VM using Terraform.
- Explain how you would manage remote state securely and enable locking.
- A plan unexpectedly wants to replace a production resource. What do you do? Stop, inspect the plan and configuration/provider changes, identify immutable arguments or drift, and do not apply until the replacement is understood and approved.
- A resource was created manually. Explain import and how you reconcile configuration with the real resource.

### 5. Docker and container fundamentals

- [ ] Image vs container; registry vs runtime
- [ ] Dockerfile instructions: `FROM`, `WORKDIR`, `COPY`, `RUN`, `ENV`, `EXPOSE`, `USER`, `CMD`, `ENTRYPOINT`
- [ ] Build context, layers, caching and `.dockerignore`
- [ ] Port publishing, container networking and persistent volumes
- [ ] Environment variables and secrets
- [ ] Multi-stage builds, small trusted base images and non-root execution
- [ ] Image tagging, scanning and image digest
- [ ] Container exits, restart loops, logs and resource limits

```bash
docker build -t app:v1 .
docker images
docker run -d --name app -p 8080:8080 app:v1
docker ps -a
docker logs app
docker exec -it app sh
docker inspect app
docker stats
docker stop app
```

**Troubleshooting sequence:** inspect container state and exit code → read logs → inspect configuration/environment → verify port binding and listener → test dependencies/DNS/network → check CPU/memory limits and filesystem → reproduce with the same image digest.

### 6. Kubernetes and GKE operations

- [ ] Cluster, node, Pod, Deployment, ReplicaSet, StatefulSet, DaemonSet and Job
- [ ] Service types: ClusterIP, NodePort and LoadBalancer
- [ ] Ingress / Gateway concepts and GKE load-balancer integration
- [ ] ConfigMap, Secret, ServiceAccount, RBAC and Workload Identity
- [ ] Requests, limits, scheduling, probes and autoscaling
- [ ] Rolling updates, rollout status, history and rollback
- [ ] Pod lifecycle: Pending, Running, CrashLoopBackOff, ImagePullBackOff and OOMKilled
- [ ] DNS, CNI, Pod IP ranges, Services and NetworkPolicy
- [ ] GKE private cluster and control-plane / node access concepts

```bash
kubectl get nodes -o wide
kubectl get pods -A -o wide
kubectl describe pod <pod> -n <namespace>
kubectl logs <pod> -n <namespace> --previous
kubectl get events -A --sort-by=.lastTimestamp
kubectl get svc,deploy,ingress -A
kubectl rollout status deployment/<name> -n <namespace>
kubectl rollout history deployment/<name> -n <namespace>
kubectl rollout undo deployment/<name> -n <namespace>
kubectl top nodes
kubectl top pods -A
```

**Common scenarios**
- [ ] Pod is Pending: inspect events, resource requests, node capacity, taints/tolerations, affinity and PVC binding.
- [ ] Pod is CrashLoopBackOff: inspect current/previous logs, exit code, command, config, dependencies and probes.
- [ ] ImagePullBackOff: verify image name/tag/digest, registry access, image pull credentials and network path.
- [ ] Service has no endpoints: check selectors, Pod labels/readiness and target port.
- [ ] Pod cannot reach an external service: trace DNS, Pod/node routing, NetworkPolicy, firewall, NAT and remote allowlists.
- [ ] Rollout is stuck: inspect Deployment/ReplicaSet/Pod events, readiness probes, capacity and image availability before rollback.

### 7. Configuration management, automation and scripting

- [ ] Ansible inventory, playbooks, tasks, handlers, variables and idempotency
- [ ] SSH connectivity and privilege escalation for Ansible
- [ ] Bash fundamentals: exit codes, `set -euo pipefail`, quoting, loops, conditions and functions
- [ ] Python basics for API calls, JSON parsing and log automation
- [ ] Make scripts safe: validate inputs, log actions, handle errors and avoid exposing secrets

### 8. Monitoring, reliability and operational readiness

- [ ] Golden signals: latency, traffic, errors and saturation
- [ ] Metrics vs logs vs traces; correlate using timestamps and request/trace IDs
- [ ] SLIs, SLOs, error budgets and alert quality
- [ ] Liveness vs readiness vs startup probes
- [ ] Capacity planning, autoscaling and resource requests/limits
- [ ] Incident response, rollback, post-incident review and prevention
- [ ] GCP Cloud Monitoring, Cloud Logging, Error Reporting and alerting basics
- [ ] Avoid noisy alerts; alert on actionable symptoms and customer impact

### DevOps interview practice

- [ ] Walk through a commit-to-production CI/CD pipeline.
- [ ] A pipeline can build an image but cannot push to Artifact Registry. How do you troubleshoot IAM?
- [ ] Terraform plan proposes deleting a production resource. What do you do?
- [ ] A Docker container exits immediately. How do you investigate?
- [ ] A GKE Pod is in CrashLoopBackOff. Explain your diagnostic sequence.
- [ ] A deployment is successful but users receive 502/503. Trace the issue across readiness, Service endpoints, load balancer and application logs.
- [ ] How do you roll back a failed release safely?
- [ ] How do you protect secrets in Git, CI/CD and Terraform?
- [ ] Explain how you would implement a canary deployment and decide whether to continue or roll back.
- [ ] How do you monitor a service after deployment?

---

# PART J — SUPPORT PROCESS AND CUSTOMER HANDLING

## 46. Technical support process

- [ ] Case intake and problem statement
- [ ] Business impact and severity
- [ ] Scope, affected users and start time
- [ ] Reproduction and evidence gathering
- [ ] Hypothesis-driven troubleshooting
- [ ] Mitigation vs permanent resolution
- [ ] Escalation to specialist / engineering teams
- [ ] Regular customer updates
- [ ] Case ownership and handover
- [ ] RCA and preventive actions
- [ ] Knowledge-base documentation

## 47. Customer communication

Prepare concise real examples for:
- [ ] Handling an upset customer during an outage
- [ ] Explaining a delay without unsupported promises
- [ ] Communicating when root cause is unknown
- [ ] Requesting logs/traces safely
- [ ] Explaining a workaround and its risks
- [ ] Managing customer disagreement
- [ ] Coordinating with engineering
- [ ] Handing over a case across time zones
- [ ] Explaining a technical issue to a non-technical stakeholder

### Incident update template
```text
Impact:
[What is affected and who is impacted]

Current findings:
[Evidence collected and what it indicates]

Actions taken:
[Mitigation or diagnostic steps completed]

Next steps:
[Next action and owner]

Next update:
[Specific time for the next customer update]
```

## 48. Behavioural and senior-support questions

Prepare concise STAR examples for a high-impact incident, difficult escalation, disagreement with Engineering, process improvement/automation, mentoring, and a decision made with incomplete information. Use Situation, Task, Action and Result; emphasise your own contribution and quantify outcomes only when accurate. Connect examples naturally to Customer obsessed, Raise the bar, First principles, Truth-seeking, Bias for action and Company first.


- [ ] Tell me about a high-severity production incident you owned.
- [ ] How do you prioritise multiple critical cases?
- [ ] How do you handle a frustrated customer?
- [ ] Describe a time you disagreed with an engineering team.
- [ ] How do you mentor junior engineers?
- [ ] How do you ensure a good handover?
- [ ] How do you distinguish mitigation from root cause?
- [ ] What do you do when you cannot reproduce an issue?
- [ ] How do you manage a case when the customer is unresponsive?
- [ ] Describe a process improvement you introduced.

Use real examples from your support experience. Do not claim production experience with tools or platforms you have not used.

---

# PART K — HIGH-PROBABILITY END-TO-END SCENARIOS

## 49. Linux and Unix
- [ ] Linux CPU is high; identify process and root cause.
- [ ] Memory is exhausted; determine whether OOM killer acted.
- [ ] Disk is full but directory usage appears low.
- [ ] Inodes are exhausted while disk space remains.
- [ ] SSH times out although instance is running.
- [ ] SSH returns Permission denied.
- [ ] Process is running but service is unavailable.
- [ ] DNS resolution fails on one host.
- [ ] Application port listens locally but is inaccessible remotely.
- [ ] iptables rule blocks required traffic.

## 50. GCP and AWS networking
- [ ] GCP VM without external IP cannot access internet through Cloud NAT.
- [ ] GCP firewall rule allows traffic but a hierarchical firewall policy blocks it.
- [ ] GCP VPN tunnel is up but BGP routes or return path are missing.
- [ ] PSC endpoint resolves but cannot connect to producer service.
- [ ] GKE Pod cannot resolve DNS or reach an external dependency.
- [ ] GCP load balancer backend is unhealthy.
- [ ] EC2 in public subnet cannot access internet.
- [ ] EC2 in private subnet cannot access internet.
- [ ] Security Group allows traffic but connection times out.
- [ ] NACL blocks return traffic due to ephemeral ports.
- [ ] NAT Gateway exists but outbound traffic fails.
- [ ] VPC route points to incorrect target.
- [ ] Application works in one AZ but fails in another.
- [ ] VPC endpoint exists but S3 returns AccessDenied.
- [ ] VPC Flow Logs show rejected traffic.

## 51. Security and identity
- [ ] TLS handshake fails after certificate renewal.
- [ ] Certificate is valid but hostname validation fails.
- [ ] SSO login fails with invalid audience or issuer.
- [ ] Kerberos authentication fails due to clock skew or SPN.
- [ ] LDAP bind fails.
- [ ] IAM role assumption returns AccessDenied.
- [ ] Cross-account S3 GetObject fails.
- [ ] SSE-KMS object decryption is denied.

## 52. Application and data
- [ ] EC2 web server is running but website is unreachable.
- [ ] Local curl works but external request fails.
- [ ] Website returns 502, 503 or 504.
- [ ] API returns 401 vs 403.
- [ ] API returns 429 and clients retry aggressively.
- [ ] SQL join returns duplicate rows.
- [ ] Application cannot connect to database due to DNS, route, firewall or TLS.
- [ ] Error trace shows timeout in a downstream dependency.

---

# PART L — MOCK INTERVIEW QUESTION BANK

## 53. Linux
1. How do you troubleshoot high CPU on Linux?
2. Difference between load average and CPU utilisation?
3. How do you investigate memory pressure and OOM kills?
4. Difference between disk space and inode utilisation?
5. `df` shows 100% but `du` does not. Why?
6. Troubleshoot SSH timeout vs Permission denied.
7. What can `sar` provide?
8. Identify which process owns a listening port.
9. Zombie vs orphan process?
10. Investigate a service that is running but not responding.

## 54. Networking
1. Explain DNS resolution end to end.
2. Difference between TCP and UDP?
3. Explain TCP three-way handshake.
4. Difference between timeout, refused and reset?
5. Explain default route and longest-prefix match.
6. What is ARP?
7. Explain iptables INPUT, OUTPUT and FORWARD.
8. Explain SNAT and DNAT.
9. Use tcpdump to troubleshoot a connection.
10. What is MTU and how does mismatch affect connectivity?

## 55. GCP and AWS
1. Explain GCP global VPCs and regional subnets.
2. How do GCP routes and firewall rules interact?
3. How do you troubleshoot a VM without an external IP that cannot reach the internet?
4. Cloud NAT vs Private Google Access vs PSC: when would you use each?
5. Explain Cloud Router, BGP and HA VPN troubleshooting.
6. Explain PSA vs PSC.
7. How do you troubleshoot an unhealthy GCP load-balancer backend?
8. What tools would you use to troubleshoot GCP connectivity?
9. What is Shared VPC and what can fail across host/service projects?
10. What makes an AWS subnet public or private?
2. Internet Gateway vs NAT Gateway?
3. Security Groups vs NACLs?
4. Why can private EC2 fail to access internet even when NAT exists?
5. How do route tables determine packet forwarding?
6. What is PrivateLink?
7. When would you use an S3 Gateway Endpoint?
8. How would you reduce NAT Gateway costs?
9. IAM trust policy vs permissions policy?
10. Troubleshoot cross-account S3 access.

## 56. TLS and identity
1. Explain a TLS handshake.
2. What happens when a certificate expires?
3. What is SNI?
4. TLS vs mTLS?
5. Explain SSO using SAML or OIDC.
6. What is Kerberos and what is a TGT?
7. What is LDAP?
8. Authentication vs authorisation?
9. What is Hive Metastore?
10. Investigate a TLS handshake failure.

## 57. Applications, SQL and coding
1. What happens when a user opens an HTTPS website?
2. Difference between 401 and 403?
3. Explain 502 vs 503 vs 504.
4. Troubleshoot an API timeout.
5. SQL query for second-highest salary.
6. INNER JOIN vs LEFT JOIN?
7. Python script to count ERROR entries in a log.
8. How do you interpret a stack trace?
9. Identify the first meaningful exception.
10. How do you protect secrets when sharing logs?

### Java, application and database troubleshooting
1. How would you capture and analyse a Java thread dump?
2. How do you investigate high CPU in a JVM process?
3. What is a deadlock and how would you confirm one?
4. What is heap vs non-heap memory?
5. How would you troubleshoot an application server returning 503?
6. How do you distinguish a slow database from an exhausted connection pool?
7. What are common NoSQL data models?
8. What would you inspect if storage latency is high but disk capacity is available?
9. Why might an autoscaling policy fail to add capacity?

### DevOps / CI/CD
1. Explain the stages in a CI/CD pipeline.
2. CI vs Continuous Delivery vs Continuous Deployment?
3. What is Terraform state and why must it be protected?
4. What do you check when Terraform wants to replace a resource?
5. Docker image vs container?
6. How do you troubleshoot a container that exits immediately?
7. What is the difference between a Kubernetes Deployment and Service?
8. How do you troubleshoot CrashLoopBackOff and ImagePullBackOff?
9. How do you perform a safe rollback in Kubernetes?
10. How do you secure secrets in a CI/CD pipeline?

## 58. Customer support
1. Describe a critical incident you handled.
2. How do you handle a frustrated customer?
3. How do you communicate when root cause is unknown?
4. When do you escalate to engineering?
5. How do you run a technical war room?
6. What should an RCA contain?
7. How do you manage competing priorities?
8. How do you ensure ownership during handover?

---

# PART M — FINAL READINESS CHECKLIST

## 59. Thursday EOD: must explain without notes

- [ ] Linux CPU, memory, disk and inode troubleshooting
- [ ] Process tables, file descriptors and service troubleshooting
- [ ] SSH troubleshooting
- [ ] `sar` and historical performance analysis
- [ ] DNS resolution and caching
- [ ] Routing, TCP/UDP and packet flow
- [ ] iptables chains, stateful rules, SNAT and DNAT
- [ ] GCP global VPC, regional subnets, routes and Shared VPC
- [ ] GCP firewall rules, hierarchical firewall policies and logging
- [ ] Cloud NAT, Cloud Router, BGP, HA VPN and Interconnect
- [ ] Private Google Access, PSC, PSA and Cloud DNS
- [ ] GCP load balancing, health checks and GKE networking
- [ ] GCP IAM, service accounts, impersonation, organisation policies and VPC Service Controls
- [ ] GCP network diagnostics: Flow Logs, Connectivity Tests and Network Intelligence Center
- [ ] AWS VPC, public/private subnet and route tables
- [ ] Security Groups vs NACLs; IGW vs NAT Gateway
- [ ] NAT cost optimisation, VPC endpoints and PrivateLink
- [ ] AWS IAM roles, trust policy and cross-account access
- [ ] Cross-account S3 and KMS permissions
- [ ] TLS handshake and certificate troubleshooting
- [ ] SSO, Kerberos, LDAP and Entra ID fundamentals
- [ ] Hive Metastore fundamentals
- [ ] EC2 web-server troubleshooting
- [ ] API methods, status codes and error traces
- [ ] SQL joins, aggregation and common queries
- [ ] Python fundamentals and one log-parsing exercise
- [ ] Customer communication and incident ownership

## 60. Quick command reference

| Area | Commands |
|---|---|
| CPU | `top`, `uptime`, `mpstat`, `sar -u`, `pidstat` |
| Memory | `free -h`, `vmstat`, `ps aux --sort=-%mem`, `dmesg` |
| Disk | `df -h`, `df -i`, `du`, `lsblk`, `iostat` |
| Processes | `ps`, `pgrep`, `pstree`, `lsof`, `kill` |
| Services/logs | `systemctl`, `journalctl`, `dmesg` |
| SSH | `ssh -vvv`, `ss`, `nc`, `journalctl -u ssh` |
| IP/routing | `ip addr`, `ip route`, `ip route get`, `ip neigh` |
| DNS | `dig`, `getent hosts`, `nslookup`, `resolvectl` |
| Connectivity | `ping`, `traceroute`, `tracepath`, `mtr`, `nc`, `curl` |
| Packet capture | `tcpdump -D`, `tcpdump -i any -nn`, `tcpdump -s 0 -w file.pcap`, `tcpdump -r file.pcap`, Wireshark, `tshark` |
| Firewall | `iptables -L -n -v`, `iptables -S`, `nft list ruleset` |
| TLS | `openssl s_client`, `openssl x509`, `curl -v` |
| GCP network | `gcloud compute networks list`, `gcloud compute routes list`, `gcloud compute firewall-rules list` |
| GCP hybrid | `gcloud compute routers get-status`, `gcloud compute vpn-tunnels list` |
| GCP IAM | `gcloud projects get-iam-policy`, `gcloud iam service-accounts list` |
| GCP logs | `gcloud logging read` |
| AWS identity | `aws sts get-caller-identity` |
| AWS S3 | `aws s3 ls`, `aws s3 cp`, `aws s3api get-bucket-policy` |
| Git | `git status`, `git switch`, `git add`, `git commit`, `git log`, `git diff`, `git revert` |
| Terraform | `terraform init`, `fmt`, `validate`, `plan`, `apply`, `output`, `state list` |
| Docker | `docker build`, `run`, `ps -a`, `logs`, `exec`, `inspect`, `stats` |
| Kubernetes | `kubectl get`, `describe`, `logs --previous`, `get events`, `rollout status`, `rollout undo` |
| Ansible | `ansible`, `ansible-playbook`, `ansible-inventory` |
| CI/CD | Cloud Build logs, Jenkins console output, GitHub Actions workflow logs |

## 61. Technical accuracy reminders

- `ping` tests ICMP reachability where permitted; it does not prove a TCP application port is reachable.
- A public subnet is defined by its route to an Internet Gateway; an instance also needs suitable addressing and security configuration for IPv4 internet reachability.
- NAT Gateway provides outbound connectivity for private-subnet resources; it does not allow unsolicited inbound internet connections.
- Security Groups are stateful; Network ACLs are stateless.
- For cross-account S3, evaluate caller permissions and bucket-owner resource policy; include KMS permissions where applicable.
- TLS 1.2 and TLS 1.3 handshakes differ. State which version you are describing.
- An unexpired certificate can still fail due to hostname, trust-chain, SNI, time or policy problems.
- An HTTP status code is evidence, not a complete root-cause explanation.
- `sar` historical data is only available if collection was configured and data retained.
- Never run destructive firewall, disk or service commands on production systems without approval and rollback.


## 62. GCP vs AWS concept mapping — useful for cross-cloud questions

| Networking / security concept | GCP | AWS |
|---|---|---|
| Virtual network | VPC network (global) | VPC (regional) |
| Subnet | Regional subnet | AZ-scoped subnet |
| Network filtering | VPC firewall rules / hierarchical firewall policies | Security Groups / NACLs |
| Internet access for public VM | External IP + default route to internet gateway behaviour | Public IPv4/EIP + route to IGW |
| Private workload internet egress | Cloud NAT | NAT Gateway |
| Hybrid routing control plane | Cloud Router with BGP | VGW/TGW route propagation; customer BGP peers |
| Site-to-site VPN | Cloud VPN / HA VPN | Site-to-Site VPN |
| Dedicated private connectivity | Cloud Interconnect | Direct Connect |
| Private service connectivity | PSC / PSA / Private Google Access | PrivateLink / VPC endpoints |
| Network diagnostics | VPC Flow Logs, Connectivity Tests, Network Intelligence Center | VPC Flow Logs, Reachability Analyzer |
| Resource permissions | IAM roles on resource hierarchy | IAM policies, roles and resource policies |

**Important:** These are conceptual mappings, not exact feature equivalences. Explain provider-specific behaviour rather than claiming the services are identical.

## 63. Additional GCP production scenarios

- [ ] VM-to-VM connectivity fails across subnets in the same VPC.
- [ ] VM-to-VM connectivity fails across VPC peering.
- [ ] Shared VPC service project cannot attach or use a subnet.
- [ ] Cloud NAT reports port allocation errors or exhaustion.
- [ ] Cloud Router is up but expected route is not learned or advertised.
- [ ] HA VPN is established but traffic is one-way.
- [ ] Cloud Interconnect VLAN attachment is up but BGP route is missing.
- [ ] Private Google Access is enabled but Google API access still fails.
- [ ] PSC endpoint exists but DNS or producer acceptance is incorrect.
- [ ] PSA allocated range is exhausted.
- [ ] GKE Pod IP secondary range is exhausted.
- [ ] GKE DNS fails due to kube-dns/CoreDNS or NodeLocal DNSCache.
- [ ] Load balancer returns 502/503/504 despite healthy VM status.
- [ ] Firewall policy precedence differs from the expected VPC firewall rule.
- [ ] VPC Flow Logs show no expected traffic; explain sampling, filters and observation points.
- [ ] Connectivity Tests identify a route or firewall configuration issue.

---

**Preparation principle:** Be evidence-driven. Explain the packet path or delivery pipeline, identify the failing layer, show the command or log that validates your hypothesis, and communicate impact and next steps clearly.

**Cloud preparation priority:** GCP is the primary cloud for this plan. Be prepared to go deep on GCP VPC networking, firewall policy, Cloud NAT, hybrid connectivity, PSC/PSA, load balancing, GKE networking, IAM and observability. Prepare AWS as a comparison because the panel explicitly named AWS networking and cross-account S3. Where concepts overlap, explain both the shared networking principle and the provider-specific implementation.
