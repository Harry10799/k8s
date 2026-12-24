# Linux Hands-on Tasks

Run these in a disposable Linux VM or lab account. Avoid destructive commands on production systems. Each task includes a validation idea.

## Task 1 — Navigate and inspect
- Print the current directory.
- List all files, including hidden files, with permissions.
- Display the first and last 10 lines of a log file.
- Search for the word ERROR in a log.

Commands to explore: `pwd`, `ls -la`, `head`, `tail`, `grep`.

**Validate:** You can explain the difference between stdout and stderr.

## Task 2 — Create a directory tree and files
- Create `~/linux-lab/app/logs`.
- Create `app.conf` and `app.log`.
- Copy the config to a backup file.
- Rename the backup.
- Find all `.log` files under the lab.

Commands: `mkdir -p`, `touch`, `cp`, `mv`, `find`.

## Task 3 — Permissions
- Create a script file.
- Give the owner execute permission.
- Set a config file to mode 640.
- Inspect owner, group and permissions.
- Explain why directory execute permission matters.

Commands: `chmod`, `stat`, `ls -l`.

**Validate:** Explain 640 and 750 in rwx notation.

## Task 4 — Users and groups (VM only)
- Create a test group and a test user.
- Add the user to the supplementary group.
- Verify with `id`.
- Inspect account metadata.
- Remove the test user/group only after confirming they are lab-only.

Commands: `groupadd`, `useradd`, `usermod -aG`, `id`, `getent`.

## Task 5 — Processes
- Start a harmless long-running process such as `sleep 300`.
- Find its PID.
- Send SIGTERM.
- Verify that it exited.
- Repeat and observe process state.

Commands: `sleep`, `pgrep`, `ps`, `kill`.

## Task 6 — Disk and inode checks
- Display filesystem capacity.
- Display inode usage.
- Compare apparent file size and directory disk usage.
- Identify the largest directories in your home directory.

Commands: `df -hT`, `df -i`, `du -sh`, `du -xhd1`.

## Task 7 — Memory and CPU
- Inspect memory and load average.
- Run a harmless CPU/memory observation tool if available.
- Identify top CPU and memory processes.
- Explain why Linux cache is not necessarily memory pressure.

Commands: `free -h`, `uptime`, `top`, `ps`, `vmstat`.

## Task 8 — Networking
- Display IP addresses and routes.
- Check whether a local TCP port is listening.
- Make an HTTP request to a known reachable endpoint.
- Resolve a hostname.

Commands: `ip addr`, `ip route`, `ss -lntup`, `curl`, `getent hosts`.

## Task 9 — systemd and logs
- Inspect a harmless existing service.
- Read its recent journal entries.
- Follow logs live.
- Explain the difference between restart and enable.

Commands: `systemctl status`, `journalctl -u`, `systemctl is-enabled`.

## Task 10 — Bash script with exit handling

Create a script that:
- Accepts a directory as an argument.
- Checks that the argument is supplied.
- Checks that the directory exists.
- Prints the number of regular files.
- Exits with 0 on success and non-zero on invalid input.

Hints: `$1`, `[ -d "$dir" ]`, `find`, `wc -l`, `exit`.

## Task 11 — Log monitoring
- Follow a lab log with `tail -f`.
- Append sample INFO and ERROR messages from another terminal.
- Filter ERROR lines.
- Explain how you would avoid logging passwords or tokens.

## Task 12 — Cron practice (user crontab)
- Create a script in your home directory that writes a timestamp to a lab output file.
- Schedule it to run every five minutes.
- Use absolute paths and redirect stdout/stderr.
- Verify execution from the output file and cron logs.
- Remove the lab cron entry when finished.

## Task 13 — SSH basics
- Inspect SSH client configuration and known_hosts.
- Explain public/private key roles.
- Inspect permissions on a test private key.
- Do not expose private keys or copy them into Git.

## Task 14 — Troubleshooting drill
Simulate a local application failure using a harmless test service or Python HTTP server. Find its PID, listener, logs and exit status. Stop it gracefully and explain the full troubleshooting path.

## Completion checklist

- [ ] I can explain every command I used.
- [ ] I can identify the impact before changing anything.
- [ ] I can interpret exit codes.
- [ ] I can distinguish CPU, memory, disk-space and inode issues.
- [ ] I can trace a service from process to port to logs.
- [ ] I can explain permissions without using 777 as a workaround.
- [ ] I can verify recovery after a fix.
