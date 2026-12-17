# Terraform Hands-on Labs

A topic-by-topic Terraform learning track with practical exercises and executable acceptance tests.

## How this repository is organized

Each topic has its own numbered directory. Each lab contains:
- a README with objectives, tasks, hints, and expected behavior
- Terraform configuration files for you to complete
- `test.sh` as the single test entry point
- Python checks where structured plan/state inspection is useful

## Run a lab

```bash
cd terraform/00-fundamentals/lab-01-first-configuration
chmod +x test.sh
./test.sh
```

The test runner reports PASS/FAIL per check, explains failed assertions, and exits non-zero if any check fails.

## Learning rules

1. Read the lab objectives and acceptance criteria.
2. Implement the configuration yourself; starter files intentionally contain TODOs.
3. Run `terraform fmt -recursive`, then `./test.sh`.
4. Fix every failure and rerun the tests.
5. Review the explanation and commit your completed lab.

## Safety

- Start with local-only labs; AWS labs will clearly identify billable resources.
- Never commit credentials, access keys, state files, or `.terraform/`.
- Run `terraform destroy` when a lab creates infrastructure, after verifying what will be deleted.
- Tests must never silently create or destroy cloud infrastructure. Cloud-side checks are read-only unless a lab explicitly says otherwise.

## Curriculum

| Directory | Topics |
|---|---|
| 00-fundamentals | Terraform workflow, init, fmt, validate, plan, apply, destroy |
| 01-installation-and-cli | Installation, CLI configuration, environment variables |
| 02-providers | Provider requirements, configuration, aliases, versions |
| 03-resources | Resource blocks, arguments, attributes, resource addressing |
| 04-variables-and-outputs | Input variables, types, validation, locals, outputs |
| 05-data-sources | Data blocks and querying existing infrastructure |
| 06-dependencies | Implicit/explicit dependencies and graph behavior |
| 07-state-management | State structure, refresh, state commands, drift |
| 08-state-locking | Locking behavior and concurrent operations |
| 09-expressions-and-functions | Types, expressions, built-in functions, templates |
| 10-conditionals-and-loops | count, for_each, conditional expressions, for expressions |
| 11-dynamic-blocks | Dynamic nested blocks |
| 12-modules | Module inputs, outputs, composition, versioning |
| 13-workspaces | Workspace lifecycle and environment separation |
| 14-remote-state | Remote backends, S3 state, locking |
| 15-import-and-moved | Import existing resources and refactor addresses |
| 16-lifecycle | create_before_destroy, prevent_destroy, ignore_changes |
| 17-provisioners | Provisioner behavior and safer alternatives |
| 18-testing-and-quality | terraform test, validation, linting, policy checks |
| 19-security | Secrets, IAM least privilege, encryption, safe state handling |
| 20-cicd | Plan/apply pipelines, approvals, credentials, drift checks |
| projects | End-to-end AWS infrastructure projects |

## Test contract

A test should validate the learner's configuration, not merely whether a command exits successfully. Each lab will include positive and negative assertions appropriate to its topic. Test output must identify the failed check, expected condition, and a useful hint.

## Prerequisites

- Terraform CLI (version requirements are declared per lab)
- Git
- Bash for `test.sh`
- Python 3 for labs that use `test.py`

AWS credentials are needed only for AWS labs, not for the initial fundamentals exercises.
