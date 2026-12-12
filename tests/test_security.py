import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

AP = Path(__file__).resolve().parents[1] / "engine" / "ap.py"
# Giá trị giả dựng lúc chạy để chính file test không bị bộ quét bắt.
FAKE_FB = "EA" + "A" + "B" * 40
FAKE_GH = "gh" + "p_" + "a1" * 20


def ap(args, cwd, home):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("AP_", "WP_", "FB_", "YT_", "VUSHIP_"))}
    env["HOME"] = str(home)
    return subprocess.run([sys.executable, str(AP), *args], cwd=cwd, env=env, capture_output=True, text=True)


def git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True)


class SecurityTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name) / "home"
        self.home.mkdir()
        self.proj = Path(self.tmp.name) / "proj"
        self.proj.mkdir()
        git(self.proj, "init", "-q")
        git(self.proj, "config", "user.email", "t@example.com")
        git(self.proj, "config", "user.name", "t")

    def tearDown(self):
        self.tmp.cleanup()

    def scan(self, *extra):
        r = ap(["security", "scan", *extra], self.proj, self.home)
        return r.returncode, json.loads(r.stdout)

    def test_clean_project_passes(self):
        (self.proj / "a.py").write_text("token = os.getenv('FB_PAGE_ACCESS_TOKEN')\n")
        code, out = self.scan()
        self.assertEqual(code, 0, out)
        self.assertEqual(out["phat_hien"], [])

    def test_finds_token_and_masks_it(self):
        (self.proj / "post.py").write_text(f"TOKEN = '{FAKE_FB}'\n")
        code, out = self.scan()
        self.assertEqual(code, 1)
        hit = out["phat_hien"][0]
        self.assertEqual((hit["file"], hit["line"], hit["loai"]), ("post.py", 1, "facebook_token"))
        self.assertNotIn(FAKE_FB, json.dumps(out))

    def test_secret_filenames_flagged_but_example_allowed(self):
        (self.proj / ".env").write_text("X=1\n")
        (self.proj / ".env.example").write_text("FB_PAGE_ACCESS_TOKEN=\n")
        code, out = self.scan()
        self.assertEqual(code, 1)
        self.assertEqual([h["file"] for h in out["phat_hien"]], [".env"])

    def test_allow_marker_skips_line(self):
        (self.proj / "doc.md").write_text(f"vi du {FAKE_GH}  <!-- vuship:allow-secret -->\n")
        self.assertEqual(self.scan()[0], 0)

    def test_hook_blocks_commit_with_secret(self):
        r = ap(["security", "hook"], self.proj, self.home)
        self.assertEqual(r.returncode, 0, r.stderr)
        hook = self.proj / ".git" / "hooks" / "pre-commit"
        self.assertTrue(os.access(hook, os.X_OK))
        (self.proj / "leak.txt").write_text(FAKE_GH + "\n")
        git(self.proj, "add", "leak.txt")
        env = dict(os.environ, HOME=str(self.home), VUSHIP_AP=str(AP))
        c = subprocess.run(["git", "commit", "-qm", "x"], cwd=self.proj, env=env, capture_output=True, text=True)
        self.assertNotEqual(c.returncode, 0)
        self.assertNotIn(FAKE_GH, c.stdout + c.stderr)

    def test_hook_refuses_to_overwrite_foreign_hook(self):
        hook = self.proj / ".git" / "hooks" / "pre-commit"
        hook.write_text("#!/bin/sh\necho mine\n")
        r = ap(["security", "hook"], self.proj, self.home)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("mine", hook.read_text())

    def test_history_scan_finds_old_secret(self):
        (self.proj / "old.txt").write_text(FAKE_FB + "\n")
        git(self.proj, "add", ".")
        git(self.proj, "commit", "-qm", "a")
        (self.proj / "old.txt").write_text("sach\n")
        git(self.proj, "commit", "-qam", "b")
        self.assertEqual(self.scan()[0], 0)
        code, out = self.scan("--history")
        self.assertEqual(code, 1)
        self.assertEqual(out["phat_hien"][0]["file"], "old.txt")

    def test_check_fixes_env_permission_and_gitignore(self):
        ap(["init", "--name", "sec-demo", "--site-url", "https://x.test"], self.proj, self.home)
        envf = self.home / ".config" / "vuship" / "sec-demo.env"
        os.chmod(envf, 0o644)
        r = ap(["security", "check", "--fix"], self.proj, self.home)
        out = json.loads(r.stdout)
        self.assertEqual(stat.S_IMODE(envf.stat().st_mode), 0o600)
        gi = (self.proj / ".gitignore").read_text()
        for pat in (".env", "token.json", "client_secret*.json"):
            self.assertIn(pat, gi)
        self.assertTrue(out["hook"])

    def test_doctor_warns_on_open_env_permission(self):
        ap(["init", "--name", "perm-demo"], self.proj, self.home)
        os.chmod(self.home / ".config" / "vuship" / "perm-demo.env", 0o644)
        out = json.loads(ap(["doctor"], self.proj, self.home).stdout)
        self.assertTrue(any("600" in w for w in out.get("bao_mat", [])), out)


if __name__ == "__main__":
    unittest.main()
