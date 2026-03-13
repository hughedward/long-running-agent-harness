# Long-Running Agent Harness

<p align="right">
  <strong>English</strong> | <a href="./README.zh-CN.md">中文</a>
</p>

> 🚀 Enable AI Agents to work efficiently across multiple sessions without losing context
> Combining Anthropic's Two-Agent Pattern with OpenAI's Harness Engineering best practices

<p align="center">
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-core-concepts">Core Concepts</a> •
  <a href="#-project-structure">Project Structure</a> •
  <a href="#-usage-guide">Usage Guide</a> •
  <a href="#-best-practices">Best Practices</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Agent-AI%20Powered-blue?style=flat-square" alt="AI Powered">
  <img src="https://img.shields.io/badge/Anthropic-Research-green?style=flat-square" alt="Anthropic Research">
  <img src="https://img.shields.io/badge/OpenAI-Engineering-purple?style=flat-square" alt="OpenAI Engineering">
  <img src="https://img.shields.io/badge/Context-Window%20Management-orange?style=flat-square" alt="Context Management">
</p>

---

## 📖 Introduction

**Long-Running Agent Harness** is a production-grade framework that combines research from two leading AI labs:

- **[Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)**'s **Two-Agent Pattern**
- **[OpenAI](https://openai.com/index/harness-engineering/)**'s **Harness Engineering** principles (Agent Legibility, Progressive Disclosure, Architectural Constraints)

Specifically designed to solve the challenges AI Agents face when working **across multiple context windows**, enabling Agents to work like professional software engineers on **long-term, sustainable** projects.

### Why This Framework?

Imagine a software project where engineers take turns working, but each new engineer knows nothing about previous work. This is the reality AI Agents face: **every session starts with a fresh context**.

This framework enables Agents to:

- ✅ **Iterate Continuously** - Maintain work state across sessions
- ✅ **Incremental Development** - Focus on one feature at a time
- ✅ **Quality Assurance** - End-to-end testing for every feature
- ✅ **State Transparency** - Always know project progress

---

## ✨ Features

| Feature | Description | Source |
|---------|-------------|--------|
| 🎯 **Two-Agent Architecture** | Initializer Agent setup + Coding Agent iteration | Anthropic |
| 📋 **Structured Feature List** | JSON format, all features initially marked as failing | Anthropic |
| 📝 **Session History Tracking** | Markdown progress logs, readable by both humans and Agents | Anthropic |
| 📖 **Progressive Disclosure** | AGENTS.md entry point + layered docs/ structure | OpenAI |
| 🏗️ **Five-Layer Architecture** | Types → Repositories → Runtime → Services → UI | OpenAI |
| 🔒 **Architectural Hard Constraints** | Custom linters enforcing layer dependency rules | OpenAI |
| 👁️ **Agent Legibility** | Code organization optimized for Agent understanding | OpenAI |
| 🚀 **One-Command Environment** | `init.sh` script for automatic dev environment setup | Anthropic |
| ✅ **Auto-Validation** | Built-in tools to verify project structure | Anthropic |
| 🔧 **Multi-Project Type Support** | Web, API, Mobile, CLI project templates | Anthropic |

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/long-running-agent-harness.git
cd long-running-agent-harness

# Or download the script directly
curl -O https://raw.githubusercontent.com/yourusername/long-running-agent-harness/main/skills/long-running-agent-harness/scripts/init_project.py
```

### Initialize New Project

```bash
# Initialize Web project
python3 skills/long-running-agent-harness/scripts/init_project.py "My Web App" --type web --path ./my-app

# Initialize API project
python3 skills/long-running-agent-harness/scripts/init_project.py "My API" --type api --path ./my-api

# Enter project
cd ./my-app
```

### Project Structure

After initialization, your project contains:

```
my-app/
├── AGENTS.md               # 📖 Agent entry point (<100 lines)
├── docs/
│   ├── executive-plans/    # 📋 Executive plans
│   │   ├── roadmap.md      # Product roadmap
│   │   └── current-sprint.md # Current sprint
│   ├── design-docs/        # 🏗️ Design docs
│   │   ├── architecture.md # Architecture design
│   │   └── data-model.md   # Data model
│   └── references/         # 📚 References
│       ├── conventions.md  # Coding conventions
│       └── troubleshooting.md # Troubleshooting
├── features.json           # 📋 Feature requirements (core file)
├── claude-progress.txt     # 📝 Session progress log
├── init.sh                # 🚀 Environment startup script
├── README.md              # 📖 Project documentation
├── .gitignore             # 🚫 Git ignore config
├── scripts/lint/          # 🔒 Architecture constraint checks
│   ├── layer-check.py     # Layer dependency check
│   ├── naming-check.py    # Naming convention check
│   └── structure-check.py # Directory structure check
└── src/                   # 💻 Source code (five-layer architecture)
    ├── types/             # Type definitions
    ├── repositories/      # Data access
    ├── runtime/           # Runtime/config
    ├── services/          # Business logic
    └── ui/                # UI components
```

### Validate Project

```bash
python3 skills/long-running-agent-harness/scripts/validate_project.py --path ./my-app
```

---

## 🧠 Core Concepts

### The Problem: Long-Running Agent Challenges

Agents work in **discrete sessions**, each new session has no memory of previous work:

```
Session 1      Session 2      Session 3
  │              │              │
  ▼              ▼              ▼
Work A ──??──→ Work B ──??──→ Work C
  │              │              │
Context Lost   Context Lost   Context Lost
```

### Solution: Two-Agent Architecture

Pass state between sessions through **structured artifacts**:

```
┌─────────────────────────────────────────────────────────────┐
│                    First Session                            │
│  ┌──────────────┐                                          │
│  │ Initializer  │ Creates:                                 │
│  │ Agent        │  - features.json (all marked failing)    │
│  │              │  - claude-progress.txt (progress log)    │
│  │              │  - init.sh (environment script)          │
│  │              │  - Git repo + initial commit             │
│  └──────────────┘                                          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Session N                                │
│  ┌──────────────┐                                          │
│  │ Coding       │ Workflow:                                │
│  │ Agent        │  1. Read claude-progress.txt            │
│  │              │  2. Read features.json                   │
│  │              │  3. Run ./init.sh to start environment   │
│  │              │  4. Select highest priority feature      │
│  │              │  5. Implement feature + end-to-end test  │
│  │              │  6. Commit code + update progress log    │
│  └──────────────┘                                          │
└─────────────────────────────────────────────────────────────┘
```

### Key Artifacts

| File | Purpose | Format |
|------|---------|--------|
| `features.json` | Source of truth for requirements, all start as `passes: false` | JSON |
| `claude-progress.txt` | Session history, helps Agent quickly understand state | Markdown |
| `init.sh` | One-command dev environment startup, ensures consistency | Shell |
| Git History | Code change log with descriptive commit messages | Git |

---

## 📝 Usage Guide

### 1. Initializer Agent Prompt

Use this prompt for the first session:

```
You are the Initializer Agent. Your task is to set up the environment for a long-running project.

Task: Initialize environment for "{PROJECT_DESCRIPTION}"

Required Outputs:

1. **init.sh**: Must be able to:
   - Install dependencies
   - Set environment variables
   - Start development server
   - Verify server is running

2. **features.json**: Complete JSON file with:
   - At least 10 features
   - Each feature has: id, category, priority, description, steps[], passes (false)
   - All features initially marked as failing

3. **claude-progress.txt**: Initial progress log with:
   - Project description
   - Environment details
   - Session template

4. **Initial Git Commit**: Commit all files with message "Initial setup: {description}"

Constraints:
- Do NOT implement any features yet, only scaffold
- Ensure the next Agent understands what needs to be built
- Test that init.sh actually works before finishing
```

### 2. Coding Agent Prompt

Use this prompt for subsequent sessions:

```
You are the Coding Agent. Your task is to implement one feature at a time.

Session Startup (ALWAYS DO FIRST):
1. Run `pwd` to confirm working directory
2. Read `claude-progress.txt` to understand current state
3. Read `features.json` to see feature list
4. Run `git log --oneline -10` to see recent work
5. Run `./init.sh` to start environment
6. Perform basic smoke test (e.g., load homepage)

Your Task:
- Choose ONE failing feature from features.json (by priority)
- Implement it completely
- End-to-end testing
- Mark as passing in features.json
- Commit with descriptive message
- Update claude-progress.txt

Rules:
- Work on ONE feature at a time
- Keep code in "merge-to-main ready" state
- Use git to revert broken changes
- Test like a human user (use browser automation for web apps)
- Do not mark features as passing until fully verified
- If stuck, document the issue and commit what works

End of Session:
1. Ensure all tests pass
2. Commit changes: `git commit -m "feat-[ID]: [description]"`
3. Update claude-progress.txt with session summary
4. Document next feature to handle
```

### 3. Feature List Structure

```json
{
  "version": "1.0.0",
  "project": "My Project",
  "features": [
    {
      "id": "feat-001",
      "category": "ui",
      "priority": "high",
      "description": "Clear, actionable feature description",
      "steps": [
        "Step 1: Perform specific action",
        "Step 2: Verify expected result",
        "Step 3: Check edge cases"
      ],
      "passes": false,
      "notes": ""
    }
  ],
  "completed_count": 0,
  "total_count": 1
}
```

**Critical Rules**:
- All features start with `"passes": false`
- Coding Agents can ONLY modify the `passes` field and add notes
- **Never** allow removing or editing test steps
- Use JSON over Markdown (Agents less likely to inappropriately change)
- Include detailed, verifiable steps for each feature

---

## 🎯 Common Failure Modes & Solutions

| Problem | Cause | Solution |
|---------|-------|----------|
| **One-shotting** | Agent tries to implement all features at once | Enforce one feature per session |
| **Premature Victory** | Feature marked done without testing | Require end-to-end verification |
| **Undocumented Bugs** | Agent leaves broken state | Run smoke tests first |
| **Lost Context** | Agent forgets previous work | Read AGENTS.md every session |
| **Context Overflow** | Session runs too long | Stop after 2 hours, start new session |
| **Architecture Drift** | Agent bypasses layer architecture | Linter enforcement |
| **Documentation Bloat** | Too much content in AGENTS.md | Progressive Disclosure pattern |

---

## 📚 Best Practices

### ✅ Do

- Use JSON for feature lists (not Markdown)
- Work on ONE feature per session
- Test end-to-end before marking complete
- Commit with descriptive messages
- Update AGENTS.md and progress log every session
- Run smoke tests first
- **Follow Progressive Disclosure** (AGENTS.md → docs/)
- **Run Linter checks** (`npm run lint`)
- **Follow Five-Layer Architecture** (Types → UI)
- **Write Agent-legible code** (explicit, predictable)

### ❌ Don't

- Let Agents one-shot multiple features
- Allow premature victory without testing
- Skip documentation
- Leave broken environment
- Work on multiple features at once
- **Put everything in AGENTS.md** (use docs/)
- **Bypass architecture layers** (blocked by Linter)
- **Sacrifice readability for aesthetics** (Agent-first)

---

## 🔧 Tool Scripts

### `init_project.py` - Initialize New Project

```bash
python3 skills/long-running-agent-harness/scripts/init_project.py "Project Name" --type web --path ./project-path
```

**Parameters**:
- `--type`: Project type (web, api, mobile, cli)
- `--path`: Project path
- `--no-git`: Skip Git initialization

### `validate_project.py` - Validate Project

```bash
python3 skills/long-running-agent-harness/scripts/validate_project.py --path ./project-path
```

Validates:
- Required files exist (AGENTS.md, features.json, etc.)
- docs/ structure is complete
- src/ five-layer architecture directories are correct
- features.json structure is correct
- init.sh is executable
- Linter scripts are configured
- Git repo is set up

### `generate_features.py` - Generate Feature List

```bash
python3 skills/long-running-agent-harness/scripts/generate_features.py "Project Name" --type web -o features.json
```

---

## 📂 Complete Example

```bash
# 1. Initialize project
python3 skills/long-running-agent-harness/scripts/init_project.py "My App" --type web --path ./my-app
cd ./my-app

# 2. Review generated files
cat features.json
cat claude-progress.txt

# 3. First Session: Initializer Agent
# Agent reads prompt, sets up environment, commits initial files

# 4. Session N: Coding Agent
# Agent reads progress log
# Agent runs init.sh
# Agent selects one feature
# Agent implements, tests, commits
# Agent updates progress log

# 5. Validate project state
python3 skills/long-running-agent-harness/scripts/validate_project.py --path ./my-app
```

---

## 🤝 Contributing

Contributions welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

### Development Workflow

```bash
# Clone repository
git clone https://github.com/yourusername/long-running-agent-harness.git

# Create feature branch
git checkout -b feature/amazing-feature

# Commit changes
git commit -m "feat: add amazing feature"

# Push branch
git push origin feature/amazing-feature

# Create Pull Request
```

---

## 📄 License

[MIT](LICENSE) © 2026

---

## 🙏 Acknowledgments

This framework combines research from two leading AI labs:

### Anthropic
- Original: [Effective Harnesses for Long-Running Agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- Contributions: Two-Agent Architecture, Structured Artifacts, Session Continuity
- Author: Justin Young and Anthropic Engineering Team

### OpenAI
- Original: [Harness Engineering](https://openai.com/index/harness-engineering/)
- Contributions: Agent Legibility, Progressive Disclosure, Architectural Hard Constraints
- Author: OpenAI Applied Engineering Team

Special thanks to the Claude Agent SDK team for tools and inspiration for long-running agents.

---

## 📞 Support & Feedback

- 🐛 [Report Bug](https://github.com/yourusername/long-running-agent-harness/issues)
- 💡 [Feature Request](https://github.com/yourusername/long-running-agent-harness/discussions)
- 📧 Contact: your-email@example.com

---

<p align="center">
  <b>Enable AI Agents to work like professional engineers</b><br>
  Persistent, Reliable, Predictable
</p>
