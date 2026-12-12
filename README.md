# Mahoraga Wheel: Absolute Adaptation — Community Translations

Welcome! This repository is dedicated exclusively to community translations of Mahoraga Wheel: Absolute Adaptation, a Minecraft mod by BRO.

## Supported releases

| Minecraft | Mod loader | Mod version |
| --- | --- | --- |
| 1.21.1 | NeoForge | v0.9.60 |
| 1.20.1 | Forge | v0.9.60 |

The English reference file (`en_us.json`) contains 950 translation keys and is identical in both releases.

## Contribute a translation

1. Fork this repository.
2. Copy `en_us.json` to your target locale file (for example, `zh_tw.json` for Traditional Chinese).
3. Translate the values, keeping the keys and formatting placeholders intact.
4. Open a pull request with the new or updated locale file.

Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting. All contributions are reviewed manually. Accepted translations may be included in a subsequent release for both platforms. Contributors may be credited by their chosen public GitHub username.

## Automatic validation

Each translation pull request is checked for JSON structure, duplicate keys, missing or extra keys, formatting tokens and line breaks. The check uses the trusted base revision and does not execute contributor-provided code. Translation quality and in-game presentation still require manual review.

- [Review checklist](REVIEW.md)
- [Validation workflow](.github/workflows/translation-validation.yml)
- Local check: `python tools/validate_translations.py zh_tw.json`

## Scope and rights

This is a translations-only repository. The mod itself remains closed-source. No Java source code, mod binaries, models, textures, sounds, mod build scripts, or private project files are included. See [LICENSE](LICENSE) for the limited translation contribution permission.
