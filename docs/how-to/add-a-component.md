# Add a new component to the template

Components are self-contained, toggleable parts of the template (Git, Agents, Docs, Nix, Python, TypeScript, Renovate). Follow these steps to add one; every step matters for Template CI and `copier update` to stay correct.

## 1. Register the component

Add the choice to the `components` multiselect in `copier.yml`, and include it in the `default` list if it should be enabled out of the box.

## 2. Add the files

Create the component's files under `template/` with the `.jinja` suffix only where rendering is needed. Guard component-conditional blocks inside shared files with `{% if '<name>' in components %}`.

## 3. Wire the exclusions

Add `_exclude` entries in `copier.yml` so the files are only generated when the component is selected:

```yaml
_exclude:
  - "{% if '<name>' not in components %}<files>{% endif %}"
```

Remember that `docs/` files conditional on the component also need exclusions (API and coverage pages follow this pattern today).

## 4. Add prek hooks (if the component brings tooling)

Follow [add-a-prek-hook.md](add-a-prek-hook.md): a script under `template/.prek/hooks/`, an entry in `template/.pre-commit-config.yaml.jinja` with `groups: [<name>]`, and optionally a job in `template/.github/workflows/prek.yml.jinja`.

## 5. Add CI coverage

- If the component has a build or test step, extend the `generate` job in `.github/workflows/template-ci.yml` and list the component in its `--data components=[...]` argument.
- If it is optional for docs, extend the `docs-minimal` job assertions the same way.

Why Template CI works this way: [../explanation/continuous-integration.md](../explanation/continuous-integration.md).

## 6. Update Renovate (if it has dependencies)

Add the [manager name](https://docs.renovatebot.com/modules/manager/) to `enabledManagers` in `template/.github/renovate.json.jinja`, guarded by `{% if '<name>' in components %}`. Updates are grouped automatically, so add a package rule only for special cases. Then add the component to the combinations in the `renovate-config` job of `.github/workflows/template-ci.yml`.

## 7. Document it

- One paragraph-plus in the root `README.md` under Components.
- An explanation page: `docs/explanation/components/<name>.md`, listed in [../explanation/index.md](../explanation/index.md).
- A row in [../reference/components.md](../reference/components.md).
- The generated project's `docs/how-to/development.md.jinja` if it adds developer commands.

## 8. Verify

Generate with only the new component and with all components, then run the checks (see [contribute.md](contribute.md)). Template CI must pass both matrices.
