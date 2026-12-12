# Translation contribution guidelines

Thank you for helping make Mahoraga Wheel accessible to more players!

## File requirements

- Use the current `en_us.json` as the reference; do not modify it in a translation pull request.
- Save the target locale as UTF-8 JSON, named with its Minecraft locale code (for example, `zh_tw.json`).
- Keep every translation key unchanged. Include all 950 keys for a new complete translation; do not add duplicate or unrelated keys.
- Translate only text values. Preserve formatting placeholders such as `%s`, `%d`, `%1$s`, literal percent escapes (`%%`), formatting codes, and required line breaks. Use valid JSON escaping.
- Keep terminology consistent and text concise enough for the HUD, catalog, tooltips and notifications. Avoid unrelated links, advertising, offensive text and personal information.
- Submit only translation JSON files in a pull request. Do not include executables, JARs, ZIPs, scripts or source code.

## Review and credit

Maintainers review JSON syntax, key coverage, placeholder compatibility, and in-game presentation before integration. A pull request does not guarantee acceptance or a specific release date. Please indicate your target locale and optional public credit name in your pull request; no real name or contact information is required.

## Contribution permission

By submitting a translation, you confirm that you created it or have sufficient rights to submit it, and grant the mod's rights holder a non-exclusive, worldwide, royalty-free, perpetual license to use, reproduce, edit, integrate and distribute your submitted translation as part of the mod and its translation repository, including future versions. You retain any rights you hold in your contribution. This permission does not grant rights to the mod itself. Do not submit content you are not authorized to share.
