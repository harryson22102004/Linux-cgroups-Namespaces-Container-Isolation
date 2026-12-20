# Linux cgroups & Namespaces Container Isolation

Read-only Python utilities for inspecting Linux process metadata, cgroup memory limits and namespace links.

## What is implemented
- Reads selected process fields from `/proc/<pid>/status`.
- Reads the cgroup v2 `memory.max` value and handles the unlimited value `max`.
- Lists namespace symlink targets under `/proc/<pid>/ns`.
- Uses temporary fixture files in unit tests, so tests do not require privileged access.

## Run (Linux)
```bash
PYTHONPATH=src python -m container_inspector.cli --pid self
```

## Tests
```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

Python 3.10+, standard library only. The tool is read-only: it does not create namespaces, change cgroup limits, or modify kernel state.
