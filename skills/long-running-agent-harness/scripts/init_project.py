#!/usr/bin/env python3
"""
Initialize a new project for long-running agent harness.
Sets up the initial environment with all required files.
"""

import os
import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def create_init_sh(project_type: str) -> str:
    """Create init.sh script based on project type."""

    if project_type == "web":
        return '''#!/bin/bash
set -e

echo "🚀 Initializing development environment..."

# Check Node version
node_version=$(node --version)
echo "✓ Node.js: $node_version"

# Install dependencies if needed
if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies..."
    npm ci
fi

# Set up environment if needed
if [ ! -f ".env.local" ]; then
    echo "⚙️  Creating local environment..."
    if [ -f ".env.example" ]; then
        cp .env.example .env.local
    else
        echo "NEXT_PUBLIC_APP_URL=http://localhost:3000" > .env.local
    fi
fi

# Start development server
echo "🔥 Starting development server..."
npm run dev &
SERVER_PID=$!

# Wait for server to be ready
echo "⏳ Waiting for server (timeout: 60s)..."
for i in {1..60}; do
    if curl -s http://localhost:3000 > /dev/null 2>&1; then
        echo "✅ Development server ready at http://localhost:3000"
        exit 0
    fi
    sleep 1
done

echo "❌ Server failed to start within 60 seconds"
kill $SERVER_PID 2>/dev/null || true
exit 1
'''

    elif project_type == "api":
        return '''#!/bin/bash
set -e

echo "🚀 Initializing API development environment..."

# Check Python version
python_version=$(python3 --version)
echo "✓ Python: $python_version"

# Create virtual environment if needed
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Set up environment if needed
if [ ! -f ".env" ]; then
    echo "⚙️  Creating environment file..."
    cp .env.example .env 2>/dev/null || echo "DATABASE_URL=sqlite:///app.db" > .env
fi

# Run database migrations if applicable
if [ -f "alembic.ini" ]; then
    echo "🗄️  Running migrations..."
    alembic upgrade head
fi

# Start development server
echo "🔥 Starting API server..."
uvicorn main:app --reload --host 0.0.0.0 --port 8000 &
SERVER_PID=$!

# Wait for server to be ready
echo "⏳ Waiting for server (timeout: 30s)..."
for i in {1..30}; do
    if curl -s http://localhost:8000/health > /dev/null 2>&1; then
        echo "✅ API server ready at http://localhost:8000"
        echo "📚 API docs at http://localhost:8000/docs"
        exit 0
    fi
    sleep 1
done

echo "❌ Server failed to start within 30 seconds"
kill $SERVER_PID 2>/dev/null || true
exit 1
'''

    else:
        return '''#!/bin/bash
set -e

echo "🚀 Initializing development environment..."

echo "✅ Environment initialized"
echo "📁 Working directory: $(pwd)"
'''


def create_progress_template(project_name: str) -> str:
    """Create the initial claude-progress.txt template."""
    return f"""# {project_name} - Project Progress Log

## Overview
- **Project**: {project_name}
- **Started**: {datetime.now().isoformat()}
- **Status**: 🟡 Initial Setup

## Session History

### {datetime.now().isoformat()} - Session #1 (Initializer)
- **Agent**: Initializer
- **Summary**: Project initialized with feature list and environment setup
- **Commits**: Initial setup
- **Status**: ✅ Environment ready
- **Notes**: Ready for coding agents to begin implementation

## Current State
- **Last Session**: #1
- **Completed Features**: 0
- **Next Priority**: Review features.json and start with highest priority
- **Known Issues**: None
- **Environment Status**: ✅ Initialized

## Quick Commands
```bash
# Start development environment
./init.sh

# Check feature status
cat features.json | jq '.features[] | select(.passes == false) | {{id, priority, description}}'

# View recent commits
git log --oneline -10
```
"""


def create_readme_template(project_name: str, project_type: str) -> str:
    """Create README.md template."""
    return f"""# {project_name}

## Overview
This project uses the long-running agent harness pattern for development.

See `AGENTS.md` for Agent-specific documentation and workflow.

## Quick Start

### Initial Setup
```bash
# Run the initializer (already done)
./init.sh
```

### Development Workflow
1. Read `AGENTS.md` for project overview and navigation
2. Read `docs/executive-plans/current-sprint.md` for current focus
3. Read `claude-progress.txt` for current state
4. Read `features.json` for feature list
5. Run `./init.sh` to start environment
6. Pick one feature and implement it
7. Test end-to-end
8. Commit: `git commit -m "feat-XXX: description"`
9. Update `claude-progress.txt` and `AGENTS.md`

## Project Structure
```
.
├── AGENTS.md              # Agent entry point (start here)
├── docs/                  # Progressive disclosure docs
│   ├── executive-plans/   # Roadmap and sprints
│   ├── design-docs/       # Architecture and data model
│   └── references/        # Conventions and troubleshooting
├── features.json          # Feature requirements
├── claude-progress.txt    # Progress log
├── init.sh               # Environment setup
└── src/                  # Source code (five-layer architecture)
    ├── types/
    ├── repositories/
    ├── runtime/
    ├── services/
    └── ui/
```

## Environment
- **Type**: {project_type}
- **Initialized**: {datetime.now().isoformat()}

## Features
See `features.json` for complete feature list.
"""


def create_gitignore(project_type: str) -> str:
    """Create .gitignore based on project type."""
    base = """# Dependencies
node_modules/
.venv/
venv/
__pycache__/
*.pyc

# Environment
.env
.env.local
.env.*.local

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Session state
.session/

# Build artifacts
build/
dist/
*.log
"""

    if project_type == "web":
        base += """
# Next.js
.next/
out/
dist/
*.log

# Testing
coverage/
.nyc_output/
"""
    elif project_type == "api":
        base += """
# Python
*.egg-info/
dist/
build/
.pytest_cache/
.coverage
htmlcov/

# Database
*.db
*.sqlite
"""

    return base


def create_agents_template(project_name: str, project_type: str) -> str:
    """Create AGENTS.md template - entry point for all agents."""
    return f"""# {project_name} - Agent Guide

## Quick Start

```bash
# 1. Start environment
./init.sh

# 2. View current tasks
cat features.json | jq '.features[] | select(.passes == false) | {{id, priority, description}}'

# 3. Check progress
cat claude-progress.txt

# 4. Run linter
npm run lint
```

## Project Overview

- **Type**: {project_type}
- **Tech Stack**: TBD (update after Initializer runs)
- **Current Stage**: Initial Setup
- **Last Updated**: {datetime.now().isoformat()}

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

- **Feature Progress**: 0/10 (0%)
- **Current Sprint**: Sprint 1
- **Current Priority**: Initial setup complete, ready for implementation
- **Known Issues**: None
- **Environment Status**: Initialized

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
"""


def create_roadmap_template() -> str:
    """Create docs/executive-plans/roadmap.md template."""
    return """# Product Roadmap

## Phase 1: MVP (Sprint 1-2)
Focus on core functionality and basic infrastructure.

- [ ] User authentication (login/logout)
- [ ] Basic CRUD operations
- [ ] Core UI components
- [ ] Database setup
- [ ] Basic API endpoints

## Phase 2: Feature Expansion (Sprint 3-4)
Add essential features for production use.

- [ ] Advanced search/filtering
- [ ] User roles and permissions
- [ ] File upload/download
- [ ] Email notifications
- [ ] API rate limiting

## Phase 3: Optimization (Sprint 5-6)
Polish and prepare for scale.

- [ ] Performance optimization
- [ ] Caching layer
- [ ] Monitoring and logging
- [ ] Error handling improvements
- [ ] Documentation completion

## Success Metrics

- All Phase 1 features passing end-to-end tests
- 90%+ test coverage
- Performance benchmarks met
- Zero critical bugs
"""


def create_sprint_template() -> str:
    """Create docs/executive-plans/current-sprint.md template."""
    return """# Sprint 1 (Initial Setup)

## Goal
Set up project infrastructure and complete initial feature planning.

## Planned Features
| ID | Feature | Status |
|----|---------|--------|
| feat-001 | Project initialization | Completed |
| feat-002 | Core setup | Not Started |
| feat-003 | Basic structure | Not Started |

## Blockers
None

## Retrospective
N/A - Initial sprint
"""


def create_architecture_template() -> str:
    """Create docs/design-docs/architecture.md template."""
    return """# Architecture Design

## System Overview

This project follows the five-layer architecture pattern optimized for Agent development.

## Layer Structure

```
┌─────────────────────────────────────┐
│           UI Layer                  │  Components, pages, views
├─────────────────────────────────────┤
│         Service Layer               │  Business logic, use cases
├─────────────────────────────────────┤
│         Runtime Layer               │  Config, DI, startup
├─────────────────────────────────────┤
│       Repository Layer              │  Data access
├─────────────────────────────────────┤
│        Types Layer                  │  Shared types
└─────────────────────────────────────┘
```

## Dependency Rules

- **UI Layer** can import: Types, Runtime, Services
- **Service Layer** can import: Types, Repositories, Runtime
- **Runtime Layer** can import: Types, Repositories
- **Repository Layer** can import: Types only
- **Types Layer** cannot import anything from other layers

## Data Flow

```
UI → Service → Repository → Database
 ↑                            ↓
 └──────── Response ──────────┘
```

## Key Decisions

1. **Five-layer architecture**: Clear separation of concerns, enforceable by linter
2. **Dependency injection**: Managed in Runtime layer
3. **Repository pattern**: Abstract data access for testability
4. **Vertical slices**: Feature-based organization within layers

## Enforcing Architecture

Run `npm run lint:layer` to verify layer dependencies.

Violations will fail the build.
"""


def create_data_model_template() -> str:
    """Create docs/design-docs/data-model.md template."""
    return """# Data Model

## Core Entities

Define your core entities here. Example:

### User
```typescript
interface User {
  id: string;           // UUID
  email: string;        // Unique
  name: string;
  role: 'user' | 'admin';
  createdAt: Date;
  updatedAt: Date;
}
```

## Relationships

Document entity relationships. Example:

```
User ||--o{ Order : places
Order ||--|{ OrderItem : contains
Product ||--o{ OrderItem : included
```

## Database Schema

Document your database schema here.

## Migration Strategy

Document how to handle schema changes.
"""


def create_conventions_template() -> str:
    """Create docs/references/conventions.md template."""
    return """# Code Conventions

## Naming

### Files
- Types: `user-types.ts`
- Repositories: `user-repository.ts`
- Services: `user-service.ts`
- UI components: `UserProfile.tsx`

### Variables
- camelCase: `userName`, `orderCount`
- Constants: UPPER_SNAKE_CASE: `API_URL`
- Booleans: prefix with `is`, `has`, `should`: `isActive`

### Classes/Interfaces
- PascalCase: `UserService`, `OrderRepository`
- No `I` prefix for interfaces: `User` (not `IUser`)

## Import Order

```typescript
// 1. External dependencies
import React from 'react';

// 2. Internal absolute imports
import { User } from '~/types';

// 3. Internal relative imports
import { formatUser } from './utils';
```

## Error Handling

- Use custom error classes
- Catch at boundaries
- Never swallow errors
"""


def create_troubleshooting_template() -> str:
    """Create docs/references/troubleshooting.md template."""
    return """# Troubleshooting

## Common Issues

### Environment won't start
**Symptom**: `./init.sh` fails
**Check**:
- Node/Python version
- Dependencies installed
- Ports not in use

### Tests fail
**Symptom**: E2E tests timeout
**Check**:
- Development server running
- Database accessible
- Environment variables set

### Linter fails
**Symptom**: `npm run lint` fails
**Check**:
- Layer dependencies correct
- File naming follows conventions
- Directory structure valid

## Debug Commands

```bash
# Check server
curl http://localhost:3000/health

# Check database
npm run db:status

# View logs
tail -f logs/app.log
```

## Getting Help

1. Check this document
2. Review architecture.md
3. Check git history for similar issues
4. Document solution here for future reference
"""


def create_package_json_scripts() -> str:
    """Create package.json scripts section for linting."""
    return """{
  "scripts": {
    "lint": "npm run lint:layer && npm run lint:naming && npm run lint:structure",
    "lint:layer": "python3 scripts/lint/layer-check.py",
    "lint:naming": "python3 scripts/lint/naming-check.py",
    "lint:structure": "python3 scripts/lint/structure-check.py",
    "pre-commit": "npm run lint"
  }
}"""


def create_layer_check_script() -> str:
    """Create layer-check.py linter script."""
    return '''#!/usr/bin/env python3
"""
Layer dependency checker
Enforces five-layer architecture rules
"""

import os
import re
import sys
from pathlib import Path

LAYER_ORDER = ['types', 'repositories', 'runtime', 'services', 'ui']

ALLOWED_DEPS = {
    'types': [],
    'repositories': ['types'],
    'runtime': ['types', 'repositories'],
    'services': ['types', 'repositories', 'runtime'],
    'ui': ['types', 'runtime', 'services'],
}

def get_layer(filepath: str) -> str | None:
    parts = Path(filepath).parts
    for layer in LAYER_ORDER:
        if layer in parts:
            return layer
    return None

def extract_imports(content: str) -> list[tuple[str, str]]:
    imports = []
    pattern1 = r"import\\s+.*?\\s+from\\s+['\"

# This is a partial file - the complete version is in assets/
# This template will be copied and customized

def main():
    print("Layer check - template")
    print("See assets/layer-check-template.py for full implementation")

if __name__ == '__main__':
    main()
'''


def run_command(cmd: list, cwd: str = None) -> bool:
    """Run a shell command and return success status."""
    try:
        result = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            check=True
        )
        return True
    except subprocess.CalledProcessError as e:
        print(f"Command failed: {' '.join(cmd)}")
        print(f"Error: {e.stderr}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Initialize a project for long-running agent harness"
    )
    parser.add_argument(
        "project_name",
        help="Name of the project"
    )
    parser.add_argument(
        "--type",
        choices=["web", "api", "mobile", "cli"],
        default="web",
        help="Type of project (default: web)"
    )
    parser.add_argument(
        "--path",
        "-p",
        default=".",
        help="Project path (default: current directory)"
    )
    parser.add_argument(
        "--no-git",
        action="store_true",
        help="Skip git initialization"
    )

    args = parser.parse_args()

    project_path = Path(args.path).resolve()

    print(f"🚀 Initializing '{args.project_name}' at {project_path}")

    # Create project directory if it doesn't exist
    project_path.mkdir(parents=True, exist_ok=True)

    # 1. Create init.sh
    init_sh_content = create_init_sh(args.type)
    init_sh_path = project_path / "init.sh"
    with open(init_sh_path, 'w') as f:
        f.write(init_sh_content)
    init_sh_path.chmod(0o755)
    print("✅ Created init.sh")

    # 2. Create claude-progress.txt
    progress_content = create_progress_template(args.project_name)
    with open(project_path / "claude-progress.txt", 'w') as f:
        f.write(progress_content)
    print("✅ Created claude-progress.txt")

    # 3. Generate features.json
    # Import and use the generate_features module
    sys.path.insert(0, str(Path(__file__).parent))
    from generate_features import generate_web_app_features, generate_api_features

    if args.type == "web":
        features = generate_web_app_features(args.project_name)
    elif args.type == "api":
        features = generate_api_features(args.project_name)
    else:
        features = generate_web_app_features(args.project_name)

    with open(project_path / "features.json", 'w') as f:
        json.dump(features, f, indent=2)
    print(f"✅ Created features.json with {features['total_count']} features")

    # 4. Create README.md
    readme_content = create_readme_template(args.project_name, args.type)
    with open(project_path / "README.md", 'w') as f:
        f.write(readme_content)
    print("✅ Created README.md")

    # 5. Create .gitignore
    gitignore_content = create_gitignore(args.type)
    with open(project_path / ".gitignore", 'w') as f:
        f.write(gitignore_content)
    print("✅ Created .gitignore")

    # 6. Create AGENTS.md (entry point for all agents)
    agents_content = create_agents_template(args.project_name, args.type)
    with open(project_path / "AGENTS.md", 'w') as f:
        f.write(agents_content)
    print("✅ Created AGENTS.md")

    # 7. Create docs/ directory structure
    docs_base = project_path / "docs"
    (docs_base / "executive-plans").mkdir(parents=True, exist_ok=True)
    (docs_base / "design-docs").mkdir(parents=True, exist_ok=True)
    (docs_base / "references" / "decisions").mkdir(parents=True, exist_ok=True)

    # Create docs content
    with open(docs_base / "executive-plans" / "roadmap.md", 'w') as f:
        f.write(create_roadmap_template())
    with open(docs_base / "executive-plans" / "current-sprint.md", 'w') as f:
        f.write(create_sprint_template())
    with open(docs_base / "design-docs" / "architecture.md", 'w') as f:
        f.write(create_architecture_template())
    with open(docs_base / "design-docs" / "data-model.md", 'w') as f:
        f.write(create_data_model_template())
    with open(docs_base / "references" / "conventions.md", 'w') as f:
        f.write(create_conventions_template())
    with open(docs_base / "references" / "troubleshooting.md", 'w') as f:
        f.write(create_troubleshooting_template())
    print("✅ Created docs/ directory structure")

    # 8. Create linter scripts
    lint_dir = project_path / "scripts" / "lint"
    lint_dir.mkdir(parents=True, exist_ok=True)

    # Copy linter templates from assets
    assets_dir = Path(__file__).parent.parent / "assets"
    linter_files = [
        "layer-check-template.py",
        "naming-check-template.py",
        "structure-check-template.py"
    ]

    for template_file in linter_files:
        template_path = assets_dir / template_file
        if template_path.exists():
            target_name = template_file.replace("-template", "")
            with open(template_path, 'r') as f:
                linter_content = f.read()
            target_path = lint_dir / target_name
            with open(target_path, 'w') as f:
                f.write(linter_content)
            target_path.chmod(0o755)

    print("✅ Created linter scripts")

    # 9. Create src/ directory structure (five-layer architecture)
    src_dir = project_path / "src"
    (src_dir / "types").mkdir(parents=True, exist_ok=True)
    (src_dir / "repositories").mkdir(parents=True, exist_ok=True)
    (src_dir / "runtime").mkdir(parents=True, exist_ok=True)
    (src_dir / "services").mkdir(parents=True, exist_ok=True)
    (src_dir / "ui").mkdir(parents=True, exist_ok=True)
    print("✅ Created src/ directory structure")

    # 10. Initialize git repository
    if not args.no_git and not (project_path / ".git").exists():
        if run_command(["git", "init"], cwd=str(project_path)):
            run_command(["git", "add", "."], cwd=str(project_path))
            run_command(
                ["git", "commit", "-m", f"Initial setup for {args.project_name}"],
                cwd=str(project_path)
            )
            print("✅ Initialized git repository")
        else:
            print("⚠️  Git initialization failed")

    print(f"\n🎉 Project '{args.project_name}' initialized successfully!")
    print(f"\n📁 Location: {project_path}")
    print(f"\n📋 Files created:")
    print(f"  - AGENTS.md (Agent entry point)")
    print(f"  - docs/ (Progressive disclosure documentation)")
    print(f"  - features.json (Feature requirements)")
    print(f"  - claude-progress.txt (Progress log)")
    print(f"  - init.sh (Environment setup)")
    print(f"  - scripts/lint/ (Architecture enforcement)")
    print(f"  - src/ (Five-layer architecture)")
    print(f"\nNext steps:")
    print(f"  1. cd {project_path}")
    print(f"  2. Review AGENTS.md")
    print(f"  3. Review docs/executive-plans/roadmap.md")
    print(f"  4. Run ./init.sh to start development")
    print(f"  5. Start implementing features!")

    return 0


if __name__ == "__main__":
    sys.exit(main())
