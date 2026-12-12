# Translation review checklist

For contributors: copy the current English reference to a locale JSON file, translate values, and submit a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution terms.

## Maintainer review

- Check that only locale JSON files are proposed. Never run scripts or binaries submitted by contributors.
- Use the Translation validation check in the pull request. If it is unavailable, run the local validator with Python 3: `python tools/validate_translations.py zh_tw.json`.
- Review terminology, appropriateness, text length and translation quality manually. Automatic checks are not a linguistic review.
- Verify HUD, catalog, tooltips and notifications in both supported Minecraft versions before releasing.
- Credit contributors by their chosen public handle, with permission. Do not request real names or private contact details.
- Integrate the accepted locale into both private mod projects under `src/main/resources/assets/mahoragaswheel/lang/`, rebuild, and publish the matching JARs on CurseForge.
- Do not auto-merge contributions or distribute private source files.

The validator checks duplicate keys, missing/extra keys, string values, empty text, formatting tokens, line breaks and selected control characters. It uses a read-only token and a trusted base revision for pull requests; contributed JSON is parsed as data only. Do not grant workflow or collaborator permissions to contributors.
