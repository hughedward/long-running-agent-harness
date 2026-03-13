#!/usr/bin/env python3
"""
Layer dependency checker
Enforces five-layer architecture rules
"""

import os
import re
import sys
from pathlib import Path

# Layer order from bottom to top
LAYER_ORDER = ['types', 'repositories', 'runtime', 'services', 'ui']

# Define which layers can depend on which
ALLOWED_DEPS = {
    'types': [],
    'repositories': ['types'],
    'runtime': ['types', 'repositories'],
    'services': ['types', 'repositories', 'runtime'],
    'ui': ['types', 'runtime', 'services'],
}

def get_layer(filepath: str) -> str | None:
    """Determine which layer a file belongs to"""
    parts = Path(filepath).parts
    for layer in LAYER_ORDER:
        if layer in parts:
            return layer
    return None

def extract_imports(content: str) -> list[tuple[str, str]]:
    """Extract all imports from TypeScript/JavaScript file"""
    imports = []

    # Match: import ... from 'path'
    pattern1 = r"import\s+.*?\s+from\s+['\"](.+?)['\"]"
    for match in re.finditer(pattern1, content):
        imports.append(('es6', match.group(1)))

    # Match: import('path')
    pattern2 = r"import\(['\"](.+?)['\"]\)"
    for match in re.finditer(pattern2, content):
        imports.append(('dynamic', match.group(1)))

    return imports

def check_import(source_file: str, import_path: str) -> tuple[bool, str]:
    """Check if an import violates layer rules"""
    source_layer = get_layer(source_file)
    if not source_layer:
        return True, ""

    # Skip external dependencies
    if not import_path.startswith('.') and not import_path.startswith('~') and not import_path.startswith('@/'):
        return True, ""

    # Determine target layer
    target_layer = None
    for layer in LAYER_ORDER:
        if layer in import_path:
            target_layer = layer
            break

    if not target_layer:
        return True, ""

    # Check if allowed
    allowed = ALLOWED_DEPS.get(source_layer, [])
    if target_layer not in allowed:
        return False, f"{source_layer} cannot import from {target_layer}"

    return True, ""

def main():
    errors = []
    src_dir = Path('src')

    if not src_dir.exists():
        print("❌ src/ directory not found")
        sys.exit(1)

    for root, _, files in os.walk(src_dir):
        for file in files:
            if file.endswith(('.ts', '.tsx', '.js', '.jsx')):
                filepath = os.path.join(root, file)

                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                except Exception as e:
                    print(f"⚠️  Warning: Could not read {filepath}: {e}")
                    continue

                imports = extract_imports(content)
                for import_type, import_path in imports:
                    valid, message = check_import(filepath, import_path)
                    if not valid:
                        errors.append(f"{filepath}: {message} (import: {import_path})")

    if errors:
        print("❌ Layer violations found:")
        print("")
        for error in errors:
            print(f"  - {error}")
        print("")
        print("Fix: Move the import to the correct layer or refactor the code.")
        print("See docs/design-docs/architecture.md for layer rules.")
        sys.exit(1)
    else:
        print("✅ No layer violations")
        sys.exit(0)

if __name__ == '__main__':
    main()
