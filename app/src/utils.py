import re


def remove_import_lines(code: str) -> str:
    """Remove import lines due to save_exec in PandasQueryEngine"""

    cleaned_lines = []
    for line in code.splitlines():
        stripped = line.strip()
        if stripped.startswith("import ") or stripped.startswith("from "):
            continue
        cleaned_lines.append(line)
    return "\n".join(cleaned_lines).strip()


def remove_python_after_backticks(text: str) -> str:
    """Remove python at the beginning of code blocks"""
    return re.sub(r"^```python", "```", text, flags=re.IGNORECASE | re.MULTILINE)
