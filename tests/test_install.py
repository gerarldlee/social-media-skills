import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "install-skills.py"
SKILLS = {
    "instagram-ads-manager", "instagram-organic-posting",
    "reddit-ads-manager", "reddit-organic-posting",
    "tiktok-ads-manager", "tiktok-organic-posting", "x-ads-manager", "x-organic-posting",
    "youtube-audit", "youtube-chapters", "youtube-comment", "youtube-edit", "youtube-package", "youtube-plan",
    "youtube-retention", "youtube-script", "youtube-seo", "youtube-shorts", "youtube-viral",
    "instagram-audit", "instagram-caption", "instagram-carousel", "instagram-comment",
    "instagram-dm", "instagram-human", "instagram-plan", "instagram-profile",
    "instagram-reel", "instagram-reply", "instagram-repurpose", "instagram-story", "instagram-viral",
}


class InstallationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name)
        self.codex = self.home / "custom-codex" / "skills"
        self.claude = self.home / ".claude" / "skills"
        self.env = {**os.environ, "HOME": str(self.home), "CODEX_HOME": str(self.codex.parent)}

    def install(self, *args):
        return subprocess.run([sys.executable, str(INSTALLER), *args], env=self.env, text=True, capture_output=True)

    def assert_skills_installed(self, destination):
        self.assertEqual({p.parent.name for p in destination.glob('*/SKILL.md')}, SKILLS)
        for name in SKILLS:
            self.assertEqual((destination / name / 'SKILL.md').read_bytes(), (ROOT / name / 'SKILL.md').read_bytes())

    def test_default_installs_both_and_is_idempotent(self):
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_skills_installed(self.codex)
        self.assert_skills_installed(self.claude)
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.count('Already installed:'), len(SKILLS) * 2)

    def test_target_installs_only_requested_assistant(self):
        for target, expected, other in (("codex", self.codex, self.claude), ("claude", self.claude, self.codex)):
            with self.subTest(target=target):
                result = self.install('--target', target)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assert_skills_installed(expected)
                self.assertFalse(other.exists())
                import shutil
                shutil.rmtree(expected.parent)

    def test_check_has_no_side_effects(self):
        result = self.install('--check')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.codex.exists())
        self.assertFalse(self.claude.exists())

    def test_conflict_prevents_all_installation(self):
        conflicting = self.claude / 'x-ads-manager' / 'SKILL.md'
        conflicting.parent.mkdir(parents=True)
        conflicting.write_text('Existing user skill')
        for args in (('--check',), ()):
            with self.subTest(args=args):
                result = self.install(*args)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('nothing overwritten', result.stderr)
                self.assertEqual(conflicting.read_text(), 'Existing user skill')
                self.assertFalse(self.codex.exists())


class PluginTests(unittest.TestCase):
    def test_manifest_exposes_all_skills(self):
        manifest = json.loads((ROOT / '.claude-plugin' / 'plugin.json').read_text())
        self.assertEqual({Path(path).name for path in manifest['skills']}, SKILLS)
        for path in manifest['skills']:
            self.assertTrue((ROOT / path / 'SKILL.md').is_file(), path)

    def test_x_examples_match_each_skill_scope(self):
        for name, actions in (("x-organic-posting", {"post.create", "reply.create"}),
                              ("x-ads-manager", {"ads.create", "ads.inspect", "ads.update", "ads.pause", "ads.resume", "ads.optimize"})):
            with self.subTest(skill=name):
                examples = json.loads((ROOT / name / 'assets/request-examples.json').read_text())
                self.assertEqual({example['action'] for example in examples}, actions)

    def test_youtube_skills_include_upstream_license(self):
        for name in sorted(s for s in SKILLS if s.startswith('youtube-')):
            with self.subTest(skill=name):
                self.assertIn('Copyright (c) 2026 Jake Schincariol', (ROOT / name / 'LICENSE').read_text())

    def test_instagram_imports_include_upstream_license(self):
        for name in sorted(s for s in SKILLS if s.startswith('instagram-') and s not in {'instagram-organic-posting', 'instagram-ads-manager'}):
            with self.subTest(skill=name):
                self.assertIn('Copyright (c) 2026 Jake Schincariol', (ROOT / name / 'LICENSE').read_text())

    def test_instagram_viral_tool_loads_renamed_reel_data(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / 'captured.tsv'
            source.write_text('account\tfollowers\tmedian\tviews\thook\n@a\t1000\t100\t1000\tWhy this matters\n')
            result = subprocess.run([sys.executable, str(ROOT / 'instagram-viral/swipe.py'), str(source)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('@a', result.stdout)

    def test_youtube_viral_tool_resolves_shared_data_when_installed(self):
        with tempfile.TemporaryDirectory() as home:
            env = {**os.environ, 'HOME': home, 'CODEX_HOME': str(Path(home) / 'codex')}
            install = subprocess.run([sys.executable, str(INSTALLER), '--target', 'codex'], env=env, capture_output=True, text=True)
            self.assertEqual(install.returncode, 0, install.stderr)
            input_file = Path(home) / 'videos.json'
            input_file.write_text(json.dumps([{'channel': 'A', 'title': 'Why this matters', 'views': n} for n in (10, 10, 10, 100)]))
            script = Path(home) / 'codex/skills/youtube-viral/swipe.py'
            result = subprocess.run([sys.executable, str(script), str(input_file), '--json'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(json.loads(result.stdout)['outliers']), 1)

    def test_youtube_tools_load_shared_transcript_parser(self):
        with tempfile.TemporaryDirectory() as temp:
            transcript = Path(temp) / 'video.srt'
            transcript.write_text('\n\n'.join(
                f'{i + 1}\n00:00:{i * 10:02d},000 --> 00:00:{i * 10 + 5:02d},000\nExample words {i}'
                for i in range(6)
            ) + '\n')
            retention = Path(temp) / 'retention.csv'
            retention.write_text('\n'.join(f'{i * 10},{100 - i * 5}' for i in range(10)))
            for script, args in (
                ('youtube-chapters/chapters.py', [str(transcript), '--json']),
                ('youtube-retention/retention.py', [str(retention), '--transcript', str(transcript), '--json']),
            ):
                with self.subTest(script=script):
                    result = subprocess.run([sys.executable, str(ROOT / script), *args], capture_output=True, text=True)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertIsInstance(json.loads(result.stdout), dict)


if __name__ == '__main__':
    unittest.main()
