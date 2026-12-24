# Linux Interview Preparation

A practical, interview-focused Linux study pack for DevOps and production support roles.

## How to use this folder

1. Read the short interview answers in [Core Questions](core-questions.md).
2. Practise explaining the troubleshooting flow in [Real-World Scenarios](scenarios.md).
3. Run the safe commands in [Hands-on Tasks](hands-on-tasks.md) on a Linux VM or lab.
4. Test your knowledge with [Quiz](quiz.md).
5. Revise the quick answers in [FAQs](faqs.md).

## Learning scope

- Linux architecture and distributions
- Filesystem, paths, files, directories and links
- Permissions, ownership, ACLs and umask
- Users, groups and sudo
- Processes, jobs, signals and systemd
- CPU, memory, disk and inode troubleshooting
- Networking, DNS, ports and connectivity
- Logs, journald and log rotation
- Package management, SSH and security basics
- Bash scripting and scheduling
- Practical production troubleshooting

## Interview answer method

For scenario questions, explain in this order:

1. **Understand impact** — who or what is affected?
2. **Check evidence** — commands, logs, metrics and timestamps.
3. **Narrow the cause** — compare expected and actual state.
4. **Take a safe action** — avoid destructive changes before diagnosis.
5. **Verify recovery** — test the service from the user's perspective.
6. **Prevent recurrence** — monitoring, limits, automation or documentation.

> Commands and package names can vary by distribution. Examples primarily use common systemd-based Linux distributions. Prefer read-only checks before making changes.
