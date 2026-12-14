# Privacy Policy

Updated December 15, 2026

## Manual edition

The on-demand skill lists installed voices locally and returns choices to the host. Voice labels, language, the selected fixed phrase and command results can appear in the conversation and are subject to the host's data settings. Playback is audible to nearby listeners. The script uses local speech tools, makes no network calls, and never reads lifecycle events or stores preferences. It does not send conversation text to speech tools. There are no accounts, payments, analytics or background listeners.

### Retention and deletion

The manual helper keeps the list of voices and selected phrase in memory only for the current command. It writes no history. When the command exits, the helper keeps no personal data. The developer receives no copy of the command output. The host may retain conversation history and tool output according to the user's plan, workspace policies and data controls. Use the host's history controls to delete conversations. Device speech settings remain under your operating system's control.

If you choose to open a public support issue, its contents can remain visible until edited or deleted, subject to GitHub's policies. Remove identifying details before posting. You can edit your post or ask for removal through the repository's support channel.

## Optional automatic edition

Voice Notify for Codex performs local audio playback and local setup only.

- Runtime playback makes no network requests and collects no telemetry or analytics.
- It does not inspect, persist, or transmit prompts, messages, transcripts,
  tool inputs, or tool outputs. It does not request account data or credentials,
  or collect personal information.
- The runtime hook reads only the `hook_event_name` field needed to select a
  bundled WAV, and does not retain the surrounding event payload.
- Local preferences contain only enabled state, voice, language, event toggles,
  and playback interval. Runtime state contains a playback timestamp and lock
  information to prevent overlapping playback.
- Read-only diagnostics inspect local compatibility, executable/audio
  availability, and notification preferences. Local output may contain paths.
- Hook review/approval uses the selected Codex CLI's local app-server interface
  to inspect hook metadata and approve only the exact reviewed Voice Notify
  hooks after informed user consent. Review output can include local commands,
  paths, hashes, and approval state; it stays local and is not telemetry.
- The helper changes approval through Codex's supported local interface. It does
  not edit trust-store files directly, approve unrelated hooks, or bypass review.
- Scripts do not install dependencies or update Codex. A separately authorized
  npm/Homebrew CLI update is handled by Codex with the user's permission and may
  contact that package manager's services.

Local preferences and playback state for the automatic edition stay on the device until replaced or deleted. The developer does not store them.

Support reports are optional and user-controlled. Share a minimal, redacted
reproduction rather than raw diagnostic output, logs, settings, or receipts.
The public developer identity is `battle-doll`; no private user/host details are
required in the package or public documentation.

Questions can be filed through
[GitHub Issues](https://github.com/battle-doll/codex-voice-notify/issues).
