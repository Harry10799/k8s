# Linux Interview FAQs — Quick Revision

## Filesystem and commands

**Q: Difference between df and du?**  
df reports filesystem capacity and free space; du estimates space used by files/directories.

**Q: Difference between locate and find?**  
find searches the filesystem live based on criteria. locate searches an indexed database, which may be stale.

**Q: Difference between cat, less, head and tail?**  
cat outputs file contents; less provides paging; head shows the beginning; tail shows the end and can follow appended data with -f.

**Q: What does 2>/dev/null mean?**  
Redirects standard error (file descriptor 2) to /dev/null, discarding it.

**Q: What is a pipe?**  
The | operator sends one command's standard output to another command's standard input.

## Permissions and accounts

**Q: Can a directory be entered without read permission?**  
If execute permission is present, a user may traverse it when the path is known, but cannot list its entries without read permission.

**Q: What is ACL?**  
Access Control Lists provide more granular permissions for specific users/groups beyond the basic owner/group/other mode bits.

**Q: What is the difference between /etc/passwd and /etc/shadow?**  
passwd contains account metadata; shadow stores protected password hashes and password aging data.

**Q: Why avoid chmod 777?**  
It grants everyone read, write and execute access and can create serious security exposure. Apply least privilege instead.

## Processes and performance

**Q: What is a daemon?**  
A background process that provides a service or performs system work, commonly managed by systemd.

**Q: What is the difference between nice and renice?**  
nice starts a process with a scheduling niceness value; renice changes the niceness of an existing process. Permissions affect which changes are allowed.

**Q: What is I/O wait?**  
CPU time during which the CPU is idle while outstanding I/O completes. High I/O wait can indicate storage or I/O bottlenecks; investigate with other metrics.

**Q: What is OOM killer?**  
A Linux kernel mechanism that may terminate processes when the system faces severe memory exhaustion.

## Networking and services

**Q: What is localhost?**  
The loopback host, commonly resolved to 127.0.0.1 for IPv4 and ::1 for IPv6.

**Q: Difference between listening and established sockets?**  
LISTEN sockets wait for incoming connections; ESTABLISHED sockets represent active TCP connections.

**Q: What is a firewall?**  
A control that filters network traffic according to configured rules. Linux systems may use nftables, firewalld, ufw or other tools.

**Q: Difference between start and enable in systemctl?**  
start runs a service now; enable configures it for startup at boot. enable --now does both.

**Q: Where do I find boot logs?**  
Use journalctl --list-boots and journalctl -b. Previous boot logs may be available with journalctl -b -1 if persistent journal storage is configured.

## Shell and automation

**Q: What is the difference between > and >>?**  
> overwrites/creates the destination; >> appends to it.

**Q: What does set -e do?**  
In Bash it causes the shell to exit in certain cases when a simple command returns non-zero. Its behavior has exceptions; do not treat it as complete error handling.

**Q: What does set -u do?**  
Treats expansion of unset variables as an error in many contexts.

**Q: What does set -o pipefail do?**  
A pipeline returns a failure status if a command in the pipeline fails, rather than only reflecting the last command's status.

**Q: What is an environment variable?**  
A named value exported to a process environment, often used for configuration. Avoid exposing secrets in shell history or logs.

## Interview communication

**Q: What if you do not know the exact command?**  
Explain the diagnostic approach, name the evidence you need, and say how you would verify the result. Do not guess destructive commands.

**Q: Should I restart a service immediately when it is down?**  
Not blindly. Capture status and logs first, understand impact and likely cause, then follow the service recovery procedure and verify.

**Q: What makes a good troubleshooting answer?**  
A clear sequence, safe evidence gathering, root-cause reasoning, verification and prevention.
