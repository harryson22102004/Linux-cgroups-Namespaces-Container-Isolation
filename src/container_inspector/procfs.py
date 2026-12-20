"""Read-only Linux process and cgroup inspection helpers."""
from pathlib import Path

def read_text(path):
    try:
        return Path(path).read_text().strip()
    except (OSError, PermissionError):
        return None

def process_status(pid, proc_root="/proc"):
    status = read_text(Path(proc_root) / str(pid) / "status")
    if status is None:
        raise ProcessLookupError(f"cannot read process {pid}")
    fields = {}
    for line in status.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key] = value.strip()
    return {"name": fields.get("Name"), "state": fields.get("State"),
            "vm_rss": fields.get("VmRSS"), "threads": fields.get("Threads")}

def cgroup_memory_limit(cgroup_root="/sys/fs/cgroup"):
    raw = read_text(Path(cgroup_root) / "memory.max")
    if raw is None:
        return None
    return None if raw == "max" else int(raw)

def namespace_links(pid, proc_root="/proc"):
    base = Path(proc_root) / str(pid) / "ns"
    if not base.exists():
        raise ProcessLookupError(f"namespace entries unavailable for process {pid}")
    return {p.name: str(p.resolve()) for p in base.iterdir()}

def summarise(pid="self", proc_root="/proc", cgroup_root="/sys/fs/cgroup"):
    return {"process": process_status(pid, proc_root),
            "memory_limit_bytes": cgroup_memory_limit(cgroup_root),
            "namespaces": namespace_links(pid, proc_root)}
