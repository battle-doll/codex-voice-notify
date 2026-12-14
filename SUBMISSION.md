# Public plugin submission notes

## On-demand directory candidate

Build with `python manual/build.py`. The manual ZIP contains an explicit, user-invoked skill, a local Python helper, icons and the MIT license. It uses the installed speech engine and requires desktop execution. The listing supports all available countries and five languages. The skill previews three fixed phrases and plays one only when requested. Hook configuration and recorded audio are excluded from this archive.

## GitHub installation and directory scope

The GitHub package uses Codex lifecycle hooks to play local notifications on Windows, macOS and Linux. [OpenAI submission guidance](https://developers.openai.com/plugins/deploy/submission) excludes bundles with lifecycle hooks from directory submission. Install this edition manually from GitHub. The separate on-demand package requires its own review. The directory displays the selected verified developer identity.

## Prepared update package

- Slug: `codex-voice-notify`
- Display name: `Voice Notify for Codex`
- Developer — [battle-doll](https://github.com/battle-doll)
- Category: `Developer Tools`
- Version: `0.2.2`
- Platforms: macOS, Windows, Linux
- Spoken/documentation languages: Korean, Japanese, English, Russian,
  Simplified Chinese
- Authentication: none
- Runtime network access: none
- Local setup: compatibility/audio diagnostics and exact hook review; approval
  only after informed consent through Codex's supported local interface
- Optional setup network access: a separately authorized npm/Homebrew Codex
  CLI update performed by Codex, not silently by the bundled scripts
- Data collection: none
- Behavioral evaluation cases: 10 positive and 5 negative; discovery cases:
  10 direct, 20 indirect, and 20 negative (English/Korean)
- Release scope — refresh five localized guides and platform checks. Review both single and paired SHA-256 hook identifiers. Version 0.2.2 retains the diagnostic, hook review and playback capabilities of 0.2.0.
- Localized setup guides cover five languages and both voices, following the
  user's conversation language while preserving explicit or saved choices.
- Manifest onboarding: `extensions.com.openai.onboardingSkill` references
  `./skills/voice-notify-settings/SKILL.md`; supporting hosts can connect that
  initial guide. Automatic host invocation remains unverified.
- Public support URL: the existing repository `SUPPORT.md` page.
- All 100 WAV asset bytes, audio licensing, and notification defaults are
  unchanged. The historical 0.1.6 code-ontology showcase is not 0.2.2 evidence.

Retain existing release artifacts without overwriting or relabelling them. The
0.2.2 archive is distinct and must pass exact-file, audio-manifest, checksum,
privacy, multilingual documentation, and deterministic-build checks before
any upload. Report cross-platform automated tests and actual audible lifecycle
verification separately; dry-runs do not prove audible success on every OS.

## Privacy review before public upload

Include only intentional source, bundled approved assets, public documentation,
and `battle-doll` attribution. Exclude local usernames, absolute private paths,
hostnames, device/account identifiers, emails, credentials, tokens, settings,
review receipts, raw logs, chats, and screenshots of account/identity pages.
Use synthetic paths and data in examples and tests. Do not add a personal
identity document or private attestation to the release archive.

## Verification

Choose the appropriate platform in the [README](README.md). Run the read-only diagnostics and check one local test sound before enabling any reviewed hooks. See [CI](https://github.com/battle-doll/codex-voice-notify/actions/workflows/ci.yml) for per-revision checks on Windows, macOS and Linux. These checks do not verify speaker output, native onboarding or directory approval.
