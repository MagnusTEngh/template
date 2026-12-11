# How the Copier Template Works

The template is a [Copier](https://copier.readthedocs.io/) template. Copier renders `template/` with your answers and can later re-apply template changes to the generated project, which is the reason this repository exists in this shape.

## The pieces

- **`copier.yml`** — defines the questions (`project_name`, `components`, `renovate_level`), the defaults, and three special sections: `_subdirectory: template` (the content root), `_templates_suffix: .jinja` (which files get rendered), and one post-generation `_task` that runs `git init` when the Git component is selected.
- **`template/`** — everything a generated project receives. Files ending in `.jinja` are rendered as Jinja templates; everything else is copied byte-for-byte.
- **`_exclude`** — the component toggle mechanism. Instead of separate template branches, every component-owned file has an exclusion rule like `{% if 'python' not in components %}python/**{% endif %}`. Selecting fewer components simply excludes more paths, including the docs pages that depend on them. This keeps one code path and makes `copier update` able to add a component back later by re-rendering with different answers.
- **`.copier-answers.yml`** — written into every generated project with the source path, the template version, and the answers. It is what turns a one-shot scaffold into a long-lived relationship.

## Why Copier instead of a GitHub template repository

The GitHub "Use this template" button is a one-time copy: files arrive once and template improvements never reach the project. With Copier, `copier update` computes the diff between the version recorded in `.copier-answers.yml` and a newer template tag, re-asks changed questions, and applies the diff — writing conflict markers where the project edited files the template also changed. That makes template maintenance additive rather than forked.

The trade-off: generated projects must keep `.copier-answers.yml` committed, template releases must be Git tags, and heavy local edits to generated files increase update friction.

## Consequences for the design

- Components are independent and toggleable because exclusion is per-path; adding a component means adding files plus exclusion rules, not touching other components.
- Docs are always included because every project needs documentation, and the docs pages adapt through Jinja conditionals instead of exclusions.
- The template must keep generated files in a shape projects can live with: anything a project customizes heavily will produce update conflicts, so the template favors small, declarative files (`pyproject.toml`, `renovate.json`, hook scripts) over large generated code.

## Related

- [How-to: update a generated project](../how-to/update-a-project.md)
- [How-to: release a new template version](../how-to/release-a-version.md)
- [How-to: add a new component](../how-to/add-a-component.md)
