# CLAUDE.md

@CONTRIBUTING.md

## Changelog in the blueprint

Every change to a blueprint that a user can notice gets a changelog entry in the same commit. Put it at the end of
`blueprint.description`:

```yaml
blueprint:
  name: Door Light
  description: |
    Turns on the light when the door opens.

    **Changelog**

    - 2026-12-30: Added a maximum time for the light.
    - 2026-12-28: First version.
```

- Newest entry first, with the date of the change. Keep the last five entries.
- Say what changes for the user, not how the code changed. Start with **Breaking:** when they have to do something.
- Write in the language of the blueprint.
- Use `description: |`. With `>` the list is folded into one line, so change `>` to `|` when you add the changelog.
- A blueprint without a changelog gets one at its next change. Do not add one to a blueprint you are not changing,
  because Spook offers every edit as an update.

Why the description: Home Assistant refuses unknown keys under `blueprint:`, so there is no `changelog` or `version`
key, and YAML comments are lost on import. Spook has no field for release notes from the author. It says "Its
description changed" and shows the new entry under "Line by line" in the update dialog.
