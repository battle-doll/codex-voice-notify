# Support

Report reproducible bugs and feature requests through
[GitHub Issues](https://github.com/battle-doll/codex-voice-notify/issues).

## On-demand playback

Choose one language and request a voice list. If it is empty, check local voice availability. The manual edition needs Python 3.9+ and Windows PowerShell with System.Speech, macOS say, or eSpeak NG/eSpeak on Linux. Use a text preview before asking for a single playback. No hook setup is necessary.

## Optional automatic edition

Run the bundled settings script's read-only `doctor` first. Include only the
plugin version, Codex CLI/app versions, operating-system family/version, chosen
voice/language, event, selected audio backend, and whether approval succeeded.
Diagnostics do not alter settings, approve hooks, or play sound. Redact local
paths, user/host names, account identifiers, and unrelated hook metadata. Never
upload raw logs, settings, review receipts, prompts, transcripts, credentials,
or tool payloads.

If the settings test works but a real lifecycle event is silent, run
`review-hooks`, review the exact Voice Notify commands, approve only after
informed consent, and fully close/relaunch the relevant Codex process. When the
local approval API is unavailable, use the visible `/hooks` fallback to review
and trust the commands manually. A settings test or approval receipt alone is
not proof that lifecycle playback works.

macOS playback/settings/approval use bundled system tools; Windows uses native
PowerShell; Linux needs Python 3 and an installed `pw-play`, `paplay`, `aplay`,
or `ffplay` with an accessible audio device/server. Headless, SSH, containers,
and WSL may have no audible output. The plugin never installs audio packages
or updates Codex silently.
