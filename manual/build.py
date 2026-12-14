"""Build just the user-invoked desktop skill from an explicit list of files."""
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
LOCALES = {
    "ko-KR": ("선택한 음성으로 한 번 알림", "기기에 설치된 음성과 알림 문구를 선택하세요. 글로 먼저 확인한 뒤 요청할 때만 한 번 재생합니다. 자동 재생이나 백그라운드 감시는 없습니다."),
    "ja-JP": ("選んだ音声で一度だけ通知", "端末の音声と定型文を選び、テキストで確認できます。依頼時に一度だけ再生し、自動通知やバックグラウンド監視は行いません。"),
    "zh-CN": ("选择语音并播放一次", "选择设备上已安装的语音和固定提示语。先预览文字，仅在明确请求后播放一次。不自动播放，也不在后台监听。"),
    "ru-RU": ("Разовое голосовое уведомление", "Выберите установленный голос и готовую фразу. Проверьте текст и запросите однократное воспроизведение. Фонового наблюдения и автозапуска нет."),
}


def encode(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()


def package():
    data = json.loads((ROOT / ".codex-plugin/plugin.json").read_bytes())
    metadata = {k: data[k] for k in ("name", "version", "author", "license", "repository", "homepage")}
    metadata["description"] = "Choose a local voice, preview a notification and request one playback."
    interface = {key: data["interface"][key] for key in (
        "displayName", "developerName", "category", "logo", "composerIcon", "brandColor",
        "websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL")}
    prompts = ["Which Korean voices are installed on this device?",
               "Show the three English notification phrases without playing anything.",
               "Help me pick a Japanese voice for one review reminder. Ask me before playback."]
    interface.update(category="Productivity", shortDescription="Play a voice alert on request",
                     longDescription="Choose an installed voice and one of three short notifications. Check the exact wording in text, then request one playback. No background monitoring or automatic playback. Requires Python 3.9+ and a supported local speech engine on Windows, macOS or Linux. Voice availability depends on your device.",
                     defaultPrompt=prompts, capabilities=["Local audio on request"])
    extra = {"review": {"prompts": prompts, "commerce": False},
             "publication": {"countries": [], "release_notes": "Choose a voice, preview text and play only on request.",
                             "translations": {key: {"subtitle": title, "description": desc}
                                              for key, (title, desc) in LOCALES.items()}}}
    portable = {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", **metadata,
                "extensions": {"com.openai": {**extra, "interface": interface, "requires_local_executor": True}}}
    compatibility = {**metadata, "interface": interface, "skills": "./skills/", "requires_local_executor": True,
                     "extensions": {"com.openai": extra}}
    files = {"plugin.json": encode(portable), ".codex-plugin/plugin.json": encode(compatibility),
             "skills/voice-notify/SKILL.md": (ROOT / "manual/SKILL.md").read_bytes(),
             "skills/voice-notify/scripts/notify.py": (ROOT / "manual/notify.py").read_bytes()}
    for key in ("assets/logo.png", "assets/composer-icon.png", "LICENSE"):
        files[key] = (ROOT / key).read_bytes()
    return metadata, files


def build():
    metadata, files = package()
    path = ROOT / "dist" / (metadata["name"] + "-" + metadata["version"] + "-manual.zip")
    path.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(path, "w") as z:
        for name, content in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, content)
    with zipfile.ZipFile(path) as z:
        if z.testzip() or set(z.namelist()) != set(files) or any(z.read(k) != v for k, v in files.items()):
            raise ValueError("Unexpected package inventory or content")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    path.with_suffix(".zip.sha256").write_bytes((digest + "  " + path.name + "\n").encode())
    print(path.name, digest)


if __name__ == "__main__":
    build()
