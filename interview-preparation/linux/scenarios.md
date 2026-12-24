# Linux Real-World Interview Scenarios

Use a structured approach: impact → evidence → isolate → safe action → verify → prevent.

## Scenario 1: Server is very slow

**What I would say:** First I would confirm the impact and whether the issue is system-wide or application-specific. Then I would inspect load, CPU, memory, disk I/O and logs. I would identify the resource-consuming process before taking action.

Commands:
```bash
uptime
top
free -h
vmstat 1
iostat -xz 1       # if sysstat is installed
df -hT
journalctl -p warning -n 100 --no-pager
```

Look for sustained CPU saturation, high I/O wait, memory pressure, swapping, blocked tasks and recent changes. Do not kill processes blindly.

## Scenario 2: Disk usage is 100%

1. Confirm affected mount: `df -hT`.
2. Find large directories: `sudo du -xhd1 /var 2>/dev/null | sort -h`.
3. Find large files: `sudo find /var -xdev -type f -size +500M -ls`.
4. Check deleted files still held open: `sudo lsof +L1`.
5. Check logs, application data, backups and container/runtime storage.
6. Clean only known, safe files according to retention policy; verify with df.

**Interview point:** Removing a file that a running process still has open may not free space until the process closes the file descriptor.

## Scenario 3: Disk has free space but application cannot create files

Check `df -i` for inode exhaustion, directory permissions and ownership, filesystem mount state (`findmnt`), quotas and application-specific limits. Check logs for the exact error.

## Scenario 4: A service is down

```bash
systemctl status app.service
journalctl -u app.service -n 200 --no-pager
systemctl cat app.service
ss -lntup
ps aux
```

Check exit status, recent deployment/config changes, dependencies, environment variables, permissions, port conflicts and resource availability. Validate configuration before restarting. After remediation, verify service health and application response.

## Scenario 5: Service is active but users cannot access it

An active service does not guarantee end-to-end reachability.

1. Confirm process and listener: `ss -lntup`.
2. Test locally: `curl -v http://127.0.0.1:PORT/`.
3. Check bind address: loopback-only versus expected interface.
4. Check host firewall and network ACL/security rules.
5. Check DNS, load balancer, proxy and upstream dependencies.
6. Test from another host and inspect application logs.

## Scenario 6: CPU usage is high

Use `top` or `ps -eo pid,ppid,comm,%cpu,%mem --sort=-%cpu | head`. Identify the process and its threads (`top -H -p PID`). Check application logs, recent traffic and scheduled jobs. Determine whether CPU is user, system or I/O wait. Escalate or restart only after understanding impact and collecting evidence.

## Scenario 7: Memory usage is high / OOM occurred

Check `free -h`, `vmstat 1`, `top`, `ps` sorted by memory, and `journalctl -k` for OOM-killer messages. Linux page cache is reclaimable, so inspect available memory and pressure rather than relying only on used memory. Check leaks, workload changes, limits and swap activity.

## Scenario 8: SSH connection fails

Separate the failure:
- Timeout: routing, firewall, security group, server availability or wrong address.
- Connection refused: host reachable but no listener or active rejection.
- Permission denied: username, key, authorized_keys, permissions or authentication policy.

Commands: `nc -vz host 22`, `ss -lntp`, `systemctl status sshd` (service name varies), `journalctl -u sshd`. Never disable security controls as a first response.

## Scenario 9: DNS resolution fails but IP connectivity works

Check `getent hosts name`, `dig name`, `/etc/resolv.conf`, configured DNS servers and resolver/service logs. Compare the same lookup from another host. Check search domains and whether the application uses a different resolver or container network namespace.

## Scenario 10: Port is already in use

Run `sudo ss -lntup` or `sudo lsof -i :PORT`. Identify the owning process, expected service and bind address. Decide whether to change the service port or safely stop an unintended process. Do not kill an unknown PID.

## Scenario 11: Permission denied when application reads a file

Check each path component: `namei -l /path/to/file`; inspect `ls -l`, `id appuser`, ACLs with `getfacl`, and security controls such as SELinux/AppArmor where applicable. Fix the minimum required owner/group/mode or ACL. Avoid `chmod -R 777`.

## Scenario 12: A process is stuck in uninterruptible sleep

Inspect process state with `ps -o pid,stat,wchan:32,cmd -p PID`, kernel messages and storage/network filesystem health. D state often indicates waiting on kernel I/O. SIGKILL may not take effect until the task returns from uninterruptible sleep; investigate the underlying I/O issue.

## Scenario 13: Zombie processes are increasing

Use `ps -eo pid,ppid,stat,cmd | awk '$3 ~ /^Z/ {print}'`. Identify the parent PID and inspect the parent application. The parent must collect child exit statuses. Fix the parent process behavior; killing a zombie does not remove it.

## Scenario 14: Server rebooted unexpectedly

Check uptime and boot history: `uptime`, `last -x`, `journalctl --list-boots`. Inspect previous boot logs with `journalctl -b -1`, kernel messages, cloud/virtualization events and monitoring alerts. Correlate timestamps; possible causes include kernel panic, OOM, hardware/host events, planned maintenance or operator action.

## Scenario 15: Application logs are not updating

Check whether the application is writing to a file or journald, file path and permissions, process configuration, log level, buffering, log rotation and disk space. Use `journalctl -u app -f`, `lsof -p PID` and inspect the configured logging destination.

## Scenario 16: File was deleted but disk space did not return

Run `sudo lsof +L1`. A process may still hold an open descriptor to the deleted file. Confirm which process owns it; use an approved application reload/restart or file-descriptor handling procedure. Recheck `df -h`.

## Scenario 17: Cron job did not run

Check `crontab -l`, system cron configuration, cron service status, schedule/timezone, executable path, permissions and logs. Cron has a limited environment: use absolute paths, set required environment variables, redirect output to a log and check exit status. Consider systemd timers where appropriate.

## Scenario 18: Server is reachable by IP but not hostname

Test DNS resolution using `getent hosts` and `dig`. Inspect resolver configuration, DNS records, search suffixes and caching. Confirm whether the issue is on the client, DNS server or authoritative record.

## Scenario 19: Filesystem became read-only

Check `findmnt`, `mount`, `dmesg -T` and kernel logs for filesystem or storage errors. Do not repeatedly remount read-write without understanding the cause. Follow the filesystem-specific recovery process and ensure backups.

## Scenario 20: A deployment works manually but fails in automation

Compare the execution user, PATH, working directory, environment variables, permissions, secrets, shell/interpreter and non-interactive behavior. Capture stdout/stderr and exit code. Use explicit paths and least-privilege service accounts; do not print secrets into logs.

## Interview closing statement

"After fixing the issue, I would verify the service from the client side, monitor it for recurrence, document the root cause and add an alert or automation to prevent the same failure."
