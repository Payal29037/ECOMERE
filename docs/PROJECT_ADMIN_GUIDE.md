# ECOMERE Project Admin Guide

## Initial configuration
- Public repository; default branch `main`.
- Enable Issues and Pull Requests.
- Enable Discussions only if you can actively moderate them.
- Enable private vulnerability reporting where available.
- Review the MIT license choice before first release.

## Protect `main`
After the first CI run, create a branch ruleset:
- Require pull requests before merging.
- Require backend and frontend CI checks.
- Require conversation resolution.
- Block force pushes and branch deletion.
- Add required approvals when additional maintainers are available.
- As a solo maintainer, do not require an approval that blocks your own merges.

## Suggested labels
`good first issue`, `help wanted`, `bug`, `enhancement`, `documentation`,
`data`, `machine-learning`, `knowledge-graph`, `rag`, `geospatial`,
`accessibility`, `security`, `blocked`, `needs-design`, `needs-validation`.

## Project board
Backlog -> Ready -> In progress -> Review -> Done.

Suggested fields: Priority, Area, Difficulty, Status, Milestone.

## Maintainer responsibilities
Review contributions fairly; keep issues reproducible; check tests, licensing,
data provenance and security; credit contributors; publish roadmap and release
notes; do not merge unreviewed scientific claims.
