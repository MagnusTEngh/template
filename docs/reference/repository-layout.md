# Repository Layout

## This repository

```
.
├── AGENTS.md                  # contributor rules for agents and humans
├── CONTRIBUTING.md            # pointer to the contributor guide
├── copier.yml                 # questions, defaults, _exclude rules, tasks
├── README.md                  # component documentation
├── docs/                      # documentation for the template itself (Diataxis)
│   └── agents/                # issue tracker, triage label and domain doc config for agent skills
├── zensical.toml              # builds docs/ into a local preview site
├── .github/
│   ├── CODEOWNERS             # who must approve changes to this repository
│   ├── renovate.json          # updates action versions here and in template/
│   └── workflows/
│       └── template-ci.yml    # generates and verifies projects
└── template/                  # everything a generated project receives
    ├── AGENTS.md.jinja
    ├── .agents/README.md      # explains .agents and the .claude symlink
    ├── README.md.jinja
    ├── zensical.toml.jinja
    ├── flake.nix.jinja
    ├── .pre-commit-config.yaml.jinja
    ├── .prek/hooks/           # one script per hook
    ├── .github/
    │   ├── renovate.json.jinja
    │   └── workflows/         # docs.yml, prek.yml, tests.yml (all .jinja)
    ├── python/                # uv project (pyproject.toml.jinja, src/, tests/, scripts/)
    ├── ts/                    # npm project (package.json.jinja, src/, tests/, configs)
    └── docs/                  # generated projects' docs (Diataxis quadrants)
```

`.jinja` files are rendered with the answers; files without the suffix are copied verbatim. `{{ _copier_conf.answers_file }}.jinja` writes `.copier-answers.yml`.

## A generated project

A generated project's layout is the sum of its selected components — see [components.md](components.md) for the per-component file list and [copier-questions.md](copier-questions.md) for what is always generated. The [migration tutorial](../tutorials/migrate-an-existing-repo.md) walks through the layout in practice.
