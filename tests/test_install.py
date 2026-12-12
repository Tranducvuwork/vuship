import os
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ["vuship", "vuship-web", "vuship-design", "vuship-upload", "vuship-fanpage", "vuship-youtube", "vuship-security"]


def sh(script, home, **extra):
    env = dict(os.environ, HOME=str(home), **extra)
    return subprocess.run(["bash", str(ROOT / script)], env=env, capture_output=True, text=True)


class InstallTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_install_twice_links_skills(self):
        for _ in range(2):
            r = sh("install.sh", self.home)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual((self.home / ".vuship").resolve(), ROOT)
        for name in SKILLS:
            link = self.home / ".claude" / "skills" / name
            self.assertTrue(link.is_symlink(), name)
            self.assertTrue((link / "SKILL.md").exists(), name)
        self.assertEqual(oct((self.home / ".config" / "vuship").stat().st_mode & 0o777), "0o700")

    def test_install_keeps_existing_vubuild_link(self):
        own = self.home / "my-vu-flow"
        own.mkdir()
        skills = self.home / ".claude" / "skills"
        skills.mkdir(parents=True)
        (skills / "vu-flow").symlink_to(own)
        r = sh("install.sh", self.home)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual((skills / "vu-flow").resolve(), own.resolve())

    def test_install_refuses_real_vuship_dir(self):
        (self.home / ".vuship").mkdir()
        r = sh("install.sh", self.home)
        self.assertNotEqual(r.returncode, 0)

    def test_pack_has_vubuild_and_no_secrets(self):
        out = self.home / "dist"
        r = sh("pack.sh", self.home, VUSHIP_DIST=str(out))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        zips = list(out.glob("vuship-*.zip"))
        self.assertEqual(len(zips), 1)
        names = zipfile.ZipFile(zips[0]).namelist()
        self.assertIn("vuship/install.sh", names)
        self.assertIn("vuship/0-bat-dau/vuship/SKILL.md", names)
        self.assertTrue(any(n.startswith("vuship/vubuild/skills/vu-flow/") for n in names))
        self.assertFalse(any(n.endswith(".env") or "token.json" in n or "/.git/" in n for n in names))


if __name__ == "__main__":
    unittest.main()
