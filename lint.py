#!/usr/bin/env python3
"""
Linting tool for layered architecture enforcement.

Checks:
1. Every source file lives inside a layer directory
2. Imports respect the forward dependency direction
3. No file exceeds 300 lines
"""

import ast
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

# Define valid import dependencies per layer
LAYER_DEPENDENCIES: Dict[str, Set[str]] = {
    "types": {"types"},
    "config": {"types", "config"},
    "repo": {"types", "config", "repo"},
    "service": {"types", "config", "repo", "providers", "service"},
    "providers": {"types", "config", "utils", "providers"},
    "utils": {"utils"},
    "runtime": {"types", "config", "repo", "service", "providers", "runtime"},
    "ui": {"types", "config", "service", "runtime", "providers", "ui"},
}

VALID_LAYERS = set(LAYER_DEPENDENCIES.keys())
MAX_LINES = 300


def get_layer(file_path: Path) -> str:
    """Extract the layer name from a file path."""
    src_root = Path("src")
    try:
        rel_path = file_path.relative_to(src_root)
        parts = rel_path.parts
        if parts:
            return parts[0]
    except ValueError:
        pass
    return ""


def get_imports(file_path: Path) -> List[str]:
    """Extract all imports from a Python file."""
    imports = []
    try:
        with open(file_path, "r") as f:
            tree = ast.parse(f.read(), filename=str(file_path))
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module.split(".")[0])
    except SyntaxError:
        pass
    return imports


def check_line_count(file_path: Path) -> List[Tuple[int, str]]:
    """Check if file exceeds line limit."""
    errors = []
    try:
        with open(file_path, "r") as f:
            lines = f.readlines()
        
        if len(lines) > MAX_LINES:
            errors.append((len(lines), f"File has {len(lines)} lines, max is {MAX_LINES}"))
    except Exception:
        pass
    return errors


def check_imports(file_path: Path) -> List[Tuple[int, str]]:
    """Check if imports respect layer dependencies."""
    errors = []
    layer = get_layer(file_path)
    
    if not layer or layer not in VALID_LAYERS:
        return errors
    
    allowed = LAYER_DEPENDENCIES[layer]
    imports = get_imports(file_path)
    
    for imp in imports:
        # Check if import is from a valid layer
        found = False
        for valid_layer in VALID_LAYERS:
            if imp == valid_layer or imp.startswith(valid_layer + "."):
                found = True
                break
        
        if not found:
            # Could be an external import (sys, os, etc.) - skip those
            continue
        
        # Check if the import layer is allowed
        import_layer = imp.split(".")[0]
        if import_layer not in allowed:
            errors.append((1, f"Import '{imp}' from layer '{import_layer}' is not allowed from layer '{layer}'"))
    
    return errors


def lint_file(file_path: Path) -> List[Tuple[int, str, str]]:
    """Lint a single file and return errors."""
    errors = []
    
    # Check line count
    line_errors = check_line_count(file_path)
    for line_no, msg in line_errors:
        errors.append((file_path, line_no, msg))
    
    # Check imports
    import_errors = check_imports(file_path)
    for line_no, msg in import_errors:
        errors.append((file_path, line_no, msg))
    
    return errors


def find_python_files(root: Path) -> List[Path]:
    """Find all Python files under root, excluding tests and __pycache__."""
    python_files = []
    
    for path in root.rglob("*.py"):
        # Skip __pycache__ directories
        if "__pycache__" in path.parts:
            continue
        # Skip test files
        if "test" in path.name.lower():
            continue
        # Skip lint.py itself
        if path.name == "lint.py":
            continue
        python_files.append(path)
    
    return python_files


def main() -> int:
    """Run linting and return exit code."""
    src_root = Path("src")
    if not src_root.exists():
        print("Error: src/ directory not found")
        return 1
    
    all_errors: List[Tuple[Path, int, str]] = []
    
    # Check all Python files in src/
    python_files = find_python_files(src_root)
    for file_path in python_files:
        errors = lint_file(file_path)
        all_errors.extend(errors)
    
    # Also check for files not in layer directories
    for path in src_root.rglob("*"):
        if path.is_file() and path.suffix == ".py" and path.name != "lint.py":
            layer = get_layer(path)
            if layer not in VALID_LAYERS:
                all_errors.append((path, 1, f"File is not inside a valid layer directory"))
    
    if all_errors:
        print("Linting errors found:")
        for file_path, line_no, msg in sorted(all_errors, key=lambda x: (str(x[0]), x[1])):
            print(f"{file_path}:{line_no}: {msg}")
        return 1
    
    print("All checks passed!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
