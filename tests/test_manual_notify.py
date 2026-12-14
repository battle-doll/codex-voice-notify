import contextlib
import io
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manual import build, notify


class ManualTests(unittest.TestCase):
    def run_cli(self, args):
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
            code = notify.main(args)
        return code, json.loads(out.getvalue())

    def test_voice_discovery_formats(self):
        for kind, output, name in [
            ("mac", "Sample  en_US  # Hi", "Sample"),
            ("win", '[{"locale":"en-US","name":"Sample"}]', "Sample"),
            ("linux", " 5 en-us M English gmw/en-US", "gmw/en-US"),
        ]:
            with patch.object(notify, "invoke", return_value=output):
                found = notify.choices("en", kind, "speech")
                self.assertEqual([x["voice"] for x in found.values()], [name])
                self.assertEqual(notify.choices("ko", kind, "speech"), {})

    def test_all_languages_and_messages_are_opt_in(self):
        for lang in notify.MESSAGES:
            with patch.object(notify, "backend", return_value=("mac", "say")), patch.object(
                    notify, "installed", return_value=[(lang, "Sample")]), patch.object(notify, "play") as play:
                _, data = self.run_cli(["list", "--language", lang])
                self.assertFalse(data["played"])
                for event, phrase in data["events"].items():
                    args = ["--language", lang, "--voice", next(iter(data["voices"])), "--event", event]
                    self.assertEqual(self.run_cli(["preview"] + args)[1]["phrase"], phrase)
                    with self.assertRaises(SystemExit):
                        self.run_cli(["play"] + args)
                    with self.assertRaises(SystemExit):
                        self.run_cli(["preview", "--play-once"] + args)
                    play.assert_not_called()
                    self.assertTrue(self.run_cli(["play", "--play-once"] + args)[1]["played"])
                    play.assert_called_once_with("mac", "say", "Sample", phrase)
                    play.reset_mock()

    def test_unknown_voice_is_not_replaced(self):
        with patch.object(notify, "backend", return_value=("mac", "say")), patch.object(
                notify, "installed", return_value=[]), patch.object(notify, "play") as play:
            with self.assertRaises(SystemExit):
                self.run_cli(["play", "--play-once", "--language", "en", "--voice", "unknown", "--event", "done"])
            play.assert_not_called()

    def test_desktop_package(self):
        meta, files = build.package()
        self.assertEqual(set(files), {"plugin.json", ".codex-plugin/plugin.json", "LICENSE",
            "assets/logo.png", "assets/composer-icon.png", "skills/voice-notify/SKILL.md",
            "skills/voice-notify/scripts/notify.py"})
        for key in ("plugin.json", ".codex-plugin/plugin.json"):
            doc = json.loads(files[key])
            extra = doc["extensions"]["com.openai"]
            display = doc.get("interface", extra.get("interface"))
            self.assertEqual(display["developerName"], "battle-doll")
            self.assertEqual(display["category"], "Productivity")
            self.assertTrue(doc.get("requires_local_executor", extra.get("requires_local_executor")))
            self.assertEqual(extra["publication"]["countries"], [])
            self.assertFalse(extra["review"]["commerce"])
            self.assertEqual(len(extra["publication"]["translations"]), 4)
            for field in ("hooks", "apps", "mcpServers"):
                self.assertNotIn(field, doc)
                self.assertNotIn(field, extra)
            for subtitle in [display["shortDescription"]] + [t["subtitle"] for t in extra["publication"]["translations"].values()]:
                self.assertLessEqual(len(subtitle), 30)
