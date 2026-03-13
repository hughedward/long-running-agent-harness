# {{PROJECT_NAME}}

## Overview
This project uses the long-running agent harness pattern for development.

## Quick Start

### Initial Setup
```bash
# Run the initializer (already done)
./init.sh
```

### Development Workflow
1. Read `claude-progress.txt` for current state
2. Read `features.json` for feature list
3. Run `./init.sh` to start environment
4. Pick one feature and implement it
5. Test end-to-end
6. Commit: `git commit -m "feat-XXX: description"`
7. Update `claude-progress.txt`

## Project Structure
```
.
├── features.json          # Feature requirements
├── claude-progress.txt    # Progress log
├── init.sh               # Environment setup
└── src/                  # Source code
```

## Environment
- **Type**: {{PROJECT_TYPE}}
- **Initialized**: {{TIMESTAMP}}

## Features
See `features.json` for complete feature list.
