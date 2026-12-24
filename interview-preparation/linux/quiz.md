# Linux Interview Quiz

Try answering without looking at the answer key. These questions cover common Linux fundamentals.

## Questions

1. Which command shows filesystem space usage in human-readable units?
2. Which command checks inode availability?
3. What does `chmod 755 script.sh` grant to the group?
4. What is the default signal sent by `kill PID`?
5. Which process state represents a zombie?
6. Which command shows listening TCP and UDP sockets?
7. Which command shows the IP routing table?
8. Which command follows a systemd service's logs live?
9. What does `df -h` show that `du -sh` does not?
10. What is the purpose of `umask`?
11. A filesystem has free GBs but cannot create files. What should you check?
12. What does load average represent on Linux?
13. Why might deleting a large log file not free disk space immediately?
14. Which file contains local user account metadata?
15. Why is `usermod -aG group user` safer than `usermod -G group user` when adding a supplementary group?
16. What is the difference between SIGTERM and SIGKILL?
17. What does `systemctl enable service` do?
18. What does `getent hosts example.com` help verify?
19. Why should cron jobs use absolute paths?
20. What is the first safe step when a production server appears slow?

## Scenario mini-test

21. The service is active, but clients cannot connect. Name four checks.
22. SSH returns "Permission denied". Name four possible causes.
23. CPU is low, but requests are slow. Which resource or dependency areas would you investigate?
24. A process is in D state. What does that commonly indicate?
25. An application works in your terminal but fails under cron. What differences would you compare?

## Answer key

1. `df -h`.
2. `df -i`.
3. Read and execute (r-x).
4. SIGTERM (signal 15).
5. Z.
6. `ss -lntup` (root may be needed for process details).
7. `ip route`.
8. `journalctl -u service -f`.
9. df reports filesystem-level used/free capacity; du estimates space consumed by files/directories in a path.
10. It masks permissions from the default mode used when creating files/directories.
11. Inodes, permissions, quotas, read-only mount state and filesystem errors.
12. Average system load over 1, 5 and 15 minutes; it includes runnable and uninterruptible tasks.
13. A process may still hold an open file descriptor to the deleted file.
14. `/etc/passwd`.
15. `-a` appends the group instead of replacing the user's supplementary group list.
16. SIGTERM requests graceful termination; SIGKILL cannot be caught or handled.
17. Configures the service to start automatically at boot (according to its unit configuration); it does not necessarily start it now.
18. It checks hostname resolution through the system's configured name-service mechanism.
19. Cron has a limited environment and may have a different PATH and working directory.
20. Confirm impact and gather evidence using uptime, top, memory, disk and logs before changing anything.
21. Check listener/bind address, local curl, firewall/network rules, DNS/load balancer/proxy and application logs.
22. Wrong username, wrong key, key permissions, authorized_keys/configuration, account policy or server-side authentication logs.
23. Disk I/O, memory pressure, network latency, DNS, database/upstream dependencies, locks and application queues.
24. It commonly indicates uninterruptible kernel sleep, often while waiting for I/O.
25. User identity, PATH, working directory, environment variables, permissions, shell, secrets and stdout/stderr handling.

## Self-assessment

- 22–25: Strong fundamentals; practise explaining scenarios aloud.
- 17–21: Good base; revisit weak topics and repeat the scenarios.
- 12–16: Review core questions, then retry.
- Below 12: Work through the guide and hands-on tasks before retaking the quiz.

Score is a practice guide, not a formal interview assessment.
