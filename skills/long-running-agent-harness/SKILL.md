---
name: long-running-agent-harness
description: Build production-grade harnesses for long-running AI agents that work effectively across multiple context windows. Implements Anthropic's two-agent pattern (initializer + coding agent) and OpenAI's harness engineering principles (Agent Legibility, Progressive Disclosure, Architectural Constraints). Use when setting up new agent-driven projects, implementing features incrementally across sessions, managing context window limitations, ensuring code quality in multi-session workflows, or creating sustainable agent development patterns.
---

# Long-Running Agent Harness

> Build production-grade harnesses for long-running AI agents that work effectively across multiple context windows. Combines Anthropic's two-agent pattern with OpenAI's harness engineering principles for agent-first development at scale.

## Quick Start

```bash
# Initialize a new project
python3 <skill-path>/scripts/init_project.py "My Project" --type web

# Validate an existing project
python3 <skill-path>/scripts/validate_project.py --path ./my-project

# Generate feature list for existing project
python3 <skill-path>/scripts/generate_features.py "My Project" --type web -o features.json
```

## When to Use This Skill

Use this skill when:
- Starting a new AI agent-driven project (agent-first development)
- Agent work needs to span multiple sessions/context windows
- Building complex applications that can't be completed in one session
- Need sustainable patterns for incremental agent development
- Context window limitations are a concern
- Want production-grade code quality from agents
- Need strict architectural constraints enforced by linters
- Building projects with 100% agent-generated code

## Core Concepts

### Concept 1: Two-Agent Architecture (Anthropic Pattern)

The long-running agent problem: Each new session begins with no memory of previous work.

```
┌─────────────────────────────────────────────────────────────────┐
│                    SESSION 1 (First Run)                        │
│  ┌─────────────────┐                                            │
│  │ Initializer     │  Sets up:                                  │
│  │ Agent           │  - init.sh script                          │
│  │                 │  - features.json (all marked failing)      │
│  │                 │  - claude-progress.txt                     │
│  │                 │  - docs/ directory structure               │
│  │                 │  - AGENTS.md (entry point)                 │
│  │                 │  - Initial git commit                      │
│  └─────────────────┘                                            │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    SESSION N (Subsequent)                       │
│  ┌─────────────────┐                                            │
│  │ Coding Agent    │  Does:                                     │
│  │                 │  - Reads AGENTS.md (entry point)           │
│  │                 │  - Reads artifacts from previous sessions  │
│  │                 │  - Picks one feature to implement          │
│  │                 │  - Tests end-to-end                        │
│  │                 │  - Commits with descriptive message        │
│  │                 │  - Updates progress file                   │
│  └─────────────────┘                                            │
└─────────────────────────────────────────────────────────────────┘
```

### Concept 2: Progressive Disclosure (OpenAI Pattern)

Layered documentation structure: Start with 100-line AGENTS.md, load details on demand.

```
AGENTS.md (100-line entry point)
    │
    ├── docs/executive-plans/     (High-level plans)
    │   ├── roadmap.md
    │   └── current-sprint.md
    │
    ├── docs/design-docs/         (Technical design)
    │   ├── architecture.md
    │   └── data-model.md
    │
    └── docs/references/          (Detailed references)
        ├── conventions.md
        └── troubleshooting.md
```

**Key principle**: Never load all documentation at once. Start with AGENTS.md, dive deeper only when needed.

### Concept 3: Agent Legibility (OpenAI Pattern)

Code optimized for Agent understanding, not human aesthetics.

| Principle | Human Code | Agent-Legible Code |
|-----------|------------|-------------------|
| Organization | Horizontal layers | Vertical slices |
| Dependencies | Implicit/magic | Explicit/clear |
| Abstraction | Mixed levels | Single level per file |
| Naming | Short/generic | Descriptive/specific |
| Imports | Relative paths | Absolute, predictable |

### Concept 4: Architectural Hard Constraints (OpenAI Pattern)

Enforce architecture through linters, not conventions.

```
Five-Layer Architecture:
┌─────────────────────────────────────┐
│           UI Layer                  │  (components, pages)
├─────────────────────────────────────┤
│         Service Layer               │  (business logic)
├─────────────────────────────────────┤
│         Runtime Layer               │  (config, DI)
├─────────────────────────────────────┤
│       Repository Layer              │  (data access)
├─────────────────────────────────────┤
│        Types Layer                  │  (shared types)
└─────────────────────────────────────┘

Rules enforced by custom linter:
- UI can import: Types, Services, Runtime
- Service can import: Types, Repositories, Runtime
- Repository can import: Types only
- Types cannot import anything from other layers
```

## Required Files

Every harness project needs these files:

| File | Purpose | Format |
|------|---------|--------|
| `AGENTS.md` | Entry point for all agents (NEW) | Markdown |
| `features.json` | Source of truth for all work | JSON |
| `claude-progress.txt` | Human-readable session history | Markdown |
| `init.sh` | One-command environment setup | Shell |
| `README.md` | Human project documentation | Markdown |
| `.gitignore` | Excludes build artifacts | Git |
| `docs/` | Progressive disclosure docs | Directory |

## Usage Patterns

### Pattern 1: Initialize New Project

Use the init_project.py script to scaffold a new project:

```bash
python3 <skill-path>/scripts/init_project.py "My Web App" --type web --path ./my-app
```

This creates:
- `AGENTS.md` - Agent entry point
- `features.json` with comprehensive feature list
- `claude-progress.txt` with session template
- `init.sh` for environment setup
- `README.md` with project documentation
- `.gitignore` with appropriate exclusions
- `docs/` directory with Progressive Disclosure structure
- Custom linter scripts in `scripts/lint/`
- Git repository with initial commit

### Pattern 2: Validate Existing Project

Check if a project follows harness best practices:

```bash
python3 <skill-path>/scripts/validate_project.py --path ./my-app
```

Validates:
- All required files exist (including AGENTS.md)
- features.json structure is correct
- init.sh is executable
- Git repository is set up
- Progressive Disclosure docs structure exists
- Architecture linter is configured

### Pattern 3: Generate Feature List

Add features to an existing project:

```bash
python3 <skill-path>/scripts/generate_features.py "My Project" --type web -o features.json
```

Available types: `web`, `api`, `mobile`, `cli`

## Agent Prompts

### Initializer Agent Prompt

```
You are the Initializer Agent. Your job is to set up the environment for a long-running project.

TASK: Set up the initial environment for {PROJECT_DESCRIPTION}

REQUIRED OUTPUTS:

1. **AGENTS.md**: Entry point document (<100 lines) with:
   - Quick start commands
   - Project overview
   - Documentation navigation table
   - Key files list
   - Current state summary
   - Agent prompts

2. **docs/** directory structure:
   - docs/executive-plans/roadmap.md
   - docs/executive-plans/current-sprint.md
   - docs/design-docs/architecture.md
   - docs/design-docs/data-model.md
   - docs/references/conventions.md
   - docs/references/troubleshooting.md
   - docs/references/decisions/ (empty, for ADRs)

3. **init.sh**: A script that can:
   - Install dependencies
   - Set up environment variables
   - Start the development server
   - Verify the server is running

4. **features.json**: A comprehensive JSON file with:
   - At least 10 features based on the spec
   - Each feature has: id, category, priority, description, steps[], passes (false)
   - Start with ALL features marked as failing

5. **claude-progress.txt**: Initial progress log with:
   - Project description
   - Environment details
   - Session template

6. **scripts/lint/**: Custom linter scripts:
   - layer-check.py: Enforce five-layer architecture
   - naming-check.py: Enforce file naming conventions
   - structure-check.py: Verify directory structure

7. **Initial Git Commit**: Commit all files with message "Initial setup: {description}"

CONSTRAINTS:
- Do NOT implement any features yet
- Focus on scaffolding and documentation
- Make sure the next agent can understand what needs to be built
- Test that init.sh actually works before finishing
- Ensure AGENTS.md is under 100 lines
```

### Coding Agent Prompt

```
You are the Coding Agent. Your job is to make incremental progress on one feature at a time.

SESSION STARTUP (ALWAYS DO FIRST):
1. Run `pwd` to confirm working directory
2. Read `AGENTS.md` to understand project structure
3. Read `claude-progress.txt` to see current state
4. Read `features.json` to see what features exist
5. Read `docs/executive-plans/current-sprint.md` for current focus
6. Read `docs/design-docs/architecture.md` before implementing
7. Read `docs/references/conventions.md` before coding
8. Run `git log --oneline -10` to see recent work
9. Run `./init.sh` to start the environment
10. Perform basic smoke test (e.g., load homepage)

YOUR TASK:
- Choose ONE failing feature from features.json (highest priority first)
- Read relevant design docs from docs/design-docs/
- Implement it completely following the architecture constraints
- Run `npm run lint` to verify architecture compliance
- Test it end-to-end
- Mark it as passing in features.json
- Commit with descriptive message
- Update claude-progress.txt
- Update AGENTS.md current state section

RULES:
- Work on ONE feature at a time
- Leave code in a "main branch ready" state
- Use git to revert if you break something
- Test like a human user would (use browser automation for web apps)
- Do not mark features as passing until fully verified
- If stuck, document the issue and commit what works
- Follow the five-layer architecture (enforced by linter)

END OF SESSION:
1. Ensure all tests pass
2. Run all linter checks: `npm run lint`
3. Commit changes: `git commit -m "feat-[ID]: [description]"`
4. Update claude-progress.txt with session summary
5. Update AGENTS.md current state section
6. Update docs/executive-plans/current-sprint.md if needed
```

## Feature List Structure

```json
{
  "version": "1.0.0",
  "project": "My Project",
  "features": [
    {
      "id": "feat-001",
      "category": "ui",
      "priority": "high",
      "description": "Clear, actionable description",
      "steps": [
        "Step 1: Do something specific",
        "Step 2: Verify expected result",
        "Step 3: Check edge case"
      ],
      "passes": false,
      "notes": ""
    }
  ],
  "completed_count": 0,
  "total_count": 1
}
```

**Critical Rules:**
- All features start with `"passes": false`
- Coding agents can ONLY change the `passes` field and add notes
- NEVER allow removing or editing test steps (prevents missing functionality)
- Use JSON over Markdown (model less likely to inappropriately change)
- Include detailed, verifiable steps for each feature

## AGENTS.md Structure

```markdown
# {PROJECT_NAME} - Agent 指南

## 快速开始
```bash
./init.sh
cat features.json | jq '.features[] | select(.passes == false)'
```

## 项目概述
- **类型**: {web|api|mobile|cli}
- **技术栈**: {React/Node/TypeScript/etc}
- **当前阶段**: {planning/development/testing}
- **最后更新**: {YYYY-MM-DD}

## 文档导航
| 文档 | 用途 | 何时阅读 |
|------|------|----------|
| [docs/executive-plans/roadmap.md] | 项目路线图 | 第一次会话 |
| [docs/executive-plans/current-sprint.md] | 当前迭代 | 每次会话 |
| [docs/design-docs/architecture.md] | 架构设计 | 实现功能前 |
| [docs/references/conventions.md] | 代码规范 | 编码前 |

## 关键文件
| 文件 | 作用 |
|------|------|
| `features.json` | 功能清单 |
| `claude-progress.txt` | 会话历史 |
| `init.sh` | 环境启动 |

## 当前状态
- **功能进度**: {X}/{Y} ({Z}%)
- **当前冲刺**: Sprint {N}
- **优先级**: {描述}
- **已知问题**: {关键问题}
```

**Key constraint**: AGENTS.md must be under 100 lines. Detailed content goes into docs/.

## Five-Layer Architecture

```
┌─────────────────────────────────────┐
│           UI Layer                  │  ← Components, pages, views
│    (components, pages, views)       │
├─────────────────────────────────────┤
│         Service Layer               │  ← Business logic, use cases
│   (services, use-cases, workflows)  │
├─────────────────────────────────────┤
│         Runtime Layer               │  ← Config, DI, startup
│   (runtime, config, container)      │
├─────────────────────────────────────┤
│       Repository Layer              │  ← Data access abstraction
│   (repositories, gateways)          │
├─────────────────────────────────────┤
│        Types Layer                  │  ← Shared type definitions
│       (types, interfaces)           │
└─────────────────────────────────────┘

Dependency Rules:
- UI → Service, Runtime, Types
- Service → Repository, Runtime, Types
- Runtime → Repository, Types
- Repository → Types
- Types → (nothing)
```

## Common Failure Modes

| Problem | Cause | Solution |
|---------|-------|----------|
| One-shotting | Agent tries to build everything | Enforce one feature per session |
| Premature victory | Feature marked done without testing | Require end-to-end verification |
| Undocumented bugs | Agent leaves broken state | Run smoke tests first |
| Lost context | Agent forgets previous work | Read AGENTS.md every session |
| Context overflow | Session runs too long | Stop after 2 hours, start new session |
| Architecture drift | Agent bypasses layers | Linter enforces constraints |
| Documentation bloat | Too much in AGENTS.md | Progressive Disclosure pattern |

## References

For detailed information, see the references directory:

- **agent-legibility.md**: Code organization optimized for Agent understanding
- **progressive-disclosure.md**: Layered documentation structure
- **architectural-constraints.md**: Five-layer architecture and custom linters
- **architecture-patterns.md**: Detailed architectural patterns and implementation strategies
- **best-practices.md**: Comprehensive best practices for project setup, feature management, and session workflows
- **troubleshooting.md**: Common issues and solutions

Load these references when:
- Setting up a new project (read agent-legibility.md, progressive-disclosure.md, architectural-constraints.md)
- Designing architecture (read architectural-constraints.md)
- Running into issues (read troubleshooting.md)
- Wanting to follow best practices (read best-practices.md)

## Bundled Resources

### Scripts (`scripts/`)

| Script | Purpose | Usage |
|--------|---------|-------|
| `init_project.py` | Initialize new harness project | `python3 init_project.py "Name" --type web` |
| `validate_project.py` | Validate project structure | `python3 validate_project.py --path ./project` |
| `generate_features.py` | Generate feature list | `python3 generate_features.py "Name" --type web` |
| `lint/layer-check.py` | Check layer dependencies | `python3 lint/layer-check.py` |
| `lint/naming-check.py` | Check file naming | `python3 lint/naming-check.py` |
| `lint/structure-check.py` | Check directory structure | `python3 lint/structure-check.py` |

### Assets (`assets/`)

Template files for initializing projects:
- `features-template.json`: Feature list template
- `progress-template.md`: Progress log template
- `init-template.sh`: Environment script template
- `readme-template.md`: README template
- `agents-template.md`: AGENTS.md template (NEW)
- `linter-template.py`: Custom linter template (NEW)

### References (`references/`)

Documentation for detailed guidance:
- `agent-legibility.md`: Agent-optimized code organization
- `progressive-disclosure.md`: Documentation structure
- `architectural-constraints.md`: Enforced architecture
- `architecture-patterns.md`: Architectural patterns
- `best-practices.md`: Best practices guide
- `troubleshooting.md`: Troubleshooting guide

## Example Workflow

```bash
# 1. Initialize project
python3 scripts/init_project.py "My App" --type web --path ./my-app
cd ./my-app

# 2. Review generated files
cat AGENTS.md                    # Entry point
cat features.json                # Feature list
cat claude-progress.txt          # Progress log
ls docs/                         # Documentation structure

# 3. First session (Initializer Agent)
# Agent reads prompt, sets up environment, commits initial files

# 4. Subsequent sessions
# Agent reads AGENTS.md
# Agent reads relevant docs/ files
# Agent runs init.sh
# Agent picks one feature
# Agent implements, tests, commits
# Agent updates progress log

# 5. Validate
python3 scripts/validate_project.py --path ./my-app
```

## Best Practices Summary

**Do:**
- Use JSON for features (not Markdown)
- Work on ONE feature per session
- Test end-to-end before marking complete
- Commit with descriptive messages
- Update AGENTS.md every session
- Update progress log every session
- Run smoke tests first
- Follow Progressive Disclosure (AGENTS.md → docs/)
- Enforce architecture with linters
- Write Agent-legible code

**Don't:**
- Let agents one-shot multiple features
- Allow premature victory without testing
- Skip documentation
- Leave environment in broken state
- Work on multiple features at once
- Put everything in AGENTS.md (use docs/)
- Bypass architecture layers
- Write code for human aesthetics over Agent understanding

## License

MIT - Free to use and modify.

---

> **Remember**: The key insight from Anthropic is finding a way for agents to quickly understand the state of work when starting with a fresh context window. The key insight from OpenAI is building infrastructure that makes Agent success inevitable, not just possible. Combine both: Progressive Disclosure for state understanding, and Hard Constraints for guaranteed quality.
