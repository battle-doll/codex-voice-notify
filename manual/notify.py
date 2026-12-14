"""Offline, one-shot playback of a user-selected fixed notification."""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

MESSAGES = {
    "en": ("Task complete.", "Please review.", "Your attention is needed."),
    "ko": ("작업이 완료되었습니다.", "검토해 주세요.", "확인이 필요합니다."),
    "ja": ("作業が完了しました。", "内容をご確認ください。", "対応が必要です。"),
    "zh-CN": ("任务已完成。", "请检查内容。", "需要您处理。"),
    "ru": ("Задача выполнена.", "Проверьте результат.", "Требуется ваше внимание."),
}
EVENTS = ("done", "review", "attention")
PS = """
$ErrorActionPreference='Stop'
[Console]::OutputEncoding=[System.Text.UTF8Encoding]::new($false)
Add-Type -AssemblyName System.Speech
$s=[System.Speech.Synthesis.SpeechSynthesizer]::new()
$voices=@($s.GetInstalledVoices() | Where-Object Enabled | ForEach-Object {
    [PSCustomObject]@{name=$_.VoiceInfo.Name; locale=$_.VoiceInfo.Culture.Name}
})
"""
PS_LIST = PS + 'ConvertTo-Json -Compress -InputObject $voices'
PS_PLAY = PS + """
$v=[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('VOICE64'))
$msg=[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('MESSAGE64'))
if ($v -notin $voices.name) { throw 'Voice unavailable' }
$s.SelectVoice($v)
$s.Speak($msg)
$s.Dispose()
"""


def backend():
    if sys.platform == "darwin":
        return "mac", "/usr/bin/say"
    if sys.platform == "win32":
        root = Path(os.environ["SystemRoot"])
        if root.is_absolute():
            return "win", str(root / "System32/WindowsPowerShell/v1.0/powershell.exe")
    if sys.platform.startswith("linux"):
        for path in ("/usr/bin/espeak-ng", "/usr/bin/espeak"):
            if Path(path).is_file():
                return "linux", path
    raise RuntimeError("No supported local speech engine")


def ps_args(exe, script):
    return [exe, "-NoProfile", "-NonInteractive", "-EncodedCommand",
            base64.b64encode(script.encode("utf-16le")).decode("ascii")]


def invoke(command):
    return subprocess.run(command, check=True, timeout=15, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout.decode("utf-8-sig")


def installed(kind, exe):
    if kind == "win":
        rows = json.loads(invoke(ps_args(exe, PS_LIST)))
        return [(item["locale"], item["name"]) for item in rows]
    if kind == "mac":
        lines = invoke([exe, "-v", "?"]).splitlines()
        matches = [re.fullmatch(r"(.+?)\s+([a-z]{2,3}[_-][A-Za-z]{2,4})\s+#.*", line) for line in lines]
        return [(m[2], m[1].strip()) for m in matches if m]
    rows = [line.split() for line in invoke([exe, "--voices"]).splitlines()]
    return [(row[1], row[4]) for row in rows if len(row) >= 5 and row[0].isdigit()
            and re.fullmatch(r"[a-zA-Z0-9_+-]+(?:/[a-zA-Z0-9_+-]+)*", row[4])]


def choices(lang, kind, exe):
    voices = {}
    for locale, name in installed(kind, exe):
        code = locale.lower().replace("_", "-")
        if lang == "zh-CN":
            if code not in ("cmn", "zh", "zh-cn", "zh-hans", "cmn-cn"):
                continue
        elif code.split("-")[0] != lang:
            continue
        if not name or name.startswith("-") or not name.isprintable() or len(name) > 128:
            continue
        key = hashlib.sha256(json.dumps([kind, locale, name]).encode()).hexdigest()[:16]
        voices[key] = {"locale": locale, "voice": name}
    return voices


def play(kind, exe, name, phrase):
    if kind == "win":
        def b64(text):
            return base64.b64encode(text.encode("utf-8")).decode("ascii")
        command = ps_args(exe, PS_PLAY.replace("VOICE64", b64(name)).replace("MESSAGE64", b64(phrase)))
    else:
        command = [exe, "-v", name, phrase]
    invoke(command)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["list", "preview", "play"])
    p.add_argument("--language", choices=MESSAGES, required=True)
    p.add_argument("--voice")
    p.add_argument("--event", choices=EVENTS)
    p.add_argument("--play-once", action="store_true")
    a = p.parse_args(argv)
    if a.action == "list" and (a.event or a.voice or a.play_once):
        p.error("List only requires a language")
    if a.action != "list" and not (a.voice and a.event):
        p.error("Select a voice and an event")
    if (a.action == "play") != a.play_once:
        p.error("Explicit one-time playback is required for play only")
    try:
        kind, exe = backend()
        voices = choices(a.language, kind, exe)
        result = {"language": a.language, "played": False}
        if a.action == "list":
            result.update(voices=voices, events=dict(zip(EVENTS, MESSAGES[a.language])))
        else:
            if a.voice not in voices:
                p.error("Voice unavailable for this language. List voices again.")
            phrase = MESSAGES[a.language][EVENTS.index(a.event)]
            result.update(phrase=phrase, **voices[a.voice])
            if a.action == "play":
                play(kind, exe, result["voice"], phrase)
                result["played"] = True
        print(json.dumps(result))
        return 0
    except (OSError, RuntimeError, subprocess.SubprocessError, ValueError, KeyError, TypeError):
        print(json.dumps({"error": "local_speech_unavailable", "played": False}))
        return 1


if __name__ == "__main__":
    sys.exit(main())
