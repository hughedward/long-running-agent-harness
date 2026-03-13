#!/usr/bin/env python3
"""
File naming convention checker
Ensures files follow naming conventions for Agent legibility
"""

import os
import re
import sys
from pathlib import Path

# Naming rules by directory
NAMING_RULES = {
    'types/': {
        'pattern': r'^[a-z-]+-types\.ts$',
        'example': 'user-types.ts',
        'description': 'Type files must end with -types.ts'
    },
    'repositories/': {
        'pattern': r'^[a-z-]+-repository\.ts$',
        'example': 'user-repository.ts',
        'description': 'Repository files must end with -repository.ts',
        'exceptions': ['index.ts']  # Allow index.ts
    },
    'services/': {
        'pattern': r'^[a-z-]+-service\.ts$',
        'example': 'user-service.ts',
        'description': 'Service files must end with -service.ts',
        'exceptions': ['index.ts']
    },
    'runtime/': {
        'pattern': r'^[a-z-]+\.ts$',
        'example': 'config.ts',
        'description': 'Runtime files must be lowercase with dashes',
        'exceptions': ['index.ts']
    },
}

def check_naming(filepath: str) -> list[str]:
    """Check if a file follows naming conventions"""
    errors = []
    filename = os.path.basename(filepath)

    for dir_pattern, rule in NAMING_RULES.items():
        if dir_pattern in filepath:
            # Check exceptions
            if 'exceptions' in rule and filename in rule['exceptions']:
                return []

            if not re.match(rule['pattern'], filename):
                errors.append(
                    f"{filepath}: {rule['description']} (e.g., {rule['example']})"
                )

    return errors

def main():
    errors = []
    src_dir = Path('src')

    if not src_dir.exists():
        print("❌ src/ directory not found")
        sys.exit(1)

    for root, _, files in os.walk(src_dir):
        for file in files:
            if file.endswith('.ts') and not file.endswith('.d.ts'):
                filepath = os.path.join(root, file)
                errors.extend(check_naming(filepath))

    if errors:
        print("❌ Naming violations found:")
        print("")
        for error in errors:
            print(f"  - {error}")
        print("")
        print("Fix: Rename files to follow the conventions.")
        print("See docs/references/conventions.md for naming rules.")
        sys.exit(1)
    else:
        print("✅ All files follow naming conventions")
        sys.exit(0)

if __name__ == '__main__':
    main()
