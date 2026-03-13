#!/usr/bin/env python3
"""
Directory structure checker
Verifies the project follows the five-layer architecture structure
"""

import os
import sys
from pathlib import Path

# Required directories for five-layer architecture
REQUIRED_DIRS = [
    'src/types',
    'src/repositories',
    'src/runtime',
    'src/services',
    'src/ui',
]

# Required docs directories
REQUIRED_DOCS = [
    'docs/executive-plans',
    'docs/design-docs',
    'docs/references',
    'docs/references/decisions',
]

# Required root files
REQUIRED_ROOT_FILES = [
    'AGENTS.md',
    'features.json',
    'claude-progress.txt',
    'init.sh',
    'README.md',
]

def check_directory(path: str, required: list[str]) -> list[str]:
    """Check if required directories exist"""
    errors = []
    for dir_path in required:
        full_path = os.path.join(path, dir_path)
        if not os.path.isdir(full_path):
            errors.append(f"Missing directory: {dir_path}")
    return errors

def check_files(path: str, required: list[str]) -> list[str]:
    """Check if required files exist"""
    errors = []
    for file_path in required:
        full_path = os.path.join(path, file_path)
        if not os.path.isfile(full_path):
            errors.append(f"Missing file: {file_path}")
    return errors

def main():
    errors = []

    # Check directories
    errors.extend(check_directory('.', REQUIRED_DIRS))
    errors.extend(check_directory('.', REQUIRED_DOCS))

    # Check root files
    errors.extend(check_files('.', REQUIRED_ROOT_FILES))

    # Check init.sh is executable
    init_sh = Path('init.sh')
    if init_sh.exists():
        if not os.access(init_sh, os.X_OK):
            errors.append("init.sh is not executable (run: chmod +x init.sh)")

    if errors:
        print("❌ Structure violations found:")
        print("")
        for error in errors:
            print(f"  - {error}")
        print("")
        print("Fix: Create missing directories and files.")
        print("See references/architectural-constraints.md for structure requirements.")
        sys.exit(1)
    else:
        print("✅ Project structure follows conventions")
        sys.exit(0)

if __name__ == '__main__':
    main()
