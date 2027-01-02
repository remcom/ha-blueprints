#!/usr/bin/env python3
"""Check the blueprints in this repository. Needs PyYAML."""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
URL = "https://github.com/remcom/ha-blueprints/blob/main/"


class Input(str):
    """Name of an input referenced with !input."""


class Loader(yaml.SafeLoader):
    """YAML loader that knows !input."""


Loader.add_constructor("!input", lambda loader, node: Input(loader.construct_scalar(node)))


def declared(inputs):
    """Return the input names, including those inside sections."""
    names = []
    for key, value in (inputs or {}).items():
        if value and "input" in value:
            names += declared(value["input"])
        else:
            names.append(key)
    return names


def visible_fields(inputs):
    """Return the inputs that visible conditions look at, including those of sections."""
    fields = set()
    for value in (inputs or {}).values():
        if not value:
            continue
        visible = value.get("visible")
        conditions = visible if isinstance(visible, list) else [visible]
        fields |= {c["field"] for c in conditions if isinstance(c, dict)}
        fields |= visible_fields(value.get("input"))
    return fields


def referenced(node):
    """Return the names of all inputs used in the blueprint body."""
    if isinstance(node, Input):
        return {str(node)}
    if isinstance(node, dict):
        node = list(node.values())
    if isinstance(node, list):
        return set().union(*map(referenced, node))
    return set()


def check(path, readme):
    """Return the problems found in one blueprint."""
    rel = path.relative_to(ROOT).as_posix()
    try:
        data = yaml.load(path.read_text(encoding="utf-8"), Loader)
    except yaml.YAMLError as err:
        return [f"invalid YAML: {err}"]
    if not isinstance(data, dict) or not isinstance(data.get("blueprint"), dict):
        return ["no blueprint: section"]

    meta = data["blueprint"]
    problems = [f"blueprint.{key} is missing" for key in ("name", "description") if not meta.get(key)]
    if meta.get("domain") != path.parent.name:
        problems.append(f"domain is {meta.get('domain')}, but the folder is {path.parent.name}")
    if meta.get("source_url") != URL + rel:
        problems.append(f"source_url must be {URL + rel}")
    if not re.fullmatch(r"\d{4}\.\d{1,2}\.\d+", str(meta.get("homeassistant", {}).get("min_version"))):
        problems.append("homeassistant.min_version is missing or not like 2024.10.0")

    names = declared(meta.get("input"))
    problems += [f"input {n} is declared twice" for n in sorted({n for n in names if names.count(n) > 1})]
    used = referenced({k: v for k, v in data.items() if k != "blueprint"})
    problems += [f"input {n} is used but not declared" for n in sorted(used - set(names))]
    problems += [f"input {n} is declared but not used" for n in sorted(set(names) - used)]
    unknown = visible_fields(meta.get("input")) - set(names)
    problems += [f"visible looks at input {n}, which is not declared" for n in sorted(unknown)]
    if f"({rel})" not in readme:
        problems.append("not linked in README.md")
    return problems


def main():
    """Check every blueprint and return the exit code."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    paths = sorted((ROOT / "blueprints").rglob("*.yaml"))
    failed = not paths
    for path in paths:
        problems = check(path, readme)
        failed |= bool(problems)
        print(f"{'FAIL' if problems else 'ok  '} {path.relative_to(ROOT)}")
        for problem in problems:
            print(f"     {problem}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
