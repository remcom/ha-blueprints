# Contributing

Bug reports and pull requests are welcome. Open an issue before you start on a large change.

## Changing a blueprint

- Input names are a public API: renaming or removing one breaks every automation that uses it. Add a new input
  with a `default` instead.
- Do not hard-code entities. Use an input with a selector.
- Raise `min_version` when you use a newer Home Assistant feature.
- Test the change in Home Assistant, and say in the pull request what you tested.

## Adding a blueprint

1. Put it in `blueprints/automation/` or `blueprints/script/`.
2. Set `name`, `description`, `domain`, `homeassistant.min_version` and `source_url` (the GitHub URL of the file
   on `main`).
3. Describe it in `README.md` and add it to the list in `.github/ISSUE_TEMPLATE/bug.yml`.
4. If it is based on somebody else's work, name the source and check that its license allows this.

## Checks

```sh
pip install yamllint
yamllint --strict .
python script/validate.py
```

CI runs the same checks. Contributions are published under the [MIT license](LICENSE).
