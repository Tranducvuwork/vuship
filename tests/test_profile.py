"""Chạy: python3 -m unittest discover -s tests -v   (chỉ thư viện chuẩn)"""
import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

AP = Path(__file__).resolve().parents[1] / "engine" / "ap.py"


def run(args, cwd, home, extra_env=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("AP_", "WP_", "FB_", "YT_", "VUSHIP_"))}
    env["HOME"] = str(home)
    env.update(extra_env or {})
    return subprocess.run([sys.executable, str(AP), *args], cwd=cwd, env=env, capture_output=True, text=True)


class ProfileTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.proj = self.root / "proj"
        (self.proj / "sub" / "deep").mkdir(parents=True)

    def tearDown(self):
        self.tmp.cleanup()

    def write_profile(self, **kw):
        prof = {"name": "demo", "site_url": "https://demo.test", "langs": ["vi", "en"], "channels": ["web", "fb"],
                "post_type": "post", "timezone": "+07:00"}
        prof.update(kw)
        (self.proj / "vuship.json").write_text(json.dumps(prof), encoding="utf-8")

    def test_profile_found_from_subfolder(self):
        self.write_profile()
        r = run(["profile"], self.proj / "sub" / "deep", self.home)
        self.assertEqual(r.returncode, 0, r.stderr)
        out = json.loads(r.stdout)
        self.assertEqual(out["profile"]["name"], "demo")
        self.assertEqual(out["env_file"], str(self.home / ".config" / "vuship" / "demo.env"))

    def test_no_profile_still_runs(self):
        r = run(["profile"], self.proj, self.home)
        self.assertEqual(r.returncode, 0, r.stderr)
        out = json.loads(r.stdout)
        self.assertIsNone(out["profile_file"])
        self.assertIn("goi_y", out)

    def test_legacy_env_used_when_project_env_missing(self):
        self.write_profile()
        legacy = self.home / ".config" / "content-autopilot"
        legacy.mkdir(parents=True)
        (legacy / ".env").write_text("WP_URL=https://legacy.test\n")
        out = json.loads(run(["profile"], self.proj, self.home).stdout)
        self.assertEqual(out["env_file"], str(legacy / ".env"))

    def test_init_creates_profile_and_private_env(self):
        r = run(["init", "--name", "shop-abc", "--site-url", "https://abc.test", "--langs", "vi"], self.proj, self.home)
        self.assertEqual(r.returncode, 0, r.stderr)
        prof = json.loads((self.proj / "vuship.json").read_text())
        self.assertEqual(prof["name"], "shop-abc")
        self.assertEqual(prof["langs"], ["vi"])
        envf = self.home / ".config" / "vuship" / "shop-abc.env"
        self.assertTrue(envf.exists())
        self.assertEqual(stat.S_IMODE(envf.stat().st_mode), 0o600)
        self.assertIn("WP_URL=https://abc.test", envf.read_text())
        r2 = run(["init", "--name", "shop-abc"], self.proj, self.home)
        self.assertNotEqual(r2.returncode, 0)

    def test_pack_init_uses_profile_defaults(self):
        self.write_profile(langs=["vi", "en"], post_type="post", channels=["web", "fb"])
        r = run(["pack", "init", "Chủ đề thử"], self.proj, self.home)
        self.assertEqual(r.returncode, 0, r.stderr)
        pkg = json.loads((Path(r.stdout.strip()) / "package.json").read_text())
        self.assertEqual(pkg["langs"], ["vi", "en"])
        self.assertEqual(pkg["web"]["post_type"], "post")
        self.assertNotIn("yt", pkg)
        self.assertTrue(r.stdout.strip().startswith(str(self.proj.resolve())))

    def test_doctor_without_config(self):
        self.write_profile()
        r = run(["doctor"], self.proj, self.home)
        self.assertEqual(r.returncode, 0, r.stderr)
        out = json.loads(r.stdout)
        self.assertIn("loi", out["wp"])

    def test_project_banned_words(self):
        self.write_profile(channels=["fb"], langs=["vi"])
        (self.proj / "vuship-banned-words.txt").write_text("cam-ket-100\n")
        r = run(["pack", "init", "Bài fb"], self.proj, self.home)
        d = Path(r.stdout.strip())
        (d / "fb" / "vi.txt").write_text("Sản phẩm cam-ket-100 tốt")
        pkg = json.loads((d / "package.json").read_text())
        pkg["fb"]["posts"] = [{"lang": "vi", "message_file": "fb/vi.txt"}]
        (d / "package.json").write_text(json.dumps(pkg))
        out = json.loads(run(["pack", "check", str(d)], self.proj, self.home).stdout)
        self.assertTrue(any("cam-ket-100" in e for e in out["loi"]), out)


if __name__ == "__main__":
    unittest.main()
