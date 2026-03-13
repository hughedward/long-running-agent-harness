#!/usr/bin/env python3
"""
Validate that a project follows the long-running agent harness pattern.
Checks for required files, valid JSON structure, and best practices.
"""

import json
import argparse
import sys
from pathlib import Path
from typing import List, Tuple


class HarnessValidator:
    """Validator for long-running agent harness projects."""

    def __init__(self, project_path: Path):
        self.project_path = Path(project_path).resolve()
        self.errors: List[str] = []
        self.warnings: List[str] = []

    def validate(self) -> bool:
        """Run all validations and return True if valid."""
        print(f"🔍 Validating project at: {self.project_path}\n")

        self._check_required_files()
        self._validate_docs_structure()
        self._validate_src_structure()
        self._validate_linter_scripts()
        self._validate_features_json()
        self._validate_progress_txt()
        self._validate_init_sh()
        self._validate_git_setup()

        return len(self.errors) == 0

    def _check_required_files(self):
        """Check that all required files exist."""
        required_files = [
            "AGENTS.md",           # Agent entry point (NEW)
            "features.json",
            "claude-progress.txt",
            "init.sh",
            "README.md",
            ".gitignore"
        ]

        for filename in required_files:
            filepath = self.project_path / filename
            if filepath.exists():
                print(f"✅ {filename}")
            else:
                self.errors.append(f"Missing required file: {filename}")
                print(f"❌ {filename} - NOT FOUND")

    def _validate_docs_structure(self):
        """Validate Progressive Disclosure docs structure."""
        print("\n📁 Checking docs/ structure...")

        required_dirs = [
            "docs/executive-plans",
            "docs/design-docs",
            "docs/references"
        ]

        required_docs = [
            "docs/executive-plans/roadmap.md",
            "docs/executive-plans/current-sprint.md",
            "docs/design-docs/architecture.md",
            "docs/references/conventions.md"
        ]

        for dir_path in required_dirs:
            full_path = self.project_path / dir_path
            if full_path.exists():
                print(f"  ✅ {dir_path}")
            else:
                self.warnings.append(f"Missing directory: {dir_path}")
                print(f"  ⚠️  {dir_path} - NOT FOUND")

        for doc_path in required_docs:
            full_path = self.project_path / doc_path
            if full_path.exists():
                print(f"  ✅ {doc_path}")
            else:
                self.warnings.append(f"Missing documentation: {doc_path}")
                print(f"  ⚠️  {doc_path} - NOT FOUND")

    def _validate_src_structure(self):
        """Validate five-layer architecture directory structure."""
        print("\n🏗️  Checking src/ structure...")

        required_layers = [
            "src/types",
            "src/repositories",
            "src/runtime",
            "src/services",
            "src/ui"
        ]

        for layer_path in required_layers:
            full_path = self.project_path / layer_path
            if full_path.exists():
                print(f"  ✅ {layer_path}")
            else:
                self.warnings.append(f"Missing layer: {layer_path}")
                print(f"  ⚠️  {layer_path} - NOT FOUND")

    def _validate_linter_scripts(self):
        """Validate custom linter scripts exist."""
        print("\n🔧 Checking linter scripts...")

        linter_scripts = [
            "scripts/lint/layer-check.py",
            "scripts/lint/naming-check.py",
            "scripts/lint/structure-check.py"
        ]

        for script_path in linter_scripts:
            full_path = self.project_path / script_path
            if full_path.exists():
                print(f"  ✅ {script_path}")
            else:
                self.warnings.append(f"Missing linter: {script_path}")
                print(f"  ⚠️  {script_path} - NOT FOUND")

    def _validate_features_json(self):
        """Validate features.json structure."""
        features_path = self.project_path / "features.json"

        if not features_path.exists():
            return

        try:
            with open(features_path) as f:
                data = json.load(f)

            # Check required fields
            required_fields = ["version", "project", "features", "completed_count", "total_count"]
            for field in required_fields:
                if field not in data:
                    self.errors.append(f"features.json missing field: {field}")

            # Validate features array
            if "features" in data:
                if not isinstance(data["features"], list):
                    self.errors.append("features.json: 'features' must be an array")
                else:
                    print(f"✅ Found {len(data['features'])} features")

                    # Check each feature
                    for i, feature in enumerate(data["features"]):
                        self._validate_feature(feature, i)

                    # Verify counts match
                    completed = sum(1 for f in data["features"] if f.get("passes", False))
                    if completed != data.get("completed_count", 0):
                        self.warnings.append(
                            f"completed_count ({data.get('completed_count')}) doesn't match "
                            f"actual completed features ({completed})"
                        )

        except json.JSONDecodeError as e:
            self.errors.append(f"features.json is not valid JSON: {e}")
        except Exception as e:
            self.errors.append(f"Error reading features.json: {e}")

    def _validate_feature(self, feature: dict, index: int):
        """Validate a single feature object."""
        prefix = f"features.json feature[{index}]"

        required_fields = ["id", "category", "priority", "description", "steps", "passes"]
        for field in required_fields:
            if field not in feature:
                self.errors.append(f"{prefix} missing field: {field}")

        # Validate priority
        if "priority" in feature and feature["priority"] not in ["high", "medium", "low"]:
            self.errors.append(f"{prefix} invalid priority: {feature['priority']}")

        # Validate steps
        if "steps" in feature:
            if not isinstance(feature["steps"], list):
                self.errors.append(f"{prefix} 'steps' must be an array")
            elif len(feature["steps"]) == 0:
                self.warnings.append(f"{prefix} has no test steps")

        # Validate passes is boolean
        if "passes" in feature and not isinstance(feature["passes"], bool):
            self.errors.append(f"{prefix} 'passes' must be a boolean")

    def _validate_progress_txt(self):
        """Validate claude-progress.txt structure."""
        progress_path = self.project_path / "claude-progress.txt"

        if not progress_path.exists():
            return

        try:
            with open(progress_path) as f:
                content = f.read()

            # Check for key sections
            required_sections = ["Session History", "Current State"]
            for section in required_sections:
                if section not in content:
                    self.warnings.append(f"claude-progress.txt missing section: {section}")

            print("✅ claude-progress.txt structure looks good")

        except Exception as e:
            self.errors.append(f"Error reading claude-progress.txt: {e}")

    def _validate_init_sh(self):
        """Validate init.sh exists and is executable."""
        init_path = self.project_path / "init.sh"

        if not init_path.exists():
            return

        # Check if executable
        import stat
        st = init_path.stat()
        is_executable = bool(st.st_mode & stat.S_IXUSR)

        if not is_executable:
            self.warnings.append("init.sh is not executable (run: chmod +x init.sh)")
        else:
            print("✅ init.sh is executable")

        # Check content
        with open(init_path) as f:
            content = f.read()

        if "#!/bin/bash" not in content and "#!/bin/sh" not in content:
            self.warnings.append("init.sh should have shebang (#!/bin/bash)")

        print("✅ init.sh validated")

    def _validate_git_setup(self):
        """Validate git repository setup."""
        git_path = self.project_path / ".git"

        if not git_path.exists():
            self.warnings.append("No git repository found (run: git init)")
            return

        # Check for at least one commit
        import subprocess
        try:
            result = subprocess.run(
                ["git", "log", "--oneline"],
                cwd=self.project_path,
                capture_output=True,
                text=True,
                check=True
            )
            commit_count = len(result.stdout.strip().split('\n'))
            print(f"✅ Git repository with {commit_count} commits")
        except subprocess.CalledProcessError:
            self.warnings.append("Git repository has no commits")

    def print_report(self):
        """Print validation report."""
        print("\n" + "=" * 50)
        print("VALIDATION REPORT")
        print("=" * 50)

        if self.errors:
            print(f"\n❌ {len(self.errors)} ERRORS:")
            for error in self.errors:
                print(f"  - {error}")

        if self.warnings:
            print(f"\n⚠️  {len(self.warnings)} WARNINGS:")
            for warning in self.warnings:
                print(f"  - {warning}")

        if not self.errors and not self.warnings:
            print("\n🎉 All validations passed!")
            return True
        elif not self.errors:
            print("\n✅ No critical errors, but address warnings for best results")
            return True
        else:
            print("\n❌ Validation failed. Please fix errors above.")
            return False


def main():
    parser = argparse.ArgumentParser(
        description="Validate a long-running agent harness project"
    )
    parser.add_argument(
        "--path",
        "-p",
        default=".",
        help="Path to project (default: current directory)"
    )

    args = parser.parse_args()

    validator = HarnessValidator(args.path)
    is_valid = validator.validate()
    success = validator.print_report()

    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
