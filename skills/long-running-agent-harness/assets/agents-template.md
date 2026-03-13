# {{PROJECT_NAME}} - Agent Guide

## Quick Start

```bash
# 1. Start environment
./init.sh

# 2. View current tasks
cat features.json | jq '.features[] | select(.passes == false) | {id, priority, description}'

# 3. Check progress
cat claude-progress.txt

# 4. Run linter
npm run lint
```

## Project Overview

- **Type**: {{PROJECT_TYPE}}
- **Tech Stack**: {{TECH_STACK}}
- **Current Stage**: {{STAGE}}
- **Last Updated**: {{TIMESTAMP}}

## Documentation Navigation

| Document | Purpose | When to Read |
|----------|---------|--------------|
| [docs/executive-plans/roadmap.md](docs/executive-plans/roadmap.md) | Project roadmap | First session |
| [docs/executive-plans/current-sprint.md](docs/executive-plans/current-sprint.md) | Current sprint | Every session |
| [docs/design-docs/architecture.md](docs/design-docs/architecture.md) | Architecture design | Before implementing |
| [docs/design-docs/data-model.md](docs/design-docs/data-model.md) | Data model | Before database work |
| [docs/references/conventions.md](docs/references/conventions.md) | Code conventions | Before coding |
| [docs/references/troubleshooting.md](docs/references/troubleshooting.md) | Troubleshooting | When issues occur |

## Key Files

| File | Purpose |
|------|---------|
| `features.json` | Feature requirements (source of truth) |
| `claude-progress.txt` | Session history and current state |
| `init.sh` | Environment setup script |
| `README.md` | Human-readable project documentation |

## Current State

- **Feature Progress**: {{COMPLETED}}/{{TOTAL}} ({{PERCENTAGE}}%)
- **Current Sprint**: {{SPRINT}}
- **Current Priority**: {{PRIORITY}}
- **Known Issues**: {{ISSUES}}
- **Environment Status**: {{STATUS}}

## Architecture

This project follows the five-layer architecture:

```
UI Layer → Service Layer → Runtime Layer → Repository Layer → Types Layer
```

See [docs/design-docs/architecture.md](docs/design-docs/architecture.md) for details.

**Important**: Architecture is enforced by custom linters. Run `npm run lint` to verify.

## Agent Prompts

### Initializer Agent
```
You are the Initializer Agent. Set up the environment for a long-running project.

Required outputs:
1. AGENTS.md (this file) - Entry point
2. docs/ structure - Progressive disclosure docs
3. init.sh - Environment setup
4. features.json - Feature list (all failing)
5. claude-progress.txt - Progress log
6. scripts/lint/ - Custom linter scripts
7. Initial git commit

Constraints:
- Do NOT implement features
- Focus on scaffolding
- Test init.sh works
```

### Coding Agent
```
You are the Coding Agent. Make incremental progress on one feature.

Session startup:
1. Read AGENTS.md
2. Read claude-progress.txt
3. Read features.json
4. Read docs/executive-plans/current-sprint.md
5. Read docs/design-docs/architecture.md
6. Run ./init.sh
7. Smoke test

Task:
- Pick ONE failing feature
- Read relevant design docs
- Implement following architecture
- Run linter: npm run lint
- Test end-to-end
- Mark passing in features.json
- Commit with descriptive message
- Update progress files

Rules:
- One feature per session
- Main branch ready state
- Follow five-layer architecture
- All linter checks must pass
```

## Quick Commands

```bash
# Check architecture
npm run lint:layer

# Check naming
npm run lint:naming

# Check structure
npm run lint:structure

# Run all checks
npm run lint

# View failing features
cat features.json | jq '.features[] | select(.passes == false)'

# View recent commits
git log --oneline -10

# View recent changes
git diff HEAD~1
```

---

**Note to Agents**: This file should be kept under 100 lines. Detailed documentation goes in the `docs/` directory. Update the "Current State" section after every session.
