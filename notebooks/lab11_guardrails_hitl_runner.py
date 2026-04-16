"""
Run the Lab 11 notebook cell-by-cell from a normal Python file.

Usage:
    python notebooks/lab11_guardrails_hitl_runner.py
"""
from __future__ import annotations

import ast
import asyncio
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK_PATH = ROOT / "notebooks" / "lab11_guardrails_hitl.ipynb"


def run_shell(command: str) -> int:
    """Run notebook-style shell commands such as !pip install."""
    print(f"$ {command}")
    completed = subprocess.run(command, shell=True, cwd=ROOT)
    return completed.returncode


def convert_notebook_syntax(source: str) -> str:
    """Convert a small subset of notebook syntax into valid Python."""
    converted_lines = []
    for line in source.splitlines():
        stripped = line.lstrip()
        indent = line[: len(line) - len(stripped)]
        if stripped.startswith("!"):
            command = stripped[1:].strip().replace("\\", "\\\\").replace('"', '\\"')
            converted_lines.append(f'{indent}run_shell("{command}")')
            continue
        if stripped.startswith("%"):
            converted_lines.append(f'{indent}print("Skipping IPython magic: {stripped}")')
            continue
        converted_lines.append(line)
    return "\n".join(converted_lines) + "\n"


async def execute_cell(source: str, namespace: dict):
    """Execute one converted cell, including top-level await if present."""
    code = compile(
        source,
        filename=str(NOTEBOOK_PATH),
        mode="exec",
        flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT,
    )
    result = eval(code, namespace)
    if result is not None and hasattr(result, "__await__"):
        await result


async def main():
    """Read the notebook JSON and run each code cell in order."""
    namespace = {
        "__name__": "__main__",
        "__file__": str(NOTEBOOK_PATH),
        "run_shell": run_shell,
    }

    if str(ROOT / "src") not in sys.path:
        sys.path.insert(0, str(ROOT / "src"))

    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    code_cells = [
        (index, "".join(cell.get("source", [])))
        for index, cell in enumerate(notebook.get("cells", []))
        if cell.get("cell_type") == "code"
    ]

    print(f"Running {len(code_cells)} code cells from {NOTEBOOK_PATH.name}")
    print("=" * 70)

    for index, raw_source in code_cells:
        source = convert_notebook_syntax(raw_source)
        if not source.strip():
            continue

        print(f"\n[Cell {index}]")
        print("-" * 70)
        try:
            await execute_cell(source, namespace)
        except Exception as exc:
            print(f"Cell {index} failed: {exc}")
            raise

    print("\nNotebook execution complete.")


if __name__ == "__main__":
    asyncio.run(main())
