import tempfile
import unittest
from pathlib import Path
from container_inspector.procfs import process_status, cgroup_memory_limit, namespace_links

class ProcfsTests(unittest.TestCase):
    def test_process_status(self):
        with tempfile.TemporaryDirectory() as root:
            p = Path(root) / "42"
            p.mkdir()
            (p / "status").write_text("Name:\tdemo\nState:\tS (sleeping)\nVmRSS:\t12 kB\nThreads:\t2\n")
            self.assertEqual(process_status(42, root)["threads"], "2")

    def test_memory_limit(self):
        with tempfile.TemporaryDirectory() as root:
            (Path(root) / "memory.max").write_text("1048576")
            self.assertEqual(cgroup_memory_limit(root), 1048576)

    def test_unlimited_memory(self):
        with tempfile.TemporaryDirectory() as root:
            (Path(root) / "memory.max").write_text("max")
            self.assertIsNone(cgroup_memory_limit(root))

if __name__ == "__main__":
    unittest.main()
