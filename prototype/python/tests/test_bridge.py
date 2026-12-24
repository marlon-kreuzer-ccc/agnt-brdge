import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import bridge


class BridgePrototypeTests(unittest.TestCase):
    def test_allowed_cwd_accepts_child_of_approved_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "projects"
            child = root / "demo"
            child.mkdir(parents=True)
            self.assertEqual(bridge.allowed_cwd(child, [str(root)]), child.resolve())

    def test_allowed_cwd_rejects_outside_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "projects"
            outside = Path(tmp) / "elsewhere"
            root.mkdir()
            outside.mkdir()
            self.assertIsNone(bridge.allowed_cwd(outside, [str(root)]))

    def test_render_template_replaces_params(self):
        self.assertEqual(
            bridge.render_template(["agent", "--prompt", "{prompt}"], {"prompt": "hello"}),
            ["agent", "--prompt", "hello"],
        )

    def test_render_template_rejects_missing_param(self):
        with self.assertRaises(ValueError):
            bridge.render_template(["agent", "{prompt}"], {})

    def test_validate_config_rejects_short_token(self):
        with self.assertRaises(ValueError):
            bridge.validate_config(
                {
                    "token": "short",
                    "allowed_roots": ["/tmp/projects"],
                    "agents": {"echo-test": {"run": ["echo", "hi"]}},
                }
            )


if __name__ == "__main__":
    unittest.main()
