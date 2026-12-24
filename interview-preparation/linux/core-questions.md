# Linux Core Interview Questions and Answers

Answers are written in interview-friendly English, followed by a simple Tenglish explanation.

## 1. Linux fundamentals

### Q1. What is Linux?
**Interview answer:** Linux is an open-source, Unix-like operating system kernel. Linux distributions combine the kernel with system utilities, libraries, package managers and other software to provide a complete operating system.

**Tenglish:** Linux technically kernel. Ubuntu, RHEL, Debian etc. distributions — kernel + tools + packages kalipi complete OS istayi.

### Q2. What is the difference between kernel and shell?
**Answer:** The kernel manages CPU, memory, devices and processes. The shell is a command interpreter that accepts user commands and starts programs.

**Tenglish:** Kernel hardware/resources manage chestundi. Shell manam commands type chese interface.

### Q3. What happens when you execute a Linux command?
**Answer:** The shell parses the command, resolves aliases/functions and searches for the executable (often using PATH), then starts it. The operating system creates or schedules a process and the command produces output and an exit status.

Useful commands: `type ls`, `which python3`, `echo "$PATH"`, `echo $?`.

### Q4. What are the main Linux directories?
- `/` — filesystem root
- `/etc` — system configuration
- `/var` — variable data such as logs and queues
- `/home` — regular users' home directories
- `/root` — root user's home
- `/tmp` — temporary files
- `/usr` — user applications, libraries and shared data
- `/bin`, `/sbin` — essential command locations (often merged into `/usr`)
- `/dev` — device files
- `/proc`, `/sys` — kernel and process information interfaces
- `/boot` — bootloader and kernel files
- `/mnt`, `/media` — common mount locations

### Q5. What is the difference between absolute and relative paths?
**Answer:** An absolute path starts from `/`; a relative path is interpreted from the current working directory.

Examples: `/var/log/syslog` and `../logs/app.log`.

### Q6. What is a process?
**Answer:** A process is a running instance of a program. It has a PID, address space, credentials, open file descriptors and execution state.

Commands: `ps aux`, `pgrep nginx`, `top`.

### Q7. What is the difference between a process and a thread?
**Answer:** A process has its own virtual address space and resources. Threads are execution units within a process and generally share that process's memory and resources.

### Q8. What are PID and PPID?
**Answer:** PID identifies a process; PPID identifies its parent process.

Command: `ps -o pid,ppid,stat,cmd -p <PID>`.

### Q9. What is the difference between reboot and shutdown?
**Answer:** `reboot` restarts the system. `shutdown` can halt or power off the system, or schedule a shutdown. These commands require appropriate privileges.

## 2. Files and directories

### Q10. How do you list hidden files?
`ls -la`

Hidden filenames conventionally begin with a dot.

### Q11. How do you find a file by name?
`find /var/log -type f -name "*.log" 2>/dev/null`

### Q12. How do you search text inside files?
`grep -n "ERROR" app.log`

Recursive example: `grep -Rni "connection refused" /var/log/myapp/`.

### Q13. What is the difference between cp, mv and rsync?
- `cp` copies files/directories.
- `mv` moves or renames them.
- `rsync` synchronizes files efficiently and can transfer only changed data.

Example: `rsync -av source/ destination/`.

### Q14. What is the difference between hard link and soft link?
**Answer:** A hard link is another directory entry for the same inode and generally cannot cross filesystem boundaries. A symbolic link stores a path reference and can point across filesystems; it can become dangling if the target disappears.

Commands: `ln file hardlink`, `ln -s file symlink`, `ls -li`.

### Q15. How do you check file size?
`du -sh directory/` checks directory disk usage; `ls -lh file` displays a file's apparent size. `df -h` checks filesystem capacity.

## 3. Permissions and ownership

### Q16. Explain Linux file permissions.
**Answer:** Permissions are defined for owner, group and others. Each can have read (r), write (w) and execute (x) permissions.

For regular files: read means view contents, write means modify contents, execute means run the file. For directories: read lists entries, write creates/removes/renames entries (subject to other permissions), execute allows traversal/search.

### Q17. What does chmod 755 mean?
**Answer:** Owner has rwx (7); group and others have r-x (5). It is commonly used for executable directories or scripts that should be readable/executable by others.

### Q18. What does chmod 644 mean?
Owner has rw-, group and others have r--. Common for non-executable configuration or text files.

### Q19. What is chown?
Changes file owner and optionally group.

Example: `sudo chown appuser:appgroup app.conf`.

### Q20. What is umask?
**Answer:** umask removes permissions from the default permissions used when new files and directories are created. It is not an explicit permission grant.

Example: `umask 022` commonly results in new files 644 and directories 755, subject to the application's requested mode.

### Q21. What is SUID, SGID and sticky bit?
- SUID on an executable: process runs with the file owner's effective user ID, subject to system rules.
- SGID on an executable: process runs with the file group's effective group ID; on a directory, new entries commonly inherit the directory group.
- Sticky bit on a shared directory: users generally can remove/rename only files they own (or with appropriate privileges).

Examples: `chmod u+s file`, `chmod g+s directory`, `chmod +t directory`. Inspect carefully before setting special bits.

### Q22. What is the difference between chmod and chown?
chmod changes permission bits; chown changes ownership.

## 4. Users, groups and sudo

### Q23. How do you create a user?
Common command: `sudo useradd -m appuser`. Set a password separately if required: `sudo passwd appuser`.

### Q24. Where is user account information stored?
- `/etc/passwd` — account metadata; password hashes are not normally stored here.
- `/etc/shadow` — protected password hash and aging information.
- `/etc/group` — group information.

### Q25. How do you check the current user?
`whoami`; use `id` to see UID, GID and group memberships.

### Q26. What is sudo?
**Answer:** sudo allows an authorized user to run a command with another user's privileges, commonly root, according to sudoers policy.

Use `sudo -l` to inspect allowed commands. Edit policy with `visudo`, not by casually editing the file.

### Q27. How do you add a user to a group?
On many distributions: `sudo usermod -aG docker appuser`. The `-a` is important because it appends instead of replacing supplementary groups. A new login/session may be needed.

## 5. Processes, jobs and signals

### Q28. How do you find a process?
`ps aux | grep '[n]ginx'`, `pgrep -a nginx`, or `top`.

### Q29. What is the difference between kill and kill -9?
**Answer:** `kill` sends SIGTERM by default, asking the process to exit gracefully. `kill -9` sends SIGKILL, which cannot be caught or handled and should be a last resort.

### Q30. What is a zombie process?
**Answer:** A process that has exited but whose parent has not yet collected its exit status. It appears with state Z. The parent must reap it; killing the zombie itself does not solve the parent-side issue.

### Q31. What is a defunct process?
It is another common label for a zombie process.

### Q32. How do you run a command in the background?
`long-running-command &`. Use `jobs`, `fg`, `bg`; for persistent sessions consider `tmux` or `screen`, and for services use systemd.

### Q33. What is load average?
It represents average system load over 1, 5 and 15 minutes. On Linux it includes runnable tasks and tasks in uninterruptible sleep; interpret it alongside CPU count and other metrics.

Commands: `uptime`, `top`.

## 6. CPU, memory and disk

### Q34. How do you check CPU usage?
`top` or `mpstat` (if installed). Identify the process, then check whether CPU use is sustained and whether it is user, system or I/O wait time.

### Q35. How do you check memory usage?
`free -h`, `vmstat 1`, `top`. Linux uses available memory for cache; do not treat all used memory as unavailable.

### Q36. What is swap?
**Answer:** Swap is disk-backed space used to hold memory pages that are not currently kept in RAM. Heavy swapping can increase latency significantly.

### Q37. How do you check disk usage?
`df -hT` checks filesystem space and type. `du -xhd1 /var 2>/dev/null | sort -h` helps find large directories on the same filesystem.

### Q38. Disk space is available but file creation fails. What do you check?
Check inode exhaustion with `df -i`, directory permissions, read-only mounts, quotas and filesystem errors.

### Q39. What is an inode?
An inode stores file metadata and references to data blocks; a directory maps filenames to inode numbers. A filesystem can run out of inodes even when free space remains.

### Q40. How do you identify open files?
`lsof` (if installed), for example `sudo lsof +L1` to find open but deleted files.

## 7. Networking

### Q41. How do you check the IP address?
`ip addr` or `ip -br addr`.

### Q42. How do you check the routing table?
`ip route`.

### Q43. How do you check listening ports?
`ss -lntup`. Some process details may require root privileges.

### Q44. How do you test connectivity?
- `ping <host>` — ICMP reachability (may be blocked).
- `curl -v http://host:port/` — application-level HTTP test.
- `nc -vz host port` — TCP connection test (if installed).
- `traceroute host` or `tracepath host` — route diagnostics.

### Q45. How do you troubleshoot DNS?
Use `getent hosts example.com`, `dig example.com` (if installed), inspect resolver configuration and compare name resolution with a known IP. Check both the configured DNS server and the application environment.

### Q46. What is the difference between TCP and UDP?
TCP is connection-oriented and provides ordered, reliable byte-stream delivery. UDP is connectionless and does not itself guarantee delivery or ordering.

## 8. Services, logs and boot

### Q47. What is systemd?
**Answer:** systemd is a system and service manager used by many Linux distributions to initialize the system and manage services, dependencies and targets.

### Q48. How do you check service status?
`systemctl status nginx`.

### Q49. How do you restart and enable a service?
`sudo systemctl restart nginx`; `sudo systemctl enable nginx`. Enable configures startup at boot; it does not necessarily start it immediately. `enable --now` does both.

### Q50. How do you check service logs?
`journalctl -u nginx -n 100 --no-pager`; follow live logs with `journalctl -u nginx -f`.

### Q51. Where are Linux logs stored?
Commonly under `/var/log`, while systemd-based systems may also store logs in the journal. Exact files vary by distribution and logging configuration.

### Q52. What is log rotation?
A mechanism to rotate, compress, retain and eventually remove old logs so they do not consume unlimited disk space. On many distributions, logrotate is commonly used.

## 9. Packages, SSH and scheduling

### Q53. How do you install packages?
Debian/Ubuntu: `sudo apt install package-name`. RHEL-family: `sudo dnf install package-name` (older systems may use yum).

### Q54. What is SSH?
SSH is an encrypted protocol used for secure remote login and command execution. Default server port is commonly TCP 22, but it can be configured differently.

### Q55. How do you troubleshoot SSH login failure?
Check network reachability, server port/listener, firewall/security rules, sshd service, username, key permissions, authorized_keys, authentication policy and server logs.

### Q56. What is cron?
cron schedules recurring commands. User crontabs can be edited using `crontab -e` and listed using `crontab -l`.

### Q57. What is the difference between cron and systemd timers?
Both schedule tasks. Cron is a traditional scheduler; systemd timers integrate with systemd units and can provide service dependencies, logging and calendar/monotonic scheduling features.

## 10. Shell scripting

### Q58. What is a shebang?
The first line such as `#!/bin/bash` tells the system which interpreter should execute the script when run as an executable.

### Q59. What is an exit code?
A command returns an integer status. Conventionally 0 means success and non-zero means failure. Check with `echo $?` immediately after the command.

### Q60. What is the difference between $@ and $*?
Inside quotes, `"$@"` preserves each positional argument as a separate word; `"$*"` expands them as a single word joined by the first character of IFS.

### Q61. How do you make a script executable?
`chmod +x script.sh`, then run `./script.sh` (assuming the shebang interpreter exists).

### Q62. How do you debug a Bash script?
Use `bash -x script.sh` for execution tracing. Add clear error handling, validate inputs and check exit codes.

## 11. Practical command revision

| Goal | Command |
|---|---|
| Current directory | `pwd` |
| List files | `ls -lah` |
| Find file | `find /path -name "file"` |
| Search text | `grep -Rni "text" /path` |
| Disk space | `df -hT` |
| Inodes | `df -i` |
| Directory size | `du -sh /path` |
| Memory | `free -h` |
| Processes | `ps aux` |
| Listening ports | `ss -lntup` |
| IP addresses | `ip -br addr` |
| Routes | `ip route` |
| Service status | `systemctl status name` |
| Service logs | `journalctl -u name -n 100` |
| Kernel messages | `dmesg -T` |
| Open files | `lsof` |
| Current identity | `id` |
| Current limits | `ulimit -a` |
